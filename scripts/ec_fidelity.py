#!/usr/bin/env python3
"""Check the SHA-3 declaration map and report syntactic proof statistics.

Read notes/SHA3/Mapping.md and the Lean files named there after running lake build.
Counts describe EasyCrypt rows, except for distinct Lean targets and auxiliary
theorems. Multiple rows may share a proof. This does not compare the mathematical
statements or check completeness against an EasyCrypt checkout.

Use --check to reject unresolved mappings, --json for per-file counts and details,
or --list CATEGORY to inspect individual rows.
"""

import argparse
import json
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
GAUDI = ROOT / ".lake" / "packages" / "gaudis-crypt"
MAPPING = ROOT / "notes" / "SHA3" / "Mapping.md"

LEMMA_KINDS = {prefix + kind for prefix in ("", "local ")
               for kind in ("lemma", "equiv", "hoare", "phoare")}

JUDGMENT = re.compile(
    r"\b(prhlProc|prhlStmt|hoareProc|hoareStmt|phoareProc|phoareStmt|Procedure\.Pr|IsLossless)\b"
    r"|equiv\[|hoare\[|phoare\[|Pr\[|islossless")
RAW_JUDGMENT = re.compile(
    r"\b(prhlProc|prhlStmt|hoareProc|hoareStmt|phoareProc|phoareStmt|Procedure\.Pr)\b"
    r"|\.IsLossless\b")
OVERHEAD = re.compile(
    r"Module\.ECModule|ECModule\b|:\s*Lens\b|FinitelySupported|\.footprint\s*≤|FVP\.fvP\s+\S+\s*≤")
DENOTATIONAL = re.compile(
    r"ProgramDenotation|SubProbability|\.expected\b|\bprhl2\b|Stmt\.ewp|procedureDenotation"
    r"|Procedure\.ewp|lintegral|MeasureTheory")
TERM_RULE = re.compile(
    r"\b(refine|exact|apply)\s+\(?@?(prhl|hoare|phoare|Procedure\.Pr_|ProgramDenotation)\w*")
FOOTPRINT = re.compile(
    r"\b(fp_\w+|FVP\.\w+|Footprint\.\w+|inFootprint\w*|le_compl\w*|Lens\.disjoint_of_\w+)\b")

DECL_START = re.compile(
    r"^(?:@\[[^\]]*\]\s*)?(?:(?:private|protected|noncomputable)\s+)*(theorem|lemma)\s+(\S+)")
DEF_START = re.compile(
    r"^(?:@\[[^\]]*\]\s*)?(?:(?:private|protected|noncomputable)\s+)*(def|abbrev)\s+(\S+)")
STATEMENT_REF = re.compile(r"([\w.']+\.statement)\b")
REUSE = re.compile(r"^:=\s*\(?([\w.']+)[\w.'\s()_]*\)?\s*$")


def parse_mapping(path):
    """[(lean_file, namespace, [rows])], a row = dict(line, kind, ec, lean, status)."""
    sections = []
    cur = None
    for number, line in enumerate(Path(path).read_text(encoding="utf-8").splitlines(), 1):
        m = re.match(r"^Lean: `([^`]+)`(?:, namespace `([^`]+)`)?", line)
        if m:
            cur = {"file": m.group(1), "ns": m.group(2) or "", "rows": []}
            sections.append(cur)
            continue
        if not re.match(r"^\|\s*\d+\s*\|", line):
            continue
        cols = [c.strip() for c in line.strip().strip("|").split("|")]
        if cur is None or len(cols) != 6:
            sys.exit(f"{path}:{number}: malformed declaration row or missing Lean header")
        names = re.findall(r"`([^`]+)`", cols[4])
        if cols[1] in LEMMA_KINDS and len(names) != (0 if "omitted" in cols[5] else 1):
            sys.exit(f"{path}:{number}: expected one Lean target unless explicitly omitted")
        cur["rows"].append({
            "ns": cur["ns"],
            "line": int(cols[0]), "kind": cols[1], "ec": cols[2].strip("`"),
            "lean": names[0] if names else "", "status": cols[5]})
    if not any(row["kind"] in LEMMA_KINDS for sec in sections for row in sec["rows"]):
        sys.exit(f"{path}: no EasyCrypt proof rows found")
    return sections


