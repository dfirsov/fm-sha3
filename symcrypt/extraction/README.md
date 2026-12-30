# Regenerate SymCrypt on Lean 4.37.1

From the repository root, run

```sh
./symcrypt/extraction/run.sh
```

The script builds Charon and Aeneas, runs SymCrypt’s own `make extract` and
compiles `Symcrust.Code.Funs` with the same Lean version as the root project.
It checks both generated files against [the recorded hashes](generated.sha256)
before compiling. The hashes come from two independent extractions with the
pinned revisions below.
[CheckExtraction.lean](CheckExtraction.lean) checks that the one-shot SHA-3
and SHAKE functions are definitions and rejects axiom dependencies outside
`propext`, `Quot.sound`, `Classical.choice` and SymCrypt’s `common.wipe_slice`.

This checks the translation and its Lean definitions. The handwritten
correctness proofs still use the [Lean 4.31.0 package](../README.md).

## Requirements

Use a Linux x86-64 host with Git, Bash, Make, Python 3, a C/C++ toolchain,
pkg-config, GMP development headers, rustup, opam 2 and elan on your PATH.
The first run downloads sources, compilers and Mathlib artifacts. Allow
several gigabytes for compilers, dependencies and build products.

The default workspace is `symcrypt/.lake/extract-437/`. Pass a fresh directory
as the first argument to keep the files elsewhere. The script reuses this
workspace on later runs and overwrites its generated Lean files. Use a
dedicated workspace with no local edits. The script keeps its own opam root,
OCaml 5.3.0 switch and Rust toolchain there. To reuse these build environments
across workspaces, set `EXTRACT_OPAMROOT` and `EXTRACT_RUSTUP_HOME` to their
absolute paths. The opam switch is named `build`.

## Inputs and outputs

| Component | Revision |
| --- | --- |
| [SymCrypt](https://github.com/microsoft/SymCrypt/tree/c2e575ace0ea4b6b7a4184c1f19b81d1d5b2b5be/SymCRust) | `c2e575a` |
| [Aeneas](https://github.com/AeneasVerif/aeneas/tree/5a1b6eb7abc81e3ec82724c23a4b027d5b7c0a91) | `5a1b6eb7` |
| Charon | Aeneas’s `charon-pin`, `bea3fcc27` |
| Rust | Charon’s `nightly-2026-11-25` |
| Lean and Mathlib | `4.37.1` |

SymCrypt extracts its verification target for x86-64, i686 and AArch64 Linux.
Aeneas uses `-use-lean-modules false` for compatibility with the handwritten
external definitions. [The compatibility patch](lean437.patch) updates the
SIMD and AES support libraries for the current array representation and
provides Rust’s enum debug formatter using Aeneas’s formatter model.
It leaves the Rust sources and generated `Types.lean` and `Funs.lean` untouched.

Within the workspace, see `SymCrypt/SymCRust/symcrust.llbc` for Charon’s output
and `SymCrypt/SymCRust/lean/Symcrust/Code/` for the generated Lean files and
`EXTRACTION.md` provenance record.
