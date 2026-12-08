# Anti-Wick quantization of the null-cone clock bound: Toeplitz restoration, Kadison-Schwarz bounds, and persistent vacuum failure for an entire smoothing

Author: Michaël Perreault (Independent researcher, ORCID https://orcid.org/0009-0003-0017-7658)

Version 1.0.1, 2026-12-08.

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24962126.svg)](https://doi.org/10.5281/zenodo.24962126)

In the one-mode quantized null-cone clock model, we settle the anti-Wick (Berezin-Toeplitz / Husimi) ordering of the clock and length operators, where $|x|$ is smoothed to the entire order-2 function $\phi(x) = x\mathrm{erf}(x) + e^{-x^2}/\sqrt{\pi}$. We prove a sharp split result: across the exact Bargmann finiteness domain $s < \Lambda$, anti-Wick quantization unconditionally restores the Berezin-Toeplitz quadratic-form bound $\tau_{\mathrm{aw}} \ge \mathrm{Op}_{\mathrm{aw}}(F_\varepsilon(\ell))$ and the Kadison-Schwarz quadratic operator family $\tau_{\mathrm{aw}} \ge A(c)I + \ell_{\mathrm{aw}}^2/W(c)$ ($c > 0$), with 13 core algebraic and positivity theorems machine-checked in Lean 4 (`v4.36.0`, zero `sorry`, standard axioms only); yet the functional-calculus operator inequality $\tau_{\mathrm{aw}} \ge F_\varepsilon(\ell_{\mathrm{aw}})$ still fails on the vacuum, certified by 120-digit outward-rounded interval arithmetic at $\varepsilon = 0.1$, $\kappa = 8.0$, $K = 160$ (vacuum slack $\le -2.266 \times 10^{13}$).

Source: [paper.md](paper.md). Text and certificate data: CC BY 4.0 ([LICENSE-paper.md](LICENSE-paper.md)). Code in `lean/` and `certify_h1_interval.py`: MIT ([LICENSE](LICENSE)).

Archive contents: `paper.md` and `anti-wick-clock-bound.pdf`; `intro/` (companion introductory text `intro/intro.md` and `intro/does-phase-space-smoothing-save-the-quantum-clock-bound.pdf`); `lean/` (self-contained Lean 4 `v4.36.0` development `lean/AntiWickClock/Core.lean`, `lean/AxiomCheck.lean`, `lean/lakefile.lean`, and `lean/lean-toolchain`); `certify_h1_interval.py` and `h1_interval_certificate.json` (120-digit `mpmath.iv` outward-rounded interval certificate); `PROVENANCE.md`.

## Re-run

- Lean 4: `cd lean && lake build && lake env lean AxiomCheck.lean`
- Interval certificate: `python3 certify_h1_interval.py`

## Cite as

Perreault, M. Anti-Wick quantization of the null-cone clock bound: Toeplitz restoration, Kadison-Schwarz bounds, and persistent vacuum failure for an entire smoothing, version 1.0.1. Zenodo. https://doi.org/10.5281/zenodo.24962126 (source: https://github.com/mik-tf/anti-wick-clock-bound). See [CITATION.cff](CITATION.cff).
