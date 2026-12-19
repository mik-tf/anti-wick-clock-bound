# Provenance of "Anti-Wick quantization of the null-cone clock bound: Toeplitz restoration, Kadison-Schwarz bounds, and persistent vacuum failure for an entire smoothing"

Author: Michaël Perreault (Independent researcher, ORCID https://orcid.org/0009-0003-0017-7658)
Date: 2026-12-19

## Timeline

| Date | Step |
|---|---|
| 2026-12-07 | Initial exploration of anti-Wick (Husimi) ordering of the one-mode null-cone clock model under Sylvester diagonal scaling (K = 40 to 600 at kappa = 1.0) and 50-digit to 120-digit mpmath arithmetic. |
| 2026-12-07 | Analytic proofs of Berezin-Toeplitz restoration, Kadison-Schwarz quadratic operator family, exact Bargmann-Fock recurrence, and finiteness domain s < Lambda; formalization of 13 core algebraic and positivity theorems in Lean 4 v4.36.0 (`lean/AntiWickClock/Core.lean`, zero `sorry`, standard axioms only). |
| 2026-12-07 | Outward-rounded 120-digit interval arithmetic certification (`certify_h1_interval.py`, `mpmath.iv` + Daleckii-Krein Frobenius Lipschitz bound) certifying vacuum slack <= -2.266e13 at eps = 0.1, kappa = 8.0, K = 160 (`h1_interval_certificate.json`). |
| 2026-12-07 | Final manuscript (`paper.md`), companion introductory text (`intro/intro.md`), release metadata (`README.md`, `CITATION.cff`, `.zenodo.json`, `LICENSE`, `LICENSE-paper.md`), and clean PDF builds (0 errors, 0 overfull boxes). |
| 2026-12-19 | Version 1.1 errata: tightened abstract, introduction, Theorem 4 heading, and discussion to truncated K = 160, kappa = 8 scope; corrected Theorem 1(b) variational supremum to discrete F^(M)(D) >= F_eps(D) over measurable c on [0, Lambda]; clarified Lean 4 scope as 13 elementary discrete/scalar checks; added intro visual figure (`intro/figures/make_intro_figure.py`) and canonical front matter; cleaned source comments and reference DOI formatting; rebuilt clean PDFs. |

## Verification Summary

- **Lean 4 (`lean/`):** Built with Lean 4 `v4.36.0` (zero external dependencies). `lake build && lake env lean AxiomCheck.lean` verified 13/13 theorems with zero `sorry` and standard axioms `propext`, `Classical.choice`, `Quot.sound` only.
- **Interval certification (`certify_h1_interval.py`):** 120-digit outward-rounded `mpmath.iv` certificate at `eps = 0.1`, `kappa = 8.0`, `K = 160`, certifying `<0|tau_aw|0> <= 3.26898965294768`, mode `j = 75` slack `<= -2.02981e6`, and mode `j = 79` slack `<= -2.26686e13`.

## SHA-256 Checksums

| Artifact | SHA-256 |
|---|---|
| `paper.md` | `369543907e8d606e8318095e550e6518c6458fe15d513150d5998a528b2b4973` |
| `intro/intro.md` | `798a70c258b35991035092f62a3b1d318f2ea50e04c21d1eabe1dc12dd6800ff` |
| `intro/figures/make_intro_figure.py` | `3f4d99d0c29340b66ce438e822de8a18e5a6bb75ee091b240f6b5c165a5654fe` |
| `certify_h1_interval.py` | `dd9265ae8b626ebd8fd1f7e56e7938754da6935e0d3f7d0b90492343a46efa92` |
| `h1_interval_certificate.json` | `3bc3e51b7037582c9b60967209f8626b6e2c05edc6f9ffa3c8bf051023c139c4` |
| `lean/AntiWickClock/Core.lean` | `c59386d31729ca5f34de590734f437c81a1d1bec2a0fd8ff5c5f56e9b6cf4a02` |
| `lean/AxiomCheck.lean` | `d54d7facdf32e92a0692113a5c01240a72b3a60f9ad3d2d0f8587da60389bb7f` |
