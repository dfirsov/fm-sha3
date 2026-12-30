# SymCrypt SHA-3 and SHAKE proofs

This package relates Microsoft’s Rust implementation of SHA-3 and SHAKE to
Gaudí’s sponge, using the FIPS 202 specification that ships with SymCrypt.
The five proof files come from [Gaudí at 98ff6bf](https://github.com/dominique-unruh/gaudis-crypt/tree/98ff6bf767f76813659c80beadb215a80d6e876d/GaudisCrypt/Examples/SHA3/Impl/Rust).
Only their local import paths changed.

## Build

Install [elan](https://github.com/leanprover/elan) and run the following commands
from this directory.

```sh
lake exe cache get GaudiSymcrypt.lean
lake build
lake env lean scripts/CheckProofs.lean
```

The [toolchain](lean-toolchain) selects Lean 4.31.0. The [Lake configuration](lakefile.toml)
pins Gaudí, Aeneas and SymCrypt. SymCrypt includes the extracted Lean code, so
building the proofs requires neither a Rust compiler nor the Aeneas executable.

Use `import GaudiSymcrypt` in this package. The declarations retain the namespace
`GaudisCrypt.SHA3.Impl.Rust`. The bridge imports the sponge from the pinned Gaudí
revision. The [root package](../README.md) builds independently with Lean 4.37.1.
The two builds do not link their Lean declarations across toolchains.

## Regenerate the Rust definitions

[Extraction on Lean 4.37.1](extraction/README.md) runs Charon and Aeneas on
the pinned Rust source and checks the regenerated SHA-3 and SHAKE definitions.
The proofs below use the original Lean 4.31.0 extraction.

## Proofs

| File | Result |
| --- | --- |
| [Sha3Rust](GaudiSymcrypt/SHA3/Sha3Rust.lean) | Connects the extracted SHA3-256 Rust function to the FIPS 202 specification. |
| [SpongeBridge](GaudiSymcrypt/SHA3/SpongeBridge.lean) | Relates Gaudí’s functional sponge to the FIPS 202 sponge. |
| [Sha3Sponge](GaudiSymcrypt/SHA3/Sha3Sponge.lean) | Connects Rust SHA3-256 to the sponge procedure. |
| [Shake256Sponge](GaudiSymcrypt/SHA3/Shake256Sponge.lean) | Gives the corresponding result for SHAKE256 with variable output length. |
| [Sha3Family](GaudiSymcrypt/SHA3/Sha3Family.lean) | Proves `rust_sha3_sponge` and `rust_shake_sponge` for general rates, covering SHA3-224, SHA3-256, SHA3-384, SHA3-512, SHAKE128 and SHAKE256. |

## Assumptions

The two family theorems require a primitive that computes Keccak-f and matching
rate and capacity parameters. They establish functional correctness. The
ideal-permutation assumption used in security proofs remains separate.

The Rust results rely on the Charon and Aeneas extraction, SymCrypt’s memory
wipe operation and its specification, an opaque Aeneas formatter type, and
native computation in Lean proofs. [CheckProofs.lean](scripts/CheckProofs.lean)
checks that both family results are theorems, rejects a dependency on
`sorryAx` and prints the full axiom lists. The root package’s stricter axiom
check applies only to its own selected theorems.
