# Regenerate SymCrypt on Lean 4.37.1

## Two ways to prepare the bridge

The [normal proof build](../README.md#build) uses
`./symcrypt/extraction/run.sh --prepare` from the repository root. This applies
[the generated diff](generated.patch) to the pinned SymCrypt checkout. The
diff contains the changes in `Types.lean` and `Funs.lean` produced by Aeneas.
Both paths check the same SHA-256 hashes before compiling.

Preparation installs the [SymCRust Lake manifest](symcrust-manifest.json)
alongside the Lean toolchain from the pinned Aeneas backend. Lake reads this
manifest when updating the bridge. To refresh it after changing Aeneas, run
`MATHLIB_NO_CACHE_ON_UPDATE=1 lake update` in the prepared
`SymCrypt/SymCRust/lean/` directory and copy its `lake-manifest.json` here as
`symcrust-manifest.json`. The Rust extraction checks that Lake reproduces it.

To generate these files from Rust instead, run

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

After extraction, follow the [bridge build](../README.md#build) starting
with `lake exe cache get GaudiSymcrypt.lean` in `symcrypt/`. This compiles
the handwritten SymCrypt proof dependencies and the five bridge files
against the newly generated definitions.

## Requirements for regeneration from Rust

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
[The proof patch](proofs.patch) adapts the SHA-3 and SHAKE proof dependencies
to the new arrays, slice operations, step specifications and result type.
It isolates the standard library lemmas used by these proofs and removes
the optional upstream `SHA3` Lake alias so the parent project owns that
module prefix. The Rust sources are unchanged. The build covers the
dependencies of this bridge, including the SHA3-256 specification lemma
in `Symcrust.Properties.MLKEM.Hash`. Other SymCrypt targets are outside its scope.
The SymCrypt material in the patches is covered by the
[Microsoft MIT license](LICENSE-SymCrypt.txt).

After a full Rust extraction, see `SymCrypt/SymCRust/symcrust.llbc` for Charon’s output
and `SymCrypt/SymCRust/lean/Symcrust/Code/` for the generated Lean files and
`EXTRACTION.md` provenance record.