def source_lines(path):
    """Ignore commented-out declarations and proof hints, including nested Lean comments."""
    depth = 0
    code_token = re.compile(r'/-|--|"(?:[^"\\]|\\.)*"')
    comment_token = re.compile(r'/-|-/')
    for line in Path(path).read_text(encoding="utf-8").splitlines():
        pos, parts = 0, []
        while match := (comment_token if depth else code_token).search(line, pos):
            if not depth:
                parts.append(line[pos:match.start()])
            pos = match.end()
            token = match.group()
            if token == "--":
                pos = len(line)
                break
            if token == "/-":
                depth += 1
            elif token == "-/":
                depth -= 1
            else:
                parts.append(token)
        if not depth:
            parts.append(line[pos:])
        yield " ".join(parts).rstrip()
    if depth:
        sys.exit(f"{path}: unterminated Lean comment")


def parse_lean(path):
    """Index theorems and definitions by their full names within one Lean file."""
    lines = list(source_lines(path))
    stack = []  # (kind, name)
    decls = {}
    defs = {}
    i = 0
    while i < len(lines):
        line = lines[i]
        m_ns = re.match(r"^namespace\s+(\S+)", line)
        m_sec = re.match(r"^section(?:\s+(\S+))?\s*$", line)
        m_end = re.match(r"^end(?:\s+(\S+))?\s*$", line)
        if m_ns:
            stack.append(("ns", m_ns.group(1)))
        elif m_sec:
            stack.append(("sec", m_sec.group(1) or ""))
        elif m_end:
            if stack:
                stack.pop()
        m = DECL_START.match(line) or DEF_START.match(line)
        if not m:
            i += 1
            continue
        j = i + 1
        while j < len(lines) and (lines[j] == "" or lines[j][0] in " \t)"):
            j += 1
        text = "\n".join(lines[i:j])
        ns = ".".join(n for kind, n in stack if kind == "ns")
        name = m.group(2).replace("«", "").replace("»", "")
        full = f"{ns}.{name}" if ns else name
        if full in decls or full in defs:
            sys.exit(f"{path}:{i + 1}: duplicate Lean declaration {full}")
        if m.group(1) in ("def", "abbrev"):
            defs[full] = text
        else:
            k = text.find(":= by")
            if k < 0:
                k = text.find(":=")
            decls[full] = (text[:k], text[k:]) if k >= 0 else (text, "")
        i = j
    return decls, defs


def lookup(decls, ns, name):
    """Match only the mapped namespace or an explicit full name."""
    relative = f"{ns}.{name}" if ns else name
    if relative in decls:
        return relative
    if name in decls:
        return name
    return None


