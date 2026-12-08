import Lake
open Lake DSL

package antiwick_clock_lean where
  leanOptions := #[⟨`autoImplicit, false⟩]

@[default_target] lean_lib AntiWickClock where
  roots := #[`AntiWickClock.Core]
