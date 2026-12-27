---
title: "Anti-Wick quantization of the null-cone clock bound: Toeplitz restoration, Kadison-Schwarz bounds, and persistent vacuum failure for an entire smoothing"
description: "We settle the anti-Wick (Husimi) ordering of the one-mode quantized null-cone clock model: the Berezin-Toeplitz form bound and a Kadison-Schwarz quadratic operator family hold unconditionally across s < Lambda, while 120-digit outward-rounded interval arithmetic refutes the truncated functional-calculus inequality (tau_aw)_K >= F_eps((ell_aw)_K) on the vacuum at kappa = 8, K = 160 (passing to the untruncated operator remains open)."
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
header_title: "Anti-Wick quantization of the null-cone clock bound"
---

*Corresponding author: Michaël Perreault, independent researcher, ORCID 0009-0003-0017-7658. Archived at https://doi.org/10.5281/zenodo.24962126.*

**Abstract.** In the one-mode quantized null-cone clock model [Per26b], the classical inequality $\tau \ge F_\varepsilon(\ell)$ survives in Weyl ordering as an expectation bound, while the operator inequality $\hat\tau \ge F_\varepsilon(\hat\ell)$ fails on the vacuum at every value of the Planck area ratio $\kappa > 0$. A companion study [Per26c] showed that replacing $|x|$ by the meromorphic smoothing $x\tanh(x/\delta)$ leaves an exponential vacuum spectral tail and posed the no-smoothing question. Here we study the anti-Wick (Berezin-Toeplitz / Husimi) quantization $\tau_{\mathrm{aw}} = \mathrm{Op}_{\mathrm{aw}}(\tau)$ and $\ell_{\mathrm{aw}} = \mathrm{Op}_{\mathrm{aw}}(\ell) = \sqrt{s}(\phi(Q)+\phi(P))$, where $\phi(x) = x\mathrm{erf}(x) + e^{-x^2}/\sqrt{\pi}$ is entire of order $2$. We prove a sharp split result. On the positive side, anti-Wick ordering unconditionally restores both the Berezin-Toeplitz quadratic-form bound $\tau_{\mathrm{aw}} \ge \mathrm{Op}_{\mathrm{aw}}(F_\varepsilon(\ell))$ and, via Kadison's Schwarz inequality, the quadratic operator family $\tau_{\mathrm{aw}} \ge A(c)I + \ell_{\mathrm{aw}}^2/W(c)$ for every measurable profile $c : [0,\Lambda] \to \mathbb{R}$, yielding the variance-strengthened expectation bound $\langle\tau_{\mathrm{aw}}\rangle \ge F^{(M)}(\langle\ell_{\mathrm{aw}}^2\rangle^{1/2}) \ge F_\varepsilon(\langle\ell_{\mathrm{aw}}^2\rangle^{1/2})$ throughout the exact Bargmann finiteness domain $s < \Lambda$ (where $F^{(M)} \ge F_\varepsilon$ is the discrete $M$-step bound of [Per26b], $M = 2N$); we also derive the exact positive-coefficient Bargmann-Fock recurrence for $\tau_{\mathrm{aw}}$ and verify 13 elementary discrete algebraic and scalar positivity steps in Lean 4 (`v4.36.0`, zero `sorry`, standard axioms only). On the negative side, 100-digit and 120-digit computations across $K \in \{120, 160, 200\}$ indicate that even this entire order-2 smoothing yields an exponential vacuum spectral tail $w(E) \sim e^{-4.45 E}$ rather than Gaussian decay. At $\varepsilon = 0.1$, $\kappa = 8.0$ ($s/\Lambda \approx 0.861 < 1$), outward-rounded 120-digit interval arithmetic certifies $\langle 0|\tau_{\mathrm{aw}}|0\rangle \le 3.2690$ while $\langle 0|F_\varepsilon((\ell_{\mathrm{aw}})_{160})|0\rangle \ge 2.266 \times 10^{13}$ (vacuum slack $\le -2.266 \times 10^{13}$), refuting the truncated functional-calculus inequality $(\tau_{\mathrm{aw}})_K \ge F_\varepsilon((\ell_{\mathrm{aw}})_K)$ on the vacuum at $K = 160, \kappa = 8$; extending this refutation to the untruncated operator $\tau_{\mathrm{aw}} \ge F_\varepsilon(\ell_{\mathrm{aw}})$ remains open pending the moment-radius statement noted in Section 6. Version 1.1 corrects three statements of version 1.0.1; see the Version history.

**Keywords.** Anti-Wick quantization; Berezin-Toeplitz operators; Husimi distribution; null-cone clock bound; Kadison-Schwarz inequality; interval arithmetic; Lean 4.

