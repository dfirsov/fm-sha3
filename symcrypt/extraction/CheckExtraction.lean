import Symcrust.Code.Funs
import Lean

open Lean in
run_meta do
  let env ← getEnv
  let allowed := #[`propext, `Classical.choice, `Quot.sound, `common.wipe_slice]
  for n in #[`symcrust.sha3.sha3_variants.OneShotSha3.Insts.SymcrustHashOneShotHash.hash,
             `symcrust.sha3.shake_variants.OneShotShake.Insts.SymcrustHashOneShotXof.xof] do
    unless env.find? n matches some (.defnInfo _) do
      throwError "Missing extracted definition {n}"
    let axs ← collectAxioms n
    let extra := axs.filter fun a => !allowed.contains a
    unless extra.isEmpty do
      throwError "{n} has unexpected dependencies {extra}"
    logInfo m!"{n} depends on {axs}"
