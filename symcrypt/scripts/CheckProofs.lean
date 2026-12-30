import GaudiSymcrypt
import Lean

/-! Audit the bridge separately from the root proofs. SymCrypt uses native
computation for closed expressions and assumes the memory-wipe specification. -/

open Lean

/-- Recognize Lean's generated native decision axioms by name and statement. -/
private def isNativeCheck (env : Environment) (n : Name) : Bool := Id.run do
  let some idx := env.getModuleIdxFor? n | return false
  let mod := env.header.moduleNames[idx.toNat]!
  unless (`Spec).isPrefixOf mod || (`Symcrust).isPrefixOf mod do return false
  let .str (.str (.str _ "_native") tactic) suffix := n | return false
  unless (tactic == "native_decide" || tactic == "bv_decide") && suffix.startsWith "ax_" do
    return false
  let some (.axiomInfo ax) := env.find? n | return false
  let some (ty, _, rhs) := ax.type.eq? | return false
  return ty.isConstOf ``Bool && rhs.isConstOf ``Bool.true

run_meta do
  let results := #[
    `GaudisCrypt.SHA3.Impl.Rust.hash_eq,
    `GaudisCrypt.SHA3.Impl.Rust.rustShake256_eq,
    `GaudisCrypt.SHA3.Impl.Rust.rust_sha3_256_sponge,
    `GaudisCrypt.SHA3.Impl.Rust.rust_sha3_256_sponge_keccak,
    `GaudisCrypt.SHA3.Impl.Rust.rust_shake256_sponge,
    `GaudisCrypt.SHA3.Impl.Rust.rust_sha3_sponge,
    `GaudisCrypt.SHA3.Impl.Rust.rust_shake_sponge]
  let allowed := #[`propext, `Classical.choice, `Quot.sound,
    `common.wipe_slice, `symcrust.common.wipe_slice.spec]
  let env ← getEnv
  for result in results do
    unless env.find? result matches some (.thmInfo _) do
      throwError "Expected a theorem named {result}"
    let axioms ← collectAxioms result
    let extra := axioms.filter fun a => !allowed.contains a && !isNativeCheck env a
    unless extra.isEmpty do
      throwError "{result} depends on unexpected axioms {extra}"
    logInfo m!"Checked {result} ({(axioms.filter (isNativeCheck env)).size} native checks)"
