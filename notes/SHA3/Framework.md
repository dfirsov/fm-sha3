# Gaudí definitions used by SHA-3

Run `lake build` from the repository root to obtain the Gaudí revision pinned in
[lakefile.toml](../../lakefile.toml). The paths below start at
`.lake/packages/gaudis-crypt/GaudisCrypt/`.

| When reading the port | Where to look in Gaudí |
| --- | --- |
| A module has a single procedure, such as `distinguish`. A caller can pass either the record or its procedure field, depending on the expected type. | `Syntax/ModuleSyntax.lean` defines the record and generates bounds on its globals. |
| Two clones use the same types but own distinct counters or maps. | `Syntax/Theory.lean` instantiates declarations. `Syntax/ClonePath.lean` and `Language/Variables.lean` describe how clone paths distinguish variable names. |
| A theorem application such as `L(M, Z)` passes module arguments and requires proofs of their restrictions. | `Logic/ECModuleBinders.lean` elaborates the application. `Logic/Restriction.lean` proves disjointness using local hypotheses and bounds on globals. |
| A frame proof needs to show that a call preserves part of the state. | `FVP.fvP_le_globals` in `Logic/GlobalsFootprint.lean` relates the variables a module can touch to its globals. |
| A proof uses shared random-oracle, sampling or switching lemmas. | Start with `Lib/EC/PROM.lean`, `Lib/EC/DListSample.lean` and `Lib/EC/Strong_RP_RF.lean`. |

For concrete applications see the [clone inventory](Dependencies.md#non-local-clones-and-nested-theories)
and [oracle restrictions](ExplicitRestrictions.md).