*Version 1.1, 2026-12-19. This work is licensed under CC BY 4.0. Archived at https://doi.org/10.5281/zenodo.24962126.*

# Introduction {#sec.intro}

Along a vacuum null cone in general relativity, the affine clock $\tau$ of a light beam bounds its conformal hyperbolic length $\ell$ through a sharp increasing convex function $\tau \ge F_\varepsilon(\ell)$ [Per26a], whose asymptotic growth is Gaussian in $\ell$: $\ln F_\varepsilon(\ell) \sim \ell^2 / (4\Lambda)$ with $\Lambda = \ln(1/\varepsilon)$. Quantizing a single shear mode into canonical operators $[Q, P] = i$ with bracket scale $s = \kappa(\sqrt{\varepsilon} - \varepsilon + \varepsilon^{3/2})$ produces the Weyl-ordered model of [Per26b], where $\hat\ell = \sqrt{s}(|Q| + |P|)$. In Weyl ordering, the expectation inequality $\langle\hat\tau\rangle \ge F_\varepsilon(\langle\hat\ell\rangle)$ holds in every state, whereas the operator inequality $\hat\tau \ge F_\varepsilon(\hat\ell)$ fails on the vacuum $|0\rangle$ at every $\kappa > 0$ because the kink of $|x|$ at zero generates a power-law vacuum spectral tail for $\hat\ell$ that cannot suppress $F_\varepsilon(\ell)$.

Replacing $|x|$ by a smooth approximation $g(x)$ was investigated in [Per26c] for $g(x) = x\tanh(x/\delta)$, which has simple poles at $\pm i\pi\delta/2$ and leaves an exponential vacuum spectral tail. That study left open whether any admissible smooth symbol $g$ can yield Gaussian vacuum spectral decay ($R < \infty$, the *no-smoothing question*), while [Per26b] left open whether switching from Weyl to anti-Wick (Husimi) ordering restores the operator inequality.

Anti-Wick quantization is uniquely privileged on two counts. First, it represents every observable as a genuine classical average against the nonnegative Husimi probability density $Q_\psi(q,p)$ (Berezin [Ber74], Lieb [Lie73], Simon [Sim80]). Second, it automatically replaces the singular symbol $|x|$ by its Gaussian convolution $\phi(x) = x\mathrm{erf}(x) + e^{-x^2}/\sqrt{\pi}$, an entire function of order $2$ with zero singularities in the finite complex plane.

This paper analyzes the anti-Wick ordering of the one-mode clock model with a sharp split result:

1. **Unconditional Toeplitz and Kadison-Schwarz restoration (Theorems 1 to 3).** Across the exact finiteness domain $s < \Lambda$, anti-Wick quantization restores the Berezin-Toeplitz quadratic-form bound $\tau_{\mathrm{aw}} \ge \mathrm{Op}_{\mathrm{aw}}(F_\varepsilon(\ell))$ and the entire variational family of operator inequalities $\tau_{\mathrm{aw}} \ge A(c)I + \ell_{\mathrm{aw}}^2/W(c)$ for every measurable $c : [0,\Lambda] \to \mathbb{R}$, strengthening the expectation bound to $\langle\tau_{\mathrm{aw}}\rangle \ge F^{(M)}(\langle\ell_{\mathrm{aw}}^2\rangle^{1/2}) \ge F_\varepsilon(\langle\ell_{\mathrm{aw}}^2\rangle^{1/2})$. We give an exact positive-coefficient Bargmann-Fock recurrence for $\tau_{\mathrm{aw}}$ whose diagonal entries grow as $(1 - s/\Lambda)^{-(n+1)}$, strictly dominating Weyl's exponential rate $e^{ns/\Lambda}$.
2. **Truncated vacuum failure of $(\tau_{\mathrm{aw}})_K \ge F_\varepsilon((\ell_{\mathrm{aw}})_K)$ at $K = 160$ (Theorem 4, interval-certified).** Despite looking unconditionally restored in double precision up to Fock cutoff $K = 600$ at $\kappa = 1.0$ (Sylvester-scaled generalized eigenvalue ratio frozen at $\mu_{\max} = 0.946714 < 1$ to seven digits), 100-digit and 120-digit computations indicate that the vacuum spectral tail of $\phi(Q)+\phi(P)$ decays only exponentially ($w(E) \sim e^{-4.45 E}$), not as a Gaussian. At $\varepsilon = 0.1$, $\kappa = 8.0$ ($s/\Lambda = 0.8611 < 1$), outward-rounded 120-digit interval arithmetic certifies $\langle 0|\tau_{\mathrm{aw}}|0\rangle \le 3.26899$ while $\langle 0|F_\varepsilon((\ell_{\mathrm{aw}})_{160})|0\rangle \ge 2.2668 \times 10^{13}$, refuting the truncated functional-calculus operator bound $(\tau_{\mathrm{aw}})_K \ge F_\varepsilon((\ell_{\mathrm{aw}})_K)$ on the vacuum at $K = 160$ strictly inside the finiteness domain (passing to the untruncated operator remains open; see Section 6).

