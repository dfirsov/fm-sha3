# Reading the EasyCrypt and Lean proofs side by side

The E numbers in source comments refer to the conventions below. Use the
[declaration map](Mapping.md) to find a particular definition or lemma.

## E1. Names

Look up the EasyCrypt name inside the file’s Lean namespace. Names can repeat
across levels, as in `IRO.IRO` and `Sponge.Sponge`. Lean keywords used as names
are escaped, for example `«from»` and `«to»`.

## E2. Procedure-specific oracle restrictions

A restriction on which oracle procedures an adversary can call is a
`Module.DependsOnlyOn` premise in Lean. In [Sponge.lean](../../SHA3/Sponge.lean)
`D_f` permits only the oracle’s `f` procedure and `BlockSim_init` permits no
oracle procedures during initialization. For concrete modules, look for
`HybridIRODist_dependsOnlyOn_f` and `SimLast_init`. Restrictions such as
`{-D}` express disjointness of state and serve a separate purpose.

## E3. Module types

When a module and its interface share an EasyCrypt name, the Lean interface
can carry the suffix `_T`. For example, [IRO.lean](../../SHA3/IRO.lean) defines
the module `IRO` and its type `IRO_T`.

## E4. State owned by a clone

A cloneable theory uses `module_var` for its own state. The clone path
distinguishes the maps or counters of two instances, even when their types
agree. See the [clone inventory](Dependencies.md#non-local-clones-and-nested-theories).

## E5. Aliases

A procedure alias uses `proc f = M.g;`. A module alias can be an
abbreviation or a composition. For example, [BlockSponge.lean](../../SHA3/BlockSponge.lean)
defines `Sim` as `Module.comp Gconcl.S Last`, corresponding to `Gconcl.S(Last(F))`.

## E6. Local state

EasyCrypt can make state fresh by declaring it inside a section after the
adversary. Lean names that state and lists it in the adversary’s exclusions.
For example, [SHA3OSecurity.lean](../../SHA3/SHA3OSecurity.lean) declares
`Log.m` and `RFList.m` as globals in the `Preimage` namespace. The other
sections reuse these declarations where the proof is independent of the adversary.

## E7. Restrictions on globals

Read `declare module D <: T {-M}` as requiring disjoint globals for `D`
and `M`. A restriction may also name individual variables. For example,
[Gconcl.lean](../../SHA3/SmartCounter/Gconcl.lean) names `S.m`, `S.mi` and
`S.paths`. Use the actual instance of a clone when naming its variables.

## E8. Countability

Some abstract calls require a countable type of oracle inputs. For example,
`coll_resistant_if_indifferentiable` in [IndifRO_is_secure.lean](../../SHA3/IndifRO_is_secure.lean)
takes `[Countable f_in]`. The second-preimage result also takes
`[Countable f_out]`. Check the binders when specializing these theorems.

## E9. Iteration

In Gaudí’s `Lib/EC/IterProc.lean`, `iter_cat`, `iter_perm` and `iter1_perm`
use equivalence judgments over the oracle’s globals, as in EasyCrypt.
The eager sampling proof in `Lib/EC/PROM.lean` needs equality of the
entire state to rewrite a resampling call. It uses `iter1_perm_denotation`,
which specializes the same permutation argument to that stronger relation.

## E10. Eager sampling

In Gaudí’s `Lib/EC/PROM.lean`, the eager sampling lemmas use equality of
the two runs’ states. The EasyCrypt `eager` judgments specify which parts
of the states agree. Look for `eager_D` and `eager_D_RO` when following a
call through the random-oracle library.

## E11. Calls up to a bad event

The abstract up-to-bad call requires losslessness of the adversary with
each of the two oracle implementations. Apply the adversary’s losslessness
hypothesis separately with each oracle’s losslessness proof.

## E12. From sampling to a loop

The `Program` clone in EasyCrypt corresponds to Gaudí’s `DList.Program`.
In `equiv_ro_iro` and `rw_RF_List_While`, follow the two transitivity
steps through `Sample.sample` and `LoopSnoc.sample`. The library theorem
`Sample_LoopSnoc_eq` relates the intermediate programs.

## E13. The local Gext clone

[Gconcl.lean](../../SHA3/SmartCounter/Gconcl.lean) opens `Gext` for the
source’s local clone `Gext0`. The declaration of `D` explicitly excludes the
state used by the games, including that of `Gext.Gcol0.Handle0`. Callers
must preserve these exclusions. The separate `Gconcl_list.Handle0` owns
different maps.

## E14. Oracle exclusions for wrappers

The losslessness premise for a wrapper can restrict its oracles with
`{-D, -Z}`. The parameter `Z : Module.Varset` carries any extra state the
underlying adversary needs protected. See [explicit oracle restrictions](ExplicitRestrictions.md)
for examples at a wrapper and at a public theorem.

## E15. Parser and output assumptions

[Realization.lean](../../SHA3/Realization.lean) defines the parser and proves
the properties needed by [MainTheorem.lean](../../SHA3/MainTheorem.lean).
The Lean development omits two unused EasyCrypt axioms, `parse_nil` and
`valid_uniq`. The separate resistance theorems in
[SHA3Security.lean](../../SHA3/SHA3Security.lean) and
[SHA3OSecurity.lean](../../SHA3/SHA3OSecurity.lean) assume their respective
`Params` packages for output encoding and distribution.
