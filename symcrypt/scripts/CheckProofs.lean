import GaudiSymcrypt
import Lean

/-! Check the two generic results and report their dependencies. The Rust extraction
and native computations have a different trust boundary from the root package. -/

open Lean in
run_meta do
  let results := #[`GaudisCrypt.SHA3.Impl.Rust.rust_sha3_sponge,
    `GaudisCrypt.SHA3.Impl.Rust.rust_shake_sponge]
  let env ← getEnv
  for result in results do
    unless env.find? result matches some (.thmInfo _) do
      throwError "Expected a theorem named {result}"
    let axioms ← collectAxioms result
    if axioms.contains ``sorryAx then
      throwError "{result} depends on sorryAx"
    logInfo m!"{result} depends on {axioms}"
