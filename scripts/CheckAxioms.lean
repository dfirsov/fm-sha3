import SHA3
import Lean

/-! Run with `lake env lean scripts/CheckAxioms.lean` after building the library.
Check the logical dependencies of the named results, including intermediate game hops.
Explicit theorem hypotheses remain part of the statements. -/

open Lean in
run_meta do
  let allowed := #[`propext, `Classical.choice, `Quot.sound]
  let results := #[
    `GaudisCrypt.SHA3.ConcreteF.DoubleBounding,
    `GaudisCrypt.SHA3.ConcreteF.Real_Concrete,
    `GaudisCrypt.SHA3.ConcreteF.Real_GReal',
    `GaudisCrypt.SHA3.Gcol.Pr_G1col,
    `GaudisCrypt.SHA3.Gconcl.Real_Ideal,
    `GaudisCrypt.SHA3.Gconcl_list.A_lossless,
    `GaudisCrypt.SHA3.Gconcl_list.Ideal_lossless,
    `GaudisCrypt.SHA3.Gconcl_list.Inefficient_Real_Ideal,
    `GaudisCrypt.SHA3.Gconcl_list.Neg_D_lossless,
    `GaudisCrypt.SHA3.Gconcl_list.Real_Ideal,
    `GaudisCrypt.SHA3.Gconcl_list.Real_lossless,
    `GaudisCrypt.SHA3.Gconcl_list.concl,
    `GaudisCrypt.SHA3.Gconcl_list.neg_D_concl,
    `GaudisCrypt.SHA3.Gext.Pr_ext,
    `GaudisCrypt.SHA3.Gext.Real_G2,
    `GaudisCrypt.SHA3.Handle.CF_G1,
    `GaudisCrypt.SHA3.Handle.Real_G1,
    `GaudisCrypt.SHA3.Impl.Jasmin.Correctness.keccak_1600_correct,
    `GaudisCrypt.SHA3.Impl.Jasmin.Correctness.keccak_1600_sponge,
    `GaudisCrypt.SHA3.Impl.Jasmin.Keccak_1600_ref_CT_proof.keccak_1600_ct,
    `GaudisCrypt.SHA3.Impl.Jasmin.Keccak_1600_ref_CT_proof.keccak_1600_export_ct,
    `GaudisCrypt.SHA3.Impl.Jasmin.Keccak_f1600_fun.keccak_f1600_instantiation,
    `GaudisCrypt.SHA3.IndifRO_is_secure.coll_resistant_if_indifferentiable,
    `GaudisCrypt.SHA3.IndifRO_is_secure.preimage_resistant_if_indifferentiable,
    `GaudisCrypt.SHA3.IndifRO_is_secure.second_preimage_resistant_if_indifferentiable,
    `GaudisCrypt.SHA3.MainTheorem.SHA3Indiff,
    `GaudisCrypt.SHA3.MainTheorem.SHA3OIndiff,
    `GaudisCrypt.SHA3.SHA3Indiff.SHA3Indiff,
    `GaudisCrypt.SHA3.SHA3Indiff.security,
    `GaudisCrypt.SHA3.SHA3OSecurity.Collision.Sponge_collision_resistant,
    `GaudisCrypt.SHA3.SHA3OSecurity.Preimage.Sponge_preimage_resistant,
    `GaudisCrypt.SHA3.SHA3OSecurity.SecondPreimage.Sponge_second_preimage_resistant,
    `GaudisCrypt.SHA3.SHA3Security.Collision.Sponge_coll_resistant,
    `GaudisCrypt.SHA3.SHA3Security.Preimage.Sponge_preimage_resistant,
    `GaudisCrypt.SHA3.SHA3Security.SHA3_Collision.SHA3_coll_resistant,
    `GaudisCrypt.SHA3.SHA3Security.SecondPreimage.Sponge_second_preimage_resistant,
    `GaudisCrypt.SHA3.SHA3_OIndiff.SHA3OIndiff,
    `GaudisCrypt.SHA3.SLCommon.Pr_restr,
    `GaudisCrypt.SHA3.SecureORO.RO_is_collision_resistant,
    `GaudisCrypt.SHA3.SecureORO.RO_is_preimage_resistant,
    `GaudisCrypt.SHA3.SecureORO.RO_is_second_preimage_resistant,
    `GaudisCrypt.SHA3.Sponge.conclusion
  ]
  let env ← getEnv
  for result in results do
    unless env.find? result matches some (.thmInfo _) do
      throwError "Expected a theorem named {result}"
    let extra := (← collectAxioms result).filter fun a => !allowed.contains a
    unless extra.isEmpty do
      throwError "{result} depends on unexpected axioms {extra}"
  logInfo m!"Checked {results.size} SHA-3 theorems."