# Setup and anti-Wick operators {#sec.setup}

Fix $N = 1$, $\varepsilon \in (0, 1)$, $\Lambda = \ln(1/\varepsilon)$, $h = \Lambda / 2$, and $\kappa > 0$, with $s = \kappa(\sqrt{\varepsilon} - \varepsilon + \varepsilon^{3/2})$. On phase space $\mathbb{R}^2$ with coordinates $(q, p)$ and complex coordinate $\alpha = (q + ip)/\sqrt{2}$, let $|\alpha\rangle$ be the canonical coherent states of the harmonic oscillator $a = (Q + iP)/\sqrt{2}$, resolving the identity as $\int |\alpha\rangle\langle\alpha|\,dq\,dp/(2\pi) = I$. For any measurable $f \ge 0$, the anti-Wick (Berezin-Toeplitz) quadratic form is
$$
\langle\psi \mid \mathrm{Op}_{\mathrm{aw}}(f) \mid \psi\rangle = \int_{\mathbb{R}^2} f(q,p)\, Q_\psi(q,p)\, dq\, dp, \qquad Q_\psi(q,p) = \frac{|\langle\alpha|\psi\rangle|^2}{2\pi} \ge 0.
$$
The classical one-mode shear clock and length functions of [Per26b] are $\ell(q,p) = \sqrt{s}(|q|+|p|)$ and
$$
\tau(q,p) = \varepsilon \int_0^h e^t \exp\!\Big(\frac{st}{4h^2} q^2\Big)\,dt + \varepsilon \int_0^h e^{h+t} \exp\!\Big(\frac{s}{4h} q^2 + \frac{st}{4h^2} p^2\Big)\,dt.
$$
We set $\tau_{\mathrm{aw}} := \mathrm{Op}_{\mathrm{aw}}(\tau)$ and $\ell_{\mathrm{aw}} := \mathrm{Op}_{\mathrm{aw}}(\ell)$.

Because anti-Wick quantization of a function of a single quadrature is Weyl quantization of its Gaussian convolution with vacuum variance $1/2$, we have $\ell_{\mathrm{aw}} = \sqrt{s}(\phi(Q) + \phi(P))$ where
$$
\phi(x) = \frac{1}{\sqrt{\pi}} \int_{-\infty}^{\infty} |x - u|\, e^{-u^2}\, du = x\mathrm{erf}(x) + \frac{e^{-x^2}}{\sqrt{\pi}}.
$$
Direct differentiation yields $\phi'(x) = \mathrm{erf}(x)$ and $\phi''(x) = \frac{2}{\sqrt{\pi}} e^{-x^2} > 0$, so $\phi$ is even, strictly convex, entire of order $2$, and satisfies $|x| < \phi(x) \le |x| + 1/\sqrt{\pi}$ for all $x \in \mathbb{R}$.

# Unconditional Toeplitz, Kadison-Schwarz, and Bargmann theorems {#sec.positive}

**Theorem 1 (Toeplitz and Kadison-Schwarz restoration).** *For every $N \ge 1$, $\varepsilon \in (0,1)$, and $\kappa > 0$, on the form domain of $\tau_{\mathrm{aw}}$:*

*(a) $\tau_{\mathrm{aw}} \ge \mathrm{Op}_{\mathrm{aw}}(F_\varepsilon(\ell))$ as quadratic forms.*

*(b) For every measurable profile $c : [0,\Lambda] \to \mathbb{R}$ in the discrete variational representation $F^{(M)}(D) = \sup_c(A(c) + D^2/W(c)) \ge F_\varepsilon(D)$ of [Per26b, Theorem 1 and Proposition 2] (with $M = 2N$ and $W(c) > 0$),*
$$
\tau_{\mathrm{aw}} \ge A(c)I + \frac{1}{W(c)}\,\ell_{\mathrm{aw}}^2
$$
*as an exact operator inequality, and consequently for every normalized state $\psi$,*
$$
\langle\psi \mid \tau_{\mathrm{aw}} \mid \psi\rangle \ge F^{(M)}\!\left(\langle\psi \mid \ell_{\mathrm{aw}}^2 \mid \psi\rangle^{1/2}\right) \ge F_\varepsilon\!\left(\langle\psi \mid \ell_{\mathrm{aw}}^2 \mid \psi\rangle^{1/2}\right) \ge F_\varepsilon(\langle\psi \mid \ell_{\mathrm{aw}} \mid \psi\rangle).
$$

