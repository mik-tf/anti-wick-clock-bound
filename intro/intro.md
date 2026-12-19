---
title: 'Does phase-space smoothing save the quantum clock bound? `\\[1.2ex]\large\itshape`{=latex} An introduction to Anti-Wick quantization of the null-cone clock bound: Toeplitz restoration, Kadison-Schwarz bounds, and persistent vacuum failure'
description: "An accessible introduction to what anti-Wick (Husimi) phase-space averaging restores in the quantized null-cone clock inequality, and why the truncated functional-calculus operator inequality still fails on the vacuum at K = 160, kappa = 8 even for an entire Gaussian smoothing."
author: "Michaël Perreault"
date: "2026-12-19"
format: "article"
mainfont: "Latin Modern Roman"
mainfontoptions: "SmallCapsFont=Latin Modern Roman Caps"
sansfont: "Latin Modern Sans"
monofont: "Latin Modern Mono"
greekfont: "cmunrm.otf"
greekfontoptions: "BoldFont=cmunbx.otf,ItalicFont=cmunti.otf,BoldItalicFont=cmunbi.otf"
toc: false
header_footer_policy: "all"
footer: "© 2026 Michaël Perreault · CC BY 4.0"
pageof: true
date_footer: "YYYY-MM-DD"
header_title: "Does phase-space smoothing save the quantum clock bound?"
---

**Abstract.** This companion introduction to the research paper *Anti-Wick quantization of the null-cone clock bound: Toeplitz restoration, Kadison-Schwarz bounds, and persistent vacuum failure for an entire smoothing* explains what anti-Wick (Husimi) phase-space averaging restores in the one-mode quantized null-cone clock model, and why the truncated functional-calculus inequality $(\tau_{\mathrm{aw}})_K \ge F_\varepsilon((\ell_{\mathrm{aw}})_K)$ still fails on the vacuum at $K = 160, \kappa = 8$ even after Gaussian smoothing.

**Keywords.** Anti-Wick quantization; Berezin-Toeplitz operators; Husimi distribution; null-cone clock bound; Kadison-Schwarz inequality.

*Version 1.1, 2026-12-19. This work is licensed under CC BY 4.0. Archived at https://doi.org/10.5281/zenodo.24962126.*

In classical general relativity, a narrow beam of light moving along a vacuum null cone obeys a strict tradeoff: the more its cross-section stretches and twists (measured by a hyperbolic length $\ell$), the longer the affine clock $\tau$ must run, obeying a sharp convex lower bound $\tau \ge F_\varepsilon(\ell)$. When we quantize this model into a single harmonic mode, the classical variables become non-commuting operators $\hat Q$ and $\hat P$. Earlier work showed that in the standard symmetric (Weyl) ordering, the expectation inequality still holds, but the full operator inequality $\hat\tau \ge F_\varepsilon(\hat\ell)$ fails on the vacuum at every value of the Planck ratio $\kappa$.

A natural next question is whether changing the quantization rule to *anti-Wick* (or *Husimi*) ordering saves the operator inequality. Unlike Weyl ordering, anti-Wick ordering represents every observable as a genuine positive probability average over classical phase-space wave packets. It also automatically smooths the sharp corner in $|x|$ into an infinitely smooth entire function $\phi(x) = x\mathrm{erf}(x) + e^{-x^2}/\sqrt{\pi}$. Our paper proves a sharp split answer: anti-Wick ordering unconditionally restores two exact operator bounds, yet the truncated functional-calculus inequality $(\tau_{\mathrm{aw}})_K \ge F_\varepsilon((\ell_{\mathrm{aw}})_K)$ still fails on the vacuum at $K = 160, \kappa = 8$ (while passing to the untruncated operator remains open).

# Three ways to ask the same quantum inequality {#sec.three}

Once a classical inequality $\tau \ge F_\varepsilon(\ell)$ is quantized, three distinct operator statements can be asked:

1. **Expectation inequality:** Does the average clock value beat $F_\varepsilon$ of the average length in every quantum state?
2. **Toeplitz (averaged) operator inequality:** Does $\mathrm{Op}_{\mathrm{aw}}(\tau) \ge \mathrm{Op}_{\mathrm{aw}}(F_\varepsilon(\ell))$ hold as an inequality between quadratic forms?
3. **Functional-calculus operator inequality:** Does $\tau_{\mathrm{aw}} \ge F_\varepsilon(\ell_{\mathrm{aw}})$ hold, where $F_\varepsilon$ is applied directly to the quantized length operator $\ell_{\mathrm{aw}}$?

In classical probability, statements 2 and 3 are linked by Jensen's inequality whenever $F_\varepsilon$ is convex. In quantum mechanics, however, replacing a classical average by a positive operator map only preserves Jensen's inequality in general for *operator-convex* functions, and $F_\varepsilon$ grows like $\exp(\ell^2 / (4\Lambda))$, which is far from operator convex.

# What anti-Wick ordering genuinely restores {#sec.restores}

Because the Husimi distribution $Q_\psi(q,p)$ is a true nonnegative probability density on phase space, the pointwise classical bound $\tau(q,p) \ge F_\varepsilon(\ell(q,p))$ transfers directly to the Toeplitz operator inequality $\tau_{\mathrm{aw}} \ge \mathrm{Op}_{\mathrm{aw}}(F_\varepsilon(\ell))$ across the entire finiteness domain $s < \Lambda$ (for $\varepsilon = 0.1$, all $\kappa < 9.29$).

