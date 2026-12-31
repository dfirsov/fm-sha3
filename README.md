# SHA-3 in Lean

This repository contains the [EasyCrypt SHA-3 development](https://gitlab.com/easycrypt/sha3/-/tree/4315ef7)
ported to Lean with [Gaudí’s Crypt](https://github.com/dominique-unruh/gaudis-crypt).
It also contains functional correctness and constant-time proofs for a Jasmin
implementation of the Keccak sponge. The [SymCrypt package](symcrypt/) connects
Microsoft’s Rust implementation of SHA-3 and SHAKE to the sponge.

## Build

Install [elan](https://github.com/leanprover/elan). From the repository root, run

```sh
lake exe cache get SHA3.lean
lake build
```

The first command downloads precompiled Mathlib dependencies. Lake uses Lean
4.37.1 and the Gaudí revision pinned in [lakefile.toml](lakefile.toml) and
[lake-manifest.json](lake-manifest.json). No separate Gaudí checkout, EasyCrypt
installation, Jasmin compiler or Rust toolchain is required. The repository
includes the [Jasmin source](SHA3/Impl/Jasmin/keccak_1600_ref.jazz) and its Lean translation.

For a smaller build, use `lake build SHA3.MainTheorem` or
`lake build SHA3.Impl.Jasmin.Correctness`. Import `SHA3` for the root library.
The module prefix is `SHA3.` and theorem names retain their `GaudisCrypt.SHA3.` prefix.

### SymCrypt Rust proofs

The [Rust proofs](symcrypt/README.md) import this repository’s sponge and
use the same Lean 4.37.1 toolchain and Gaudí revision. Their separate Lake
package keeps Aeneas and SymCrypt out of the main SHA-3 dependency graph.
From the repository root, run

```sh
cd symcrypt
./extraction/run.sh --prepare
lake exe cache get GaudiSymcrypt.lean
lake --log-level=error build
lake env lean extraction/CheckExtraction.lean
lake env lean scripts/CheckProofs.lean
```

The preparation step reproduces the pinned Lean files without a Rust compiler.
See [regenerating them from Rust](symcrypt/extraction/README.md) for the full
Charon and Aeneas workflow.

## Read the results

| File | What it establishes |
| --- | --- |
| [MainTheorem](SHA3/MainTheorem.lean) | Two indifferentiability bounds for the sponge over an ideal permutation, with the parser supplied by [Realization](SHA3/Realization.lean). |
| [SHA3Security](SHA3/SHA3Security.lean) and [SHA3OSecurity](SHA3/SHA3OSecurity.lean) | Preimage, second-preimage and collision resistance under the stated encoding, distribution and adversary hypotheses. |
| [Jasmin correctness](SHA3/Impl/Jasmin/Correctness.lean) | The bytes written by the implementation agree with the sponge instantiated with the implementation’s Keccak-f function. |
| [Jasmin constant time](SHA3/Impl/Jasmin/Keccak_1600_ref_CT_proof.lean) | Executions with equal public inputs produce equal leakage traces in the Jasmin model. |

The [SymCrypt theorems](symcrypt/GaudiSymcrypt/SHA3/Sha3Family.lean) relate the
Rust hash and extendable-output functions to the sponge for the four SHA-3
digest sizes and both SHAKE variants. See the [Rust proof assumptions](symcrypt/README.md#assumptions).

The security results assume an ideal permutation. The implementation proof
does not establish that the concrete Keccak-f permutation behaves like a random one.

The [porting notes](notes/SHA3/README.md) describe the source revision,
[dependency graph](notes/SHA3/Dependencies.md), [declaration map](notes/SHA3/Mapping.md)
and [differences from EasyCrypt](notes/SHA3/Exceptions.md).

## Check the port

After building the root package, run these commands from the repository root.

```sh
lake env lean scripts/CheckAxioms.lean
python3 scripts/ec_fidelity.py --check
```

The first check rejects unexpected axioms in selected theorems. It does not
check the consistency of their explicit hypotheses. The second checks proof
names in the [declaration map](notes/SHA3/Mapping.md) against Lean sources,
including the switching proof in the pinned Gaudí dependency. Missing and
ambiguous targets fail the check. The report counts explicit omissions
separately and distinguishes mapped rows from distinct Lean theorems.

Use `python3 scripts/ec_fidelity.py --list omitted` to see which source
declarations have no separate Lean proof and `--list shared` to see reused
targets. Proof classifications use syntactic heuristics. Reviewing statement
equivalence and checking the map against the EasyCrypt sources remain manual.