def analyse():
    report = []
    # one entry per Lean file: the sections of an EC file ported to one Lean file together (the
    # auxiliary theorems are those of the file no section maps)
    merged = defaultdict(list)
    for sec in parse_mapping(MAPPING):
        merged[sec["file"]].extend(sec["rows"])
    for filename, rows in merged.items():
        root = GAUDI if filename.startswith("GaudisCrypt/") else ROOT
        path = root / filename
        if not path.is_file():
            sys.exit(f"Missing mapped source {path}. Run lake build and check the declaration map.")
        decls, defs = parse_lean(path)
        used = Counter()
        c = Counter()
        items = defaultdict(list)
        for row in rows:
            if row["kind"] not in LEMMA_KINDS:
                continue
            c["ec_lemmas"] += 1
            tag = f"{filename}: {row['kind']} {row['ec']} (EC line {row['line']})"
            if "omitted" in row["status"]:
                c["omitted"] += 1
                items["omitted"].append(tag)
                continue
            if "exc" in row["status"]:
                c["exc"] += 1
            full = lookup(decls, row["ns"], row["lean"])
            if full is None:
                candidates = sorted(d for d in decls if d.endswith("." + row["lean"]))
                reason = "ambiguous" if len(candidates) > 1 else "unmatched"
                c[reason] += 1
                hint = f" (possible targets: {', '.join(candidates)})" if candidates else ""
                items[reason].append(f"{tag} -> {row['lean']}{hint}")
                continue
            c["matched"] += 1
            used[full] += 1
            stmt, proof = decls[full]
            ns = full.rpartition(".")[0]
            for ref in STATEMENT_REF.findall(stmt):
                target = lookup(defs, ns, ref)
                if target:
                    stmt += "\n" + defs[target]
            if OVERHEAD.search(stmt):
                c["overhead"] += 1
                items["overhead"].append(f"{tag} -> {full}")
            if not JUDGMENT.search(stmt):
                c["pure"] += 1
                continue
            c["judgment"] += 1
            if RAW_JUDGMENT.search(stmt):
                items["raw"].append(f"{tag} -> {full}")
                c["raw"] += 1
            else:
                c["surface"] += 1
            flags = []
            mr = REUSE.match(proof.strip())
            if mr and lookup(decls, ns, mr.group(1)) is not None:
                c["reuse"] += 1
                c["clean"] += 1
                continue
            if TERM_RULE.search(proof) or not proof.lstrip(":= ").startswith("by"):
                flags.append("term")
            if DENOTATIONAL.search(proof):
                flags.append("den")
            if FOOTPRINT.search(proof):
                flags.append("fp")
            for f in flags:
                c[f] += 1
                items[f].append(f"{tag} -> {full}")
            if not flags:
                c["clean"] += 1
        c["distinct"] = len(used)
        for full, count in used.items():
            if count > 1:
                items["shared"].append(f"{filename}: {full} ({count} rows)")
        for d in decls:
            if d not in used:
                c["aux"] += 1
                items["aux"].append(f"{filename}: {d}")
        report.append({"file": filename, "counts": dict(c), "items": dict(items)})
    return report


COLUMNS = [("ec_lemmas", "rows"), ("omitted", "omit"), ("matched", "match"),
           ("distinct", "Lean"), ("unmatched", "miss"), ("ambiguous", "amb"),
           ("judgment", "judg"), ("surface", "surf"), ("clean", "clean"), ("reuse", "reuse"),
           ("term", "term"), ("den", "den"), ("fp", "fp"), ("overhead", "ovh"),
           ("exc", "exc"), ("aux", "aux")]


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--check", action="store_true", help="fail on missing or ambiguous targets")
    mode = ap.add_mutually_exclusive_group()
    mode.add_argument("--json", action="store_true")
    mode.add_argument("--list", choices=["omitted", "unmatched", "ambiguous", "shared", "raw",
                                        "term", "den", "fp", "overhead", "aux"])
    args = ap.parse_args()
    report = analyse()
    if args.json:
        json.dump(report, sys.stdout, indent=1)
    elif args.list:
        for r in report:
            for it in r["items"].get(args.list, []):
                print(it)
    else:
        print_table(report)
    if args.check:
        errors = [item for r in report for reason in ("unmatched", "ambiguous")
                  for item in r["items"].get(reason, [])]
        if errors:
            sys.exit("\n".join(errors))


def print_table(report):
    # the file, from `SHA3/` on where it lies there (`SmartCounter/Gcol.lean`)
    def short(f):
        k = f.find("SHA3/")
        return f[k + len("SHA3/"):] if k >= 0 else Path(f).name
    w = max(len(short(r["file"])) for r in report)
    print(f"{'file':{w}s} " + " ".join(f"{h:>5s}" for _, h in COLUMNS))
    tot = Counter()
    for r in report:
        c = r["counts"]
        tot.update(c)
        print(f"{short(r['file']):{w}s} " +
              " ".join(f"{c.get(k, 0):5d}" for k, _ in COLUMNS))
    print(f"{'TOTAL':{w}s} " + " ".join(f"{tot.get(k, 0):5d}" for k, _ in COLUMNS))
    print()
    print("rows = omit + match + miss + amb. Lean counts distinct matched targets.\n"
          "judg counts mapped judgment rows, surf uses surface syntax, clean has no proof flags.\n"
          "reuse counts forwarding proofs. Flags cover term rules, denotations and footprints.\n"
          "ovh flags extra hypotheses, exc marks exceptions, aux counts unmapped Lean theorems.")


if __name__ == "__main__":
    main()
