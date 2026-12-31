# Oracle restrictions for wrapped distinguishers

A wrapper `A(D)` may use only part of the state of `D`. An oracle disjoint
from `A(D)` could therefore modify a variable of `D`. To apply a losslessness
hypothesis that requires the oracle to avoid all of `D`, pass the extra
variables explicitly.

## State the assumption

[SLCommon.lean](../../SHA3/SmartCounter/SLCommon.lean) names the game state
once as `counterGameVars P CO`. Both the distinguisher and the additional
set of variables must be disjoint from that state.

```lean
variable (D : DISTINGUISHER) [Module.Declared D (counterGameVars P CO)]
variable (Z : Module.Varset) [Module.Declared Z (counterGameVars P CO)]

variable (D_ll : ∀ (F <: DFUNCTIONALITY {-D, -Z}), ∀ (P <: DPRIMITIVE {-D, -Z}),
  islossless P.f → islossless P.fi → islossless F.f → islossless D(F, P).distinguish)
```

The binders on `F` and `P` require both oracles to avoid the globals of `D`
and every variable in `Z`. The extra set leaves the globals of `D` unchanged.

## Share the game state

[SHA3Indiff.lean](../../SHA3/SHA3Indiff.lean) defines `indiffGameVars` once.
[SHA3_OIndiff.lean](../../SHA3/SHA3_OIndiff.lean) extends it for failing oracles.

```lean
noncomputable abbrev oIndiffGameVars : Finset VariableName := by
  ec_region indiffGameVars, Counter, OSimulator

declare module Dist <: ODISTINGUISHER {-oIndiffGameVars}
```

Each security development adds its oracle tables and counters in
`securityGameVars`. The adversary declaration lists any further exclusions
specific to the game, such as the second-preimage challenge.

## Instantiate the assumption

In [Gconcl_list.lean](../../SHA3/SmartCounter/Gconcl_list.lean), the call
`Gconcl.Real_Ideal(A(D), (Module.varset (by ec_region D, Z, C)))` passes
the wrapper as the distinguisher. The second argument combines the globals
of the underlying `D`, the incoming exclusions `Z` and the counter module
`C`. This lets the proof use the original losslessness hypothesis for `D`.

At the public boundary in [SHA3Indiff.lean](../../SHA3/SHA3Indiff.lean),
`security(Dist, (Module.varset ∅))` leaves only the exclusion for `Dist`.
Use the empty set when the caller needs no further exclusions.

These restrictions concern state. To specify which oracle procedures a
distinguisher may call, see [E2](Exceptions.md#e2-procedure-specific-oracle-restrictions).