*Proof.* By the variational definition of $F_\varepsilon$ in [Per26a, Section 3] and the discrete $M$-step bound $F^{(M)}(D) \ge F_\varepsilon(D)$ of [Per26b, Theorem 1 and Proposition 2], every point $(q,p) \in \mathbb{R}^{2N}$ defines a piecewise-constant speed $a_k = |\Delta_k|/h \ge 0$ in $L^2[0,\Lambda]$, so $\tau(q,p) \ge F^{(M)}(\ell(q,p)) \ge F_\varepsilon(\ell(q,p))$ and $\tau(q,p) \ge A(c) + \ell(q,p)^2/W(c)$ pointwise on $\mathbb{R}^{2N}$ for every measurable $c : [0,\Lambda] \to \mathbb{R}$. Integrating against $Q_\psi \ge 0$ gives (a) and $\tau_{\mathrm{aw}} \ge A(c)I + \mathrm{Op}_{\mathrm{aw}}(\ell^2)/W(c)$. Let $V : \mathcal{H} \to L^2(\mathbb{R}^{2N})$ be the Bargmann isometry $(V\psi)(z) = (2\pi)^{-N/2}\langle\alpha(z)|\psi\rangle$, so $V^*V = I$, $\mathrm{Op}_{\mathrm{aw}}(\ell) = V^* M_\ell V$, and $\mathrm{Op}_{\mathrm{aw}}(\ell^2) = V^* M_\ell^2 V$. Because $I - VV^* \ge 0$ is an orthogonal projection, $\mathrm{Op}_{\mathrm{aw}}(\ell^2) - \ell_{\mathrm{aw}}^2 = V^* M_\ell (I - VV^*) M_\ell V \ge 0$ (Kadison's Schwarz inequality [Kad52]). Combining with the previous inequality yields the operator bound in (b); taking expectations and the supremum over measurable $c : [0,\Lambda] \to \mathbb{R}$ gives $\langle\psi \mid \tau_{\mathrm{aw}} \mid \psi\rangle \ge F^{(M)}(\langle\psi \mid \ell_{\mathrm{aw}}^2 \mid \psi\rangle^{1/2})$, and $F^{(M)} \ge F_\varepsilon$ together with monotonicity of $F_\varepsilon$ and $\langle\ell_{\mathrm{aw}}^2\rangle^{1/2} \ge \langle\ell_{\mathrm{aw}}\rangle$ yields the stated chain. $\square$

We emphasize that positivity of $\mathrm{Op}_{\mathrm{aw}}$ and Kadison-Schwarz are standard tools [Ber74, Lie73, Kad52]; their contribution here is delineating precisely how far positivity reaches before non-operator-convexity of $F_\varepsilon$ intervenes.

**Theorem 2 (Exact Bargmann-Fock kernel and high-occupation amplification).** *For real $a, b$, the quadratic form $\mathrm{Op}_{\mathrm{aw}}(e^{aq^2+bp^2})$ is finite on all finite-particle Fock states if and only if $2a < 1$ and $2b < 1$. At $N = 1$, $\tau_{\mathrm{aw}}$ is finite on all finite-particle states if and only if $s < \Lambda$ (at $\varepsilon = 0.1$, $\kappa < 9.2902$). Writing $A = 1 - 2a > 0$, $B = 1 - 2b > 0$, $\alpha_1 = (A^{-1}+B^{-1})/2$, and $\alpha_2 = (A^{-1}-B^{-1})/4$, the Fock matrix elements $M_{m,n} = \langle m|\mathrm{Op}_{\mathrm{aw}}(e^{aq^2+bp^2})|n\rangle$ have exact generating function*
$$
\sum_{m,n \ge 0} M_{m,n}\,\frac{u^m v^n}{\sqrt{m! n!}} = \frac{1}{\sqrt{AB}} \exp\!\left(\alpha_1 uv + \alpha_2(u^2+v^2)\right),
$$
*satisfy the exact recurrence $M_{m,n} = (\alpha_1\sqrt{n}\,M_{m-1,n-1} + 2\alpha_2\sqrt{m-1}\,M_{m-2,n})/\sqrt{m}$ with $M_{m,n} = 0$ for odd $m+n$, and satisfy $M_{m,n} \ge 0$ whenever $0 \le b \le a < 1/2$. At the upper endpoint $t = \Lambda$ ($a = b = s/(2\Lambda)$), $M$ is diagonal with $M_{n,n} = (1 - s/\Lambda)^{-(n+1)}$, which strictly dominates $(1 + s/\Lambda)^n$ and Weyl's $e^{ns/\Lambda}$ since $(1-x)^{-1} - (1+x) = x^2/(1-x) > 0$ for all $x \in (0,1)$.*

*Proof.* Substituting $\langle m|\alpha\rangle\langle\alpha|n\rangle = e^{-|\alpha|^2}\alpha^{*m}\alpha^n/\sqrt{m!n!}$ into the Bargmann integral yields a factorized 2D Gaussian integral in $(q, p)$ whose convergence requires $A = 1-2a > 0$ and $B = 1-2b > 0$; completing the squares gives $G(u,v)$. Differentiating $\partial_u G = (\alpha_1 v + 2\alpha_2 u)G$ yields the recurrence. At $t = \Lambda$, $a_{\max} = s/(4h) = s/(2\Lambda)$, so $2a_{\max} < 1 \iff s < \Lambda$, and $A = B = 1 - s/\Lambda$ gives $\alpha_2 = 0$, hence $M_{n,n} = (1 - s/\Lambda)^{-(n+1)}$. $\square$

**Theorem 3 (Operator envelope of $\ell_{\mathrm{aw}}$).** *For every $\delta > 0$, $\ell_{\mathrm{aw}}^2 \le 2s\big((1+\delta)(Q^2+P^2) + \frac{2}{\pi}(1+\delta^{-1})\big)$.*

*Proof.* Since $2(X^2+Y^2) - (X+Y)^2 = (X-Y)^2 \ge 0$ for self-adjoint $X, Y$, we have $(\phi(Q)+\phi(P))^2 \le 2(\phi(Q)^2+\phi(P)^2)$. Pointwise, $\phi(x)^2 \le (|x|+1/\sqrt{\pi})^2 \le (1+\delta)x^2 + (1+\delta^{-1})/\pi$ because $\delta[(1+\delta)x^2+(1+\delta^{-1})c^2-(|x|+c)^2] = (\delta|x|-c)^2 \ge 0$. $\square$

# Why double precision misleads, and 120-digit interval certification of failure {#sec.failure}

Because $F_\varepsilon$ is not operator convex, Hansen-Pedersen's operator Jensen theorem [HP03] does not yield $\mathrm{Op}_{\mathrm{aw}}(F_\varepsilon(\ell)) \ge F_\varepsilon(\ell_{\mathrm{aw}})$, leaving $\tau_{\mathrm{aw}} \ge F_\varepsilon(\ell_{\mathrm{aw}})$ open in [Per26b] and its anti-Wick note.

In double precision at $\varepsilon = 0.1$, $\kappa = 1.0$, naive unscaled diagonalization of $(\tau_{\mathrm{aw}})_K - F_\varepsilon((\ell_{\mathrm{aw}})_K)$ hits machine-epsilon round-off near $K = 310$ where $\|\tau_{\mathrm{aw}}\| \sim 10^{15}$. Applying Sylvester's law of inertia via $S = \mathrm{diag}(\tau_{\mathrm{aw}})^{-1/2}$ reduces $\mathrm{cond}(S\tau_{\mathrm{aw}}S)$ from $10^{25}$ to at most $33.5$, while cleanly catching Weyl ordering's failure in the positive control ($\mu_{\max} = 0.998129$ at $K = 220$ crossing to $1.006249$ at $K = 224$). Under identical Sylvester scaling, anti-Wick ordering appears completely restored across $K \in [40, 600]$ at $\kappa = 1.0$: the maximum generalized eigenvalue $\mu_{\max}(F_s, T_s)$ stays frozen at $0.946714 < 1$ to seven significant digits (and at $\kappa = 2.0, K = 120$, 50-digit arithmetic confirms $\lambda_{\min} = +0.114125 > 0$, well past Weyl's cutoff $K_c = 98$).

Extending to 100-digit and 120-digit arithmetic on $A_{\mathrm{aw}} = \phi(Q)+\phi(P)$ across $K \in \{120, 160, 200\}$ uncovers the true asymptotic regime (Table 1). Even though $\phi$ is entire of order $2$, the vacuum spectral weights $w_j = |\langle 0|u_j\rangle|^2$ converge to an **exponential** tail $w(E) \sim e^{-4.45 E}$, with $-\ln(w)/E^2$ decreasing monotonically rather than stabilizing at a positive Gaussian constant.

| $E$ ($K=200$) | $\ln w_j$ ($K=160$) | $\ln w_j$ ($K=200$) | $-\ln(w_j)/E$ | $-\ln(w_j)/E^2$ |
|---:|---:|---:|---:|---:|
| 15.125 | $-67.403$ | $-67.400$ | 4.456 | 0.2946 |
| 17.440 | $-75.870$ | $-75.901$ | 4.352 | 0.2495 |
| 19.487 | $-84.601$ | $-87.799$ | 4.506 | 0.2312 |
| 21.811 | $-90.793$ | $-100.283$ | 4.598 | 0.2108 |

*Table 1. Converged 100-digit vacuum spectral tail of $A_{\mathrm{aw}} = \phi(Q)+\phi(P)$ on the even Fock sector. The ratio $-\ln(w_j)/E$ stays near $4.45$ while $-\ln(w_j)/E^2$ falls steadily.*

The classical bound $F_\varepsilon(\ell)$ grows like $\exp(\ell^2/(4\Lambda))$, so evaluated at $\ell = \sqrt{s} E$ it overtakes the exponential tail $e^{-4.45 E}$ above the crossover energy $E_* \approx 17.8\Lambda/s$. At $\kappa = 1.0$ ($\Lambda/s = 9.29$), this places the crossover near $E_* \approx 165$ ($K_* \approx 6{,}800$, $w \sim 10^{-320}$), completely invisible in double precision at $K \le 600$. Raising $\kappa$ to $8.0$ ($s/\Lambda = 0.8611 < 1$, strictly inside the finiteness domain) lowers $E_*$ to approximately $20.7$, allowing rigorous certification at truncation cutoff $K = 160$.

**Theorem 4 (Interval-certified truncated vacuum failure at $K = 160$).** *At $\varepsilon = 0.1$, $\kappa = 8.0$ ($s/\Lambda = 0.861121 < 1$), and Fock cutoff $K = 160$, the vacuum expectation satisfies*
$$
\langle 0 \mid \tau_{\mathrm{aw}} \mid 0\rangle \le 3.26899, \qquad \langle 0 \mid F_\varepsilon((\ell_{\mathrm{aw}})_{160}) \mid 0\rangle \ge 2.26686 \times 10^{13},
$$
*so the vacuum slack is rigorously bounded above by $-2.26686 \times 10^{13} < 0$. Consequently, the truncated anti-Wick functional-calculus inequality $(\tau_{\mathrm{aw}})_K \ge F_\varepsilon((\ell_{\mathrm{aw}})_K)$ fails on the vacuum strictly inside the finiteness domain of $\tau_{\mathrm{aw}}$.*

*Certified proof (`certify_h1_interval.py`, 440-bit `python-flint` Arb ball arithmetic, zero trust in floating-point eigensolvers).*
1. *Upper bound on $\langle 0|\tau_{\mathrm{aw}}|0\rangle$:* Both integrands of $\langle 0|\tau_{\mathrm{aw}}|0\rangle$ are increasing in $t \in [0, h]$. A 400-subinterval right-endpoint Riemann sum evaluated in 440-bit Arb balls certifies $\langle 0|\tau_{\mathrm{aw}}|0\rangle \le 3.268989652947678$.
2. *Operator error on $(\ell_{\mathrm{aw}})_{160}$:* For the untrusted 120-digit `mpmath.eigh` eigendecomposition seeds of $Q_{160}^2$ and $P_{160}^2$ on the 81-dimensional even block (converted losslessly to exact dyadic Arb matrices with all eigenvalues verified strictly nonnegative), Arb certifies $\|U^T U - I\|_F \le 2.567 \times 10^{-119}$ and $\|M - U D U^T\|_F \le 4.089 \times 10^{-117}$. We evaluate $\psi(w) = \phi(\sqrt{w}) = \sqrt{w}\,\mathrm{erf}(\sqrt{w}) + e^{-w}/\sqrt{\pi}$ directly in Arb balls (`arb.erf`, `arb.exp`, `arb.sqrt`, `arb.pi`) and assemble $A_{\mathrm{ball}} = \sqrt{s}(U_q \psi(D_q) U_q^T + U_p \psi(D_p) U_p^T)$ in `arb_mat`, enclosing every scalar evaluation and matrix product inside $A_{\mathrm{ball}}$. Since $\psi'(w) = \mathrm{erf}(\sqrt{w})/(2\sqrt{w}) \le 1/\sqrt{\pi}$, the Daleckii-Krein Frobenius Lipschitz bound certifies $\|\phi(Q_{160}) - U_q\psi(D_q)U_q^T\|_2 \le 1.183 \times 10^{-116}$ (and identically for $P$), giving total operator error $\varepsilon_A \le 3.3292 \times 10^{-116}$.
3. *Spectral projection lower bound:* For any unit vector $v$ with Rayleigh quotient $\mu = v^T A_{\mathrm{ball}} v$, total residual $\delta = \|A_{\mathrm{ball}} v - \mu v\|_2 + 2\varepsilon_A$, and spectral projection $P_I$ of $A_{\mathrm{exact}}$ onto $I = [\mu - R, \mu + R]$ ($R = 10^{-3}$), Markov's inequality gives $\|(I-P_I)v\| \le \delta/R$, whence $\langle 0|P_I|0\rangle \ge (|v_0| - \delta/R)^2$ and $\langle 0|F_\varepsilon(A_{\mathrm{exact}})|0\rangle \ge F_\varepsilon(\mu - R)(|v_0| - \delta/R)^2$. To lower-bound $F_\varepsilon(D_{\mathrm{lo}})$ rigorously, we enclose the unique root of the strictly monotone $D_{\max}(\tau, \varepsilon)$ of [Per26a] in Arb balls and verify $D_{\max}(\tau_{\mathrm{cert}}, \varepsilon)_{\mathrm{upper}} < D_{\mathrm{lo}}$.
4. *Certified numbers:* On the interior mode $j = 75$ ($D_{\mathrm{lo}} \ge 32.3256041697426$), $D_{\max}(\tau_{\mathrm{cert}}, 0.1)_{\mathrm{upper}} \le 32.3241596316296 < D_{\mathrm{lo}}$ certifies $\langle 0|F_\varepsilon(A)|0\rangle \ge 2.02982145823 \times 10^6$ (slack $\le -2.02981818924 \times 10^6$). On the top mode $j = 79$ ($D_{\mathrm{lo}} \ge 34.2827002430391$), $D_{\max}(\tau_{\mathrm{cert}}, 0.1)_{\mathrm{upper}} \le 34.2813395112538 < D_{\mathrm{lo}}$ certifies $\langle 0|F_\varepsilon(A)|0\rangle \ge 2.26686682124 \times 10^{13}$ (slack $\le -2.26686682124 \times 10^{13}$). $\square$

# Lean 4 elementary algebraic checks {#sec.lean}

The directory `lean/` contains a self-contained Lean 4 (`v4.36.0`, zero external dependencies) script (`lean/AntiWickClock/Core.lean`) checked by `lake build` and `lean/AxiomCheck.lean`. It verifies 13 elementary finite-sum and scalar rational-arithmetic inequalities with zero `sorry` and standard axioms `[propext, Classical.choice, Quot.sound]` only. The Hilbert-space operator analysis, Bargmann-Fock integral kernel, and 120-digit interval certificate remain outside Lean and are proved in Sections 3 and 4:

- `antiwick_monotone_form`: finite weighted-sum monotonicity over nonnegative rational weights (discrete analogue of Theorem 1a);
- `antiwick_variance_identity` and `antiwick_kadison_schwarz`: finite rational variance identity and discrete Cauchy-Schwarz inequality (scalar analogue of Theorem 1b);
- `antiwick_quadratic_family_bound`: finite weighted-sum quadratic bound (scalar analogue of Theorem 1b);
- `antiwick_high_n_ratio_gap` and `antiwick_high_n_power_dominance`: scalar rational inequalities $(1-x)^{-1} - (1+x) = x^2/(1-x) > 0$ and $(1-x)^{-n} > (1+x)^n$ for $x \in (0,1)$, $n \ge 1$ (used in Theorem 2);
- `bargmann_alpha1_pos`, `bargmann_alpha2_nonneg`, and `bargmann_recurrence_nonneg`: rational sign checks for $\alpha_1 > 0$, $\alpha_2 \ge 0$, and nonnegative recurrence combinations (used in Theorem 2);
- `finiteness_domain_iff`: algebraic equivalence $2(s/(4(\Lambda/2))) < 1 \iff s < \Lambda$ (used in Theorem 2);
- `operator_square_sum_bound` and `smooth_envelope_quadratic_bound`: scalar quadratic identities $(a+b)^2 \le 2(a^2+b^2)$ and $(x+c)^2 \le (1+\delta)x^2 + (1+\delta^{-1})c^2$ (used in Theorem 3);
- `s_ordering_slack_hierarchy`: elementary linear ordering $b < b + Z_0 < b + 2Z_0$ for $Z_0 > 0$.

# Discussion and limitations {#sec.disc}

Our results draw a clear boundary between two formulations of the quantized clock inequality. In anti-Wick ordering, the Berezin-Toeplitz quadratic-form bound $\tau_{\mathrm{aw}} \ge \mathrm{Op}_{\mathrm{aw}}(F_\varepsilon(\ell))$ and the Kadison-Schwarz quadratic operator family $\tau_{\mathrm{aw}} \ge A(c)I + \ell_{\mathrm{aw}}^2/W(c)$ hold unconditionally throughout $s < \Lambda$. By contrast, the truncated functional-calculus operator inequality $(\tau_{\mathrm{aw}})_K \ge F_\varepsilon((\ell_{\mathrm{aw}})_K)$ fails on the vacuum at $\kappa = 8.0, K = 160$, certified rigorously in 120-digit interval arithmetic. For the no-smoothing question of [Per26c], our 100-digit and 120-digit computations indicate that passing from meromorphic $x\tanh(x/\delta)$ to the canonical entire order-2 Gaussian smoothing $\phi(x) = x\mathrm{erf}(x) + e^{-x^2}/\sqrt{\pi}$ eliminates all finite complex-plane poles yet still exhibits an exponential vacuum spectral tail $w(E) \sim e^{-4.45 E}$ across $K \in \{120, 160, 200\}$.

Limitations: the interval certificate refutes only the truncated operator inequality $(\tau_{\mathrm{aw}})_K \ge F_\varepsilon((\ell_{\mathrm{aw}})_K)$ at $K = 160$, $\kappa = 8.0$, $N = 1$, $\varepsilon = 0.1$; passing from the $K = 160$ truncation to an analytic refutation of the untruncated inequality $\tau_{\mathrm{aw}} \ge F_\varepsilon(\ell_{\mathrm{aw}})$ requires proving that the untruncated moment radius $R$ of $\phi(Q)+\phi(P)$ is infinite (or bounding the truncation error directly), which remains open.

# Use of AI {#sec.ai .unnumbered}

Claude (Anthropic) and Gemini (Google) were used in December 2026, under the author's direction, for exploratory computation, derivations, code, checks, literature search, editing, typesetting and drafting.

# References {#sec.refs .unnumbered}

- [Ber74] F. A. Berezin, *Quantization*, Math. USSR Izvestiya 8 (1974), 1109 to 1165.
- [HP03] F. Hansen and G. K. Pedersen, *Jensen's operator inequality*, Bull. London Math. Soc. 35 (2003), 553 to 564.
- [Kad52] R. V. Kadison, *A generalized Schwarz inequality and algebraic invariants for operator algebras*, Ann. of Math. 56 (1952), 494 to 503.
- [Lie73] E. H. Lieb, *The classical limit of quantum spin systems*, Comm. Math. Phys. 31 (1973), 327 to 340.
- [Per26a] M. Perreault, *Affine length bounds the conformal excursion on a null cone: a sharp focusing inequality*, Zenodo, 2026. https://doi.org/10.5281/zenodo.24572220
- [Per26b] M. Perreault, *A one-mode quantization of the clock bound on a null cone, and its sensitivity to operator ordering*, Zenodo, 2026. https://doi.org/10.5281/zenodo.24575468
- [Per26c] M. Perreault, *Analytic vectors and Gaussian growth for $g(Q)+g(P)$*, Zenodo, 2026. https://doi.org/10.5281/zenodo.24699270
- [Sim80] B. Simon, *The classical limit of quantum partition functions*, Comm. Math. Phys. 71 (1980), 247 to 276.

# Version history {#sec.version-history .unnumbered}

**Version 1.1 (19 December 2026).** Corrects three statements of version 1.0.1 without changing any certified numerical bound or the direction of any proved inequality: (1) tightens the abstract, introduction, Theorem 4 heading, and discussion to state that Theorem 4 refutes the truncated functional-calculus inequality $(\tau_{\mathrm{aw}})_K \ge F_\varepsilon((\ell_{\mathrm{aw}})_K)$ on the vacuum at $K = 160, \kappa = 8$, while extending the refutation to the untruncated operator remains open pending the moment-radius statement; (2) corrects Theorem 1(b) so the variational supremum $\sup_c(A(c) + D^2/W(c))$ over measurable $c : [0,\Lambda] \to \mathbb{R}$ is identified with the discrete $M$-step bound $F^{(M)}(D) \ge F_\varepsilon(D)$ of [Per26b] rather than $F_\varepsilon(D)$ itself, preserving the expectation chain $\langle\tau_{\mathrm{aw}}\rangle \ge F^{(M)}(\langle\ell_{\mathrm{aw}}^2\rangle^{1/2}) \ge F_\varepsilon(\langle\ell_{\mathrm{aw}}^2\rangle^{1/2})$; and (3) states the scope of the Lean 4 script plainly as 13 elementary discrete and scalar algebraic checks outside the analytic proofs and interval certificate. Also updates the companion introduction with canonical page-1 front matter and a visual crossover diagram, removes internal paper-number comments from source scripts, and formats reference DOIs as plain URLs.

**Version 1.0.1 (8 December 2026).** Added the Zenodo concept DOI to the manuscript and release metadata.

**Version 1.0 (8 December 2026).** Initial public release.
