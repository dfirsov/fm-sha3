# Gaudí changes for the SHA-3 port

The starting point is Dominique's `glob-definition2` at `7547044`. On that branch,
module restrictions already use finite sets of variable names. The logic still
uses footprints for frame proofs. Dominique's
[`FVP.fvP_le_globals`](https://github.com/dominique-unruh/gaudis-crypt/blob/2e41ec7752bd40de24dfd5e3e9904ccfc5254aff/GaudisCrypt/Logic/GlobalsFootprint.lean#L166)
connects the two by proving that a module touches only its globals. This port
keeps that theorem, the semantics of modules and procedures, and the proof rules
unchanged.

## Framework changes

**[Module syntax](https://github.com/dominique-unruh/gaudis-crypt/blob/2e41ec7752bd40de24dfd5e3e9904ccfc5254aff/GaudisCrypt/Syntax/ModuleSyntax.lean).**
Single-procedure modules follow Dominique’s record convention, including the
`vars` field. SHA-3 uses named result types such as `DistResult` and passes
`.distinguish` or `.guess` to libraries that expect a procedure callback.
When a functor calls another functor, generation of `globals_subset` now follows
nested reductions and composes the proved inclusions. When normalization rearranges
a set, the elaborator tries to prove equality by membership first. This avoids
unfolding whole modules during a failed reflexivity check.

**[Lemma applications](https://github.com/dominique-unruh/gaudis-crypt/blob/2e41ec7752bd40de24dfd5e3e9904ccfc5254aff/GaudisCrypt/Logic/ECModuleBinders.lean).**
The syntax `L(M)` now supplies the theory arguments that ordinary application
would supply to a cloned lemma. For module restrictions it first looks for a
matching local hypothesis at reducible transparency, then uses the restriction
solver before general instance search. This avoids evaluating long unions of
variable names just to compare two declarations. The extra region syntax and
its two helper classes have been removed. `L(M, Z)` takes `Z : Module.Varset`
as an ordinary explicit argument. Implicit finite sets are inferred normally.

**[Theory cloning](https://github.com/dominique-unruh/gaudis-crypt/blob/2e41ec7752bd40de24dfd5e3e9904ccfc5254aff/GaudisCrypt/Syntax/Theory.lean#L1050).**
Each `clone` command indexes its aliases by the original declaration name.
Rewriting a constant application now needs one lookup followed by the same
argument checks. The persistent registry and declaration order are unchanged.
The [SHA-3 benchmark](TacticReview.md#2026-12-24--clone-lookup-experiment)
measured a 22-second saving across the 40 targets.

**[Variable names](https://github.com/dominique-unruh/gaudis-crypt/blob/2e41ec7752bd40de24dfd5e3e9904ccfc5254aff/GaudisCrypt/Language/Variables.lean#L552).**
The kernel checks literal keys and [prefix lengths](https://github.com/dominique-unruh/gaudis-crypt/blob/2e41ec7752bd40de24dfd5e3e9904ccfc5254aff/GaudisCrypt/Syntax/ClonePath.lean)
on explicit character lists. [Clone paths](https://github.com/dominique-unruh/gaudis-crypt/blob/2e41ec7752bd40de24dfd5e3e9904ccfc5254aff/GaudisCrypt/Syntax/Theory.lean#L485)
use the same lists to prove concatenation, keeping any abstract suffix intact.
The name encoding and the generated instance types are unchanged. In a
[nested-clone prototype](TacticReview.md#2026-12-26--variable-name-proofs),
the outer clone took 1.86 seconds, down from 38.32 seconds.

**[Fresh variables](https://github.com/dominique-unruh/gaudis-crypt/blob/2e41ec7752bd40de24dfd5e3e9904ccfc5254aff/GaudisCrypt/Logic/FreshVariable.lean).**
`VariableName.named` constructs a typed variable from a string.
`VariableName.exists_fresh` produces a name outside any finite set of globals
and proves disjointness. The existing fresh-lens helpers share the constructor.
The switching proof can now refer to its local Boolean flag by name.

**[Restriction solver](https://github.com/dominique-unruh/gaudis-crypt/blob/2e41ec7752bd40de24dfd5e3e9904ccfc5254aff/GaudisCrypt/Logic/Restriction.lean).**
`procedure_globals` lets the solver recover the module behind an extracted
procedure. When a bound still contains an unresolved reduction, the solver can
bound the globals using the original typed module expression. The typing proof
provides termination. Reduction can discard an argument, so this bound may
include unused variables. It justifies inclusion in one direction only.
When key comparison cannot distinguish two closed clone paths, the solver
proves that their full names differ. This lets `SHA3Indiff.security` apply
`Sponge.conclusion` without listing the simulator's globals by hand.

## Shared library impact

The [switching proof](https://github.com/dominique-unruh/gaudis-crypt/blob/2e41ec7752bd40de24dfd5e3e9904ccfc5254aff/GaudisCrypt/Lib/EC/Strong_RP_RF.lean) takes an explicit
`Z : Module.Varset` and restricts the oracle with `{-Dist, -Z}`.
SHA-3 passes the state to protect explicitly. Intermediate lemmas exclude
both the adversary and an extra set `Z`. The two share a named restriction.
The solver follows proved equalities on the right of a subset goal, which
keeps the conversions out of proof scripts. See the
[comparison of the three encodings](ExplicitRestrictions.md). Explicit exclusions made the earlier
losslessness transfer proof and its three SHA-3 instantiations redundant.
Both files have been removed.

**[Imported restrictions](https://github.com/dominique-unruh/gaudis-crypt/commit/2e41ec7752bd40de24dfd5e3e9904ccfc5254aff).**
Moving the code to a separate package exposed a file-name check in
`DeclareModule.inScope`. It skipped imported definitions outside Gaudí’s
examples and library. For example, `-Bounder` lost the counter it was meant to
exclude. Gaudí now uses the import graph to find modules that can refer to
`varLens`. A regression checks that an imported wrapper still excludes the
global used by its callee. The definition of `glob` is unchanged.

## Verification before extraction

All 40 SHA-3 targets and the complete Gaudí build passed, including BR93
and Pedersen. Lean checked 16,753 theorem types against the first explicit
version. Across the same 30 recompiled SHA-3 modules the sum of module times
rose 1.7%. See [verification and timing](ExplicitRestrictions.md#verification).

Against `c8be13d`, 21 selected statements work directly and 16 intermediate
lemmas recover their previous statements with empty `Z`. The 38 axiom checks
reported only `propext`, `Classical.choice` and `Quot.sound`.
