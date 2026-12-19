#!/usr/bin/env python3
"""Generate Figure 1 for the companion introduction to anti-wick-clock-bound."""
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch

OUT_DIR = Path(__file__).resolve().parent

plt.rcParams.update({
    "font.family": "serif",
    "font.size": 9.0,
    "axes.titlesize": 10.0,
    "axes.labelsize": 9.0,
    "xtick.labelsize": 8.5,
    "ytick.labelsize": 8.5,
    "legend.fontsize": 8.0,
    "pdf.fonttype": 42,
    "axes.spines.top": False,
    "axes.spines.right": False,
})


def make_fig1():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(8.6, 3.6), dpi=300,
                                   gridspec_kw={"width_ratios": [1.22, 1.0]})

    # Panel (a): Exponential vacuum tail decay vs Gaussian clock growth at eps=0.1, kappa=8.0
    eps = 0.1
    lam = np.log(1.0 / eps)
    s_kap8 = 8.0 * (np.sqrt(eps) - eps + eps ** 1.5)  # s / lam ~ 0.861121

    # Table 1 converged K=200 points: (E, -ln w_j)
    E_pts = np.array([15.125, 17.440, 19.487, 21.811])
    neg_ln_w = np.array([67.400, 75.901, 87.799, 100.283])

    E_grid = np.linspace(0.0, 25.0, 300)
    tail_line = 4.45 * E_grid
    clock_curve = (s_kap8 / (4.0 * lam)) * (E_grid ** 2)
    E_cross = 4.45 * (4.0 * lam / s_kap8)  # ~ 20.67
    y_cross = 4.45 * E_cross

    ax1.plot(E_grid, tail_line, color="#1f5a8a", lw=2.0,
             label=r"Vacuum tail $-\ln w(E) \approx 4.45 E$")
    ax1.plot(E_grid, clock_curve, color="#b2182b", lw=2.0, ls="--",
             label=r"Clock growth $\frac{s}{4\Lambda}E^2$ ($\kappa=8$)")
    ax1.scatter(E_pts, neg_ln_w, color="#1f5a8a", s=34, zorder=5,
                edgecolor="white", linewidth=0.7, label=r"100-digit data ($K=200$)")

    # Shade overtaking region E > E_cross
    mask = E_grid >= E_cross
    ax1.fill_between(E_grid[mask], tail_line[mask], clock_curve[mask],
                     color="#f4a582", alpha=0.30)
    ax1.axvline(E_cross, color="#666666", lw=1.0, ls=":")
    ax1.scatter([E_cross], [y_cross], color="#b2182b", s=40, zorder=6)
    ax1.annotate(
        r"Crossover $E_* \approx 20.7$" "\n" r"(certified at $K=160$)",
        xy=(E_cross, y_cross), xytext=(14.4, 15.0),
        fontsize=8.0, color="#7f121f",
        arrowprops=dict(arrowstyle="->", color="#7f121f", lw=1.0, connectionstyle="arc3,rad=0.14"),
        bbox=dict(boxstyle="round,pad=0.28", fc="#fff7f5", ec="#d6604d", lw=0.8),
    )

    ax1.set_xlim(0, 25.0)
    ax1.set_ylim(0, 140.0)
    ax1.set_xlabel(r"Spectral energy $E$ of $\phi(Q) + \phi(P)$")
    ax1.set_ylabel(r"Log-magnitude ($\ln F_\varepsilon$ vs $-\ln w$)")
    ax1.set_title(r"(a) Exponential tail vs Gaussian growth ($\kappa=8$)")
    ax1.legend(loc="upper left", frameon=True, facecolor="white", framealpha=0.9, edgecolor="#cccccc")
    ax1.grid(alpha=0.22, lw=0.6)

    # Panel (b): Split result summary diagram
    ax2.set_xlim(0, 10)
    ax2.set_ylim(0, 10)
    ax2.axis("off")
    ax2.set_title(r"(b) Split outcome in anti-Wick ordering ($s < \Lambda$)")

    boxes = [
        (0.4, 6.75, 9.2, 2.55, "#eaf4ee", "#2b7a4b", "#1c5232",
         "1. Berezin-Toeplitz form bound",
         r"$\tau_{\mathrm{aw}} \geq \mathrm{Op}_{\mathrm{aw}}(F_\varepsilon(\ell))$",
         "UNCONDITIONALLY RESTORED"),
        (0.4, 3.60, 9.2, 2.55, "#eaf4ee", "#2b7a4b", "#1c5232",
         "2. Kadison-Schwarz quadratic family",
         r"$\tau_{\mathrm{aw}} \geq A(c)I + \ell_{\mathrm{aw}}^2 / W(c)$",
         "UNCONDITIONALLY RESTORED"),
        (0.4, 0.45, 9.2, 2.55, "#fdeeee", "#b2182b", "#7f121f",
         "3. Functional-calculus bound (truncated)",
         r"$(\tau_{\mathrm{aw}})_K \geq F_\varepsilon((\ell_{\mathrm{aw}})_K)$",
         r"FAILS ON VACUUM ($K=160, \kappa=8$)"),
    ]

    for x, y, w, h, fc, ec, tc, hdr, eq, status in boxes:
        patch = FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.18,rounding_size=0.25",
                               facecolor=fc, edgecolor=ec, linewidth=1.2)
        ax2.add_patch(patch)
        ax2.text(x + w / 2, y + h - 0.52, hdr, ha="center", va="center",
                 fontsize=8.5, fontweight="bold", color="#1a1a1a")
        ax2.text(x + w / 2, y + h / 2 - 0.05, eq, ha="center", va="center",
                 fontsize=9.2, color="#111111")
        ax2.text(x + w / 2, y + 0.45, status, ha="center", va="center",
                 fontsize=7.6, fontweight="bold", color=tc)

    fig.tight_layout(w_pad=1.8)
    pdf_path = OUT_DIR / "fig1_antiwick_crossover.pdf"
    fig.savefig(pdf_path, bbox_inches="tight")
    plt.close(fig)
    print(f"Wrote {pdf_path}")


if __name__ == "__main__":
    make_fig1()
