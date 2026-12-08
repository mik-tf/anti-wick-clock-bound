# Provenance of "Anti-Wick quantization of the null-cone clock bound: Toeplitz restoration, Kadison-Schwarz bounds, and persistent vacuum failure for an entire smoothing"

Author: Michaël Perreault (Independent researcher, ORCID https://orcid.org/0009-0003-0017-7658)
Date: 2026-12-07

## Timeline

| Date | Step |
|---|---|
| 2026-12-07 | Initial exploration of anti-Wick (Husimi) ordering of the one-mode null-cone clock model under Sylvester diagonal scaling (K = 40 to 600 at kappa = 1.0) and 50-digit to 120-digit mpmath arithmetic. |
| 2026-12-07 | Analytic proofs of Berezin-Toeplitz restoration, Kadison-Schwarz quadratic operator family, exact Bargmann-Fock recurrence, and finiteness domain s < Lambda; formalization of 13 core algebraic and positivity theorems in Lean 4 v4.36.0 (`lean/AntiWickClock/Core.lean`, zero `sorry`, standard axioms only). |
| 2026-12-07 | Outward-rounded 120-digit interval arithmetic certification (`certify_h1_interval.py`, `mpmath.iv` + Daleckii-Krein Frobenius Lipschitz bound) certifying vacuum slack <= -2.266e13 at eps = 0.1, kappa = 8.0, K = 160 (`h1_interval_certificate.json`). |
| 2026-12-07 | Final manuscript (`paper.md`), companion introductory text (`intro/intro.md`), release metadata (`README.md`, `CITATION.cff`, `.zenodo.json`, `LICENSE`, `LICENSE-paper.md`), and clean PDF builds (0 errors, 0 overfull boxes). |

## Verification Summary

- **Lean 4 (`lean/`):** Built with Lean 4 `v4.36.0` (zero external dependencies). `lake build && lake env lean AxiomCheck.lean` verified 13/13 theorems with zero `sorry` and standard axioms `propext`, `Classical.choice`, `Quot.sound` only.
- **Interval certification (`certify_h1_interval.py`):** 120-digit outward-rounded `mpmath.iv` certificate at `eps = 0.1`, `kappa = 8.0`, `K = 160`, certifying `<0|tau_aw|0> <= 3.26898965294768`, mode `j = 75` slack `<= -2.02981e6`, and mode `j = 79` slack `<= -2.26686e13`.

## SHA-256 Checksums

| Artifact | SHA-256 |
|---|---|
| `paper.md` | `896da98ca3247f22df7262ec56d509eabb13fb6ada58e03c4280ebcaf718da36` |
| `intro/intro.md` | `a8adc3638a5022f162596ae8c60c8ba287f8466d9e958b0c63fa734a6f7505e2` |
| `certify_h1_interval.py` | `df2d8ce19c0b44d241c900816e9a9a5174c50c3870a7845c2c49dae587a37959` |
| `h1_interval_certificate.json` | `3bc3e51b7037582c9b60967209f8626b6e2c05edc6f9ffa3c8bf051023c139c4` |
| `lean/AntiWickClock/Core.lean` | `9fdddd2f0d902f3e142006c4608969624fa5aebe3808129baa8c21817e39b769` |
| `lean/AxiomCheck.lean` | `d54d7facdf32e92a0692113a5c01240a72b3a60f9ad3d2d0f8587da60389bb7f` |