Using Kadison's Schwarz inequality $\mathrm{Op}_{\mathrm{aw}}(\ell^2) \ge \ell_{\mathrm{aw}}^2$, anti-Wick ordering also proves a stronger quadratic family of operator bounds $\tau_{\mathrm{aw}} \ge A(c) I + \ell_{\mathrm{aw}}^2 / W(c)$ for every measurable profile $c : [0,\Lambda] \to \mathbb{R}$. Taking expectations and optimizing over $c$ yields the variance-strengthened bound $\langle\tau_{\mathrm{aw}}\rangle \ge F^{(M)}(\langle\ell_{\mathrm{aw}}^2\rangle^{1/2}) \ge F_\varepsilon(\langle\ell_{\mathrm{aw}}^2\rangle^{1/2}) \ge F_\varepsilon(\langle\ell_{\mathrm{aw}}\rangle)$ in every quantum state (where $F^{(M)} \ge F_\varepsilon$ is the discrete $M$-step bound). Elementary discrete algebraic and scalar positivity steps supporting these derivations are checked in Lean 4 with zero `sorry` and standard axioms only.

# Why the truncated functional-calculus bound looks saved, yet still fails {#sec.fails}

When we test $(\tau_{\mathrm{aw}})_K \ge F_\varepsilon((\ell_{\mathrm{aw}})_K)$ on truncated Fock matrices at $\kappa = 1$, ordinary double precision makes the inequality look completely restored: after Sylvester diagonal scaling removes condition-number overflow, the worst generalized eigenvalue ratio stays frozen at $0.946714 < 1$ to seven significant digits up to cutoff $K = 600$ (nearly three times the Weyl failure cutoff $K_c = 222$).

Going to 100-digit and 120-digit arithmetic uncovers why. Replacing $|x|$ by the entire Gaussian-smoothed function $\phi(x)$ destroys Weyl ordering's slow power-law vacuum tail, replacing it with an exponentially decaying tail $w(E) \sim e^{-4.45 E}$. At $\kappa = 1$, that exponential decay hides the crossover until $K \approx 7{,}000$, far below double-precision reach. Pushing the coupling up to $\kappa = 8.0$ (still inside the finiteness domain $s/\Lambda \approx 0.861 < 1$, where $\langle 0|\tau_{\mathrm{aw}}|0\rangle \le 3.27$) brings the crossover down to $K = 160$, where outward-rounded 120-digit interval arithmetic certifies that $\langle 0|F_\varepsilon((\ell_{\mathrm{aw}})_{160})|0\rangle$ exceeds $\langle 0|\tau_{\mathrm{aw}}|0\rangle$ by thirteen orders of magnitude.

![Exponential vacuum tail versus Gaussian clock growth at kappa = 8 and the split outcome in anti-Wick ordering.](figures/fig1_antiwick_crossover.pdf){width=96%}

Figure 1 summarizes both halves of the picture: in panel (a), the Gaussian clock growth $(s/(4\Lambda)) E^2$ overtakes the linear decay rate $4.45 E$ of the vacuum spectral weights above $E_* \approx 20.7$ at $\kappa = 8$, producing the certified truncated violation at $K = 160$; panel (b) contrasts the two unconditionally restored bounds with the truncated functional-calculus failure.

# What this teaches about smoothing and non-commutativity {#sec.lesson}

The truncated vacuum failure of $(\tau_{\mathrm{aw}})_K \ge F_\varepsilon((\ell_{\mathrm{aw}})_K)$ carries two clean lessons. First, it gives a concrete physical separation between Berezin-Toeplitz positivity (which restores $\tau_{\mathrm{aw}} \ge \mathrm{Op}_{\mathrm{aw}}(F_\varepsilon(\ell))$) and non-operator-convex functional calculus (which already fails at $K = 160, \kappa = 8$ even after Husimi averaging; extending this refutation to the untruncated operator remains open pending an analytic moment-radius proof). Second, it sharpens the no-smoothing question from our companion study of analytic vectors: even an entire order-2 smoothing with zero singularities in the finite complex plane still exhibits an exponential vacuum tail rather than a Gaussian tail across $K \in \{120, 160, 200\}$, pointing to non-commutativity between $\phi(Q)$ and $\phi(P)$ itself as the root obstruction.

# Use of AI {#sec.ai .unnumbered}

Claude (Anthropic) and Gemini (Google) were used in December 2026, under the author's direction, for drafting, figures and checks.

# Read the research paper {#sec.read .unnumbered}

This introductory text accompanies *Anti-Wick quantization of the null-cone clock bound: Toeplitz restoration, Kadison-Schwarz bounds, and persistent vacuum failure for an entire smoothing*, by Michaël Perreault, archived at [doi:10.5281/zenodo.24962126](https://doi.org/10.5281/zenodo.24962126) and stored in the same repository (`paper.md`).

# References {#sec.refs .unnumbered}

- [Ber74] F. A. Berezin, *Quantization*, Math. USSR Izvestiya 8 (1974), 1109 to 1165.
- [HP03] F. Hansen and G. K. Pedersen, *Jensen's operator inequality*, Bull. London Math. Soc. 35 (2003), 553 to 564.
- [Kad52] R. V. Kadison, *A generalized Schwarz inequality and algebraic invariants for operator algebras*, Ann. of Math. 56 (1952), 494 to 503.
- [Lie73] E. H. Lieb, *The classical limit of quantum spin systems*, Comm. Math. Phys. 31 (1973), 327 to 340.
- [Sim80] B. Simon, *The classical limit of quantum partition functions*, Comm. Math. Phys. 71 (1980), 247 to 276.
