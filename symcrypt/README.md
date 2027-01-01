# SymCrypt SHA-3 and SHAKE proofs

This package relates Microsoft’s Rust implementation of SHA-3 and SHAKE to
Gaudí’s sponge, using the FIPS 202 specification that ships with SymCrypt.
The five proof files come from [Gaudí at 98ff6bf](https://github.com/dominique-unruh/gaudis-crypt/tree/98ff6bf767f76813659c80beadb215a80d6e876d/GaudisCrypt/Examples/SHA3/Impl/Rust).
This port uses the result type of the current Aeneas backend and imports
[`SHA3.SpongeFun`](../SHA3/SpongeFun.lean) directly from the parent package.
The [Lake configuration](lakefile.toml) inherits the parent’s Gaudí revision.
Both packages use Lean 4.37.1.

## Build

On Linux, install [elan](https://github.com/leanprover/elan), Bash, Git and
`sha256sum`. Run these commands from `symcrypt/`.

```sh
./extraction/run.sh --prepare
lake exe cache get GaudiSymcrypt.lean
lake --log-level=error build
lake env lean extraction/CheckExtraction.lean
lake env lean scripts/CheckProofs.lean
```

The preparation step checks out SymCrypt and Aeneas under
`.lake/extract-437/`, applies the Lean compatibility patches and verifies
the hashes of the extracted definitions. Repeat it after clearing `.lake/`.
The [extraction guide](extraction/README.md) explains how to regenerate
those same definitions directly from Rust. Both routes use the same proofs.

Use `import GaudiSymcrypt` in this package. The declarations retain the
namespace `GaudisCrypt.SHA3.Impl.Rust`. The bridge depends on the root
project. Building the root project alone requires no SymCrypt checkout.

## Proofs

| File | Result |
| --- | --- |
| [Sha3Rust](GaudiSymcrypt/SHA3/Sha3Rust.lean) | Connects the extracted SHA3-256 Rust function to the FIPS 202 specification. |
| [SpongeBridge](GaudiSymcrypt/SHA3/SpongeBridge.lean) | Relates Gaudí’s functional sponge to the FIPS 202 sponge. |
| [Sha3Sponge](GaudiSymcrypt/SHA3/Sha3Sponge.lean) | Connects Rust SHA3-256 to the sponge procedure. |
| [Shake256Sponge](GaudiSymcrypt/SHA3/Shake256Sponge.lean) | Gives the corresponding result for SHAKE256 with variable output length. |
| [Sha3Family](GaudiSymcrypt/SHA3/Sha3Family.lean) | Proves `rust_sha3_sponge` and `rust_shake_sponge` for general rates, covering SHA3-224, SHA3-256, SHA3-384, SHA3-512, SHAKE128 and SHAKE256. |

### A one-time pad in Rust

A second, small example of the same route does not involve SymCrypt. The Rust
function [`otp_block`](GaudiSymcrypt/Aeneas/otp.rs) xors a block of 16 bytes
with a key in place.

| File | Result |
| --- | --- |
| [Otp](GaudiSymcrypt/Aeneas/Otp.lean) | The Lean functions that Aeneas produced from `otp.rs`. |
| [OtpSpec](GaudiSymcrypt/Aeneas/OtpSpec.lean) | `otp_block` never fails and returns the bytewise xor of the two blocks. |
| [OtpSecrecy](GaudiSymcrypt/Aeneas/OtpSecrecy.lean) | The game that encrypts with the extracted function is equivalent to the ideal game, for every adversary. |

These three theorems depend on `propext`, `Classical.choice` and `Quot.sound`
only. The declarations use the namespace `GaudisCrypt.Examples.RustOtp`.

## Assumptions

The two family theorems require a primitive that computes Keccak-f and matching
rate and capacity parameters. They establish functional correctness. The
ideal-permutation assumption used in security proofs remains separate.

The Rust results rely on the Charon and Aeneas translation, SymCrypt’s
memory wipe operation and its specification, and native computation in
SymCrypt’s Lean proofs. The bridge checks its padding constants in the kernel.
[CheckProofs.lean](scripts/CheckProofs.lean) audits seven theorems. It permits
the standard logical axioms, the wipe operation and its specification, and
native decision axioms from the upstream `Symcrust` and `Spec` modules.
It rejects `sorryAx` and other unexpected dependencies. The root package
retains its separate [axiom check](../scripts/CheckAxioms.lean).
