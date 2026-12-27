#!/usr/bin/env python3
"""Rigorous outward-rounded interval-arithmetic certificate (python-flint Arb balls, 440-bit precision)
for the vacuum failure of (tau_aw)_K >= F_eps((ell_aw)_K) at eps = 0.1, kappa = 8.0, K = 160.

Zero trust in floating-point eigensolvers:
  1. Upper-bounds <0 | tau_aw | 0> rigorously via monotone right-endpoint Riemann sum in flint.arb.
  2. Uses mpmath.eigh (120 dps) solely as an untrusted seed for eigenvectors and eigenvalues of Q2, P2,
     then converts them losslessly to exact dyadic arb values and certifies ||U^T U - I||_F and
     ||M - U diag(w) U^T||_F in arb_mat.
  3. Evaluates psi(w) = phi(sqrt(w)) = sqrt(w)*erf(sqrt(w)) + exp(-w)/sqrt(pi) directly in rigorous
     Arb balls (arb.erf, arb.exp, arb.sqrt, arb.pi), forms A_ball = sqrt(s)*(Uq psi(Dq) Uq^T +
     Up psi(Dp) Up^T) in arb_mat, and bounds ||A_exact - A_matrix||_2 via the Daleckii-Krein
     Frobenius Lipschitz bound (||psi'||_inf = 1/sqrt(pi)) with zero ad-hoc constants.
  4. Takes an approximate high-energy eigenvector v of A_approx, certifies in flint.arb:
       - Rayleigh quotient mu = vn^T A_ball vn
       - Residual delta_total = ||A_ball vn - mu vn||_2 + 2 * eps_A
       - Overlap c0 = |vn[0]|
       - Spectral-projection lower bound <0 | P_{[mu-R, mu+R]} | 0> >= (c0 - delta_total / R)^2
       - Exact lower bound F_eps(mu - R) >= tau_cert by checking dmax_arb(tau_cert, eps).upper() < mu - R
         using rigorous Arb root enclosure!
  5. Certifies <0 | F_eps(A) | 0> >= tau_cert * (c0 - delta_total / R)^2 >> U_tau >= <0 | tau_aw | 0>,
     and exports strictly outward-rounded decimal bounds verified by exact Fraction comparisons.
"""
import json
import time
from fractions import Fraction
from pathlib import Path

import mpmath as mp
from flint import arb, arb_mat, ctx, fmpq, fmpz

OUT_DIR = Path(__file__).resolve().parent


def mpf_to_exact_arb(x):
    """Losslessly convert a finite mpmath mpf to an exact dyadic arb (rad == 0)."""
    sign, man, exp, _bc = x._mpf_
    if man == 0:
        return arb(0)
    signed_man = -int(man) if sign else int(man)
    if exp >= 0:
        q = fmpq(fmpz(signed_man) * (fmpz(2) ** int(exp)), 1)
    else:
        q = fmpq(fmpz(signed_man), fmpz(2) ** int(-exp))
    out = arb(q)
    assert out.rad() == 0, f"precision too small to convert mpf losslessly: rad={out.rad()}"
    return out


def exact_arb_to_fmpq(a):
    """Losslessly convert an exact (rad == 0) finite arb m * 2^e to fmpq."""
    assert a.rad() == 0, f"expected exact arb (rad == 0), got rad={a.rad()}"
    m, e = a.man_exp()
    if m == 0:
        return fmpq(0)
    if e >= 0:
        return fmpq(m * (fmpz(2) ** int(e)), 1)
    return fmpq(m, fmpz(2) ** int(-e))


def fmpq_to_fraction(q):
    return Fraction(int(q.p), int(q.q))


def _format_scaled_int(n, digits):
    sign = "-" if n < 0 else ""
    n_abs = -int(n) if n < 0 else int(n)
    base = 10 ** digits
    ip, fp = divmod(n_abs, base)
    return f"{sign}{ip}.{fp:0{digits}d}"


def fmpq_to_decimal_lb(q, digits=12):
    scale = fmpz(10) ** digits
    f = (q.p * scale) // q.q
    s = _format_scaled_int(f, digits)
    assert Fraction(s) <= fmpq_to_fraction(q)
    return s


def fmpq_to_decimal_ub(q, digits=12):
    scale = fmpz(10) ** digits
    c = -((-(q.p * scale)) // q.q)
    s = _format_scaled_int(c, digits)
    assert Fraction(s) >= fmpq_to_fraction(q)
    return s


def fmpq_to_sci_lb(q, sig=12):
    if q == 0:
        return "0"
    assert q > 0
    num, den = int(q.p), int(q.q)
    k = 0
    if num >= den:
        while num >= den * (10 ** (k + 1)):
            k += 1
    else:
        while num * (10 ** (-k)) < den:
            k -= 1
    shift = (sig - 1) - k
    if shift >= 0:
        s_num, s_den = num * (10 ** shift), den
    else:
        s_num, s_den = num, den * (10 ** (-shift))
    f = s_num // s_den
    cs = str(f)
    out = f"{cs[0]}.{cs[1:]}e{k}" if sig > 1 else f"{cs}e{k}"
    assert Fraction(out) <= Fraction(num, den)
    return out


def fmpq_to_sci_ub(q, sig=12):
    if q == 0:
        return "0"
    neg = q < 0
    if neg:
        return "-" + fmpq_to_sci_lb(-q, sig=sig)
    num, den = int(q.p), int(q.q)
    k = 0
    if num >= den:
        while num >= den * (10 ** (k + 1)):
            k += 1
    else:
        while num * (10 ** (-k)) < den:
            k -= 1
    shift = (sig - 1) - k
    if shift >= 0:
        s_num, s_den = num * (10 ** shift), den
    else:
        s_num, s_den = num, den * (10 ** (-shift))
    c = -((-s_num) // s_den)
    if c >= 10 ** sig:
        c = -((-c) // 10)
        k += 1
    cs = str(c)
    out = f"{cs[0]}.{cs[1:]}e{k}" if sig > 1 else f"{cs}e{k}"
    assert Fraction(out) >= Fraction(num, den)
    return out


def cert_upper_vac_tau(eps_arb, kap_arb, M_sub: int = 400):
    """Rigorous Arb upper bound on <0 | tau_aw | 0> using monotonicity of integrand in t."""
    Lam = (arb(1) / eps_arb).log()
    h = Lam / 2
    s_scale = kap_arb * (eps_arb.sqrt() - eps_arb + eps_arb * eps_arb.sqrt())
    c_full = s_scale / (4 * h)
    assert (1 - 2 * c_full).lower() > 0

    dt = h / M_sub
    total = arb(0)
    for k in range(1, M_sub + 1):
        # Right endpoint t_hi = k * dt maximizes both e^t and (1 - 2 c_1(t))^{-1/2}.
        t_hi = arb(k) * dt
        c1 = s_scale * t_hi / (4 * h * h)
        f0 = t_hi.exp() / (1 - 2 * c1).sqrt()
        f1 = (h + t_hi).exp() / ((1 - 2 * c_full) * (1 - 2 * c1)).sqrt()
        total += eps_arb * dt * (f0 + f1)
    return total.upper(), s_scale, Lam, h


def dmax_arb(tau_arb, eps_arb):
    """Rigorous Arb enclosure of D_max(tau, eps) from [Per26a, Theorem 1] via ball bisection."""
    Lam = (arb(1) / eps_arb).log()
    lam0 = tau_arb / eps_arb

    def f_arb(al):
        r = lam0 * (1 - al) / al
        b = r / (1 - r)
        return (b * (1 / (1 - al)).log() - al * (1 + b).log()) / (al + b) - Lam

    lo = (lam0 / (1 + lam0) * (1 + arb(10) ** -95)).mid()
    hi = (1 - arb(10) ** -95).mid()
    assert lo > lam0 / (1 + lam0) and hi < 1 and lo < hi
    flo, fhi = f_arb(lo), f_arb(hi)
    assert (flo.upper() < 0 and fhi.lower() > 0) or (flo.lower() > 0 and fhi.upper() < 0), (
        f"Root not strictly bracketed: flo={flo}, fhi={fhi}"
    )
    neg_lo = flo.upper() < 0
    for _ in range(360):
        mid = ((lo + hi) / 2).mid()
        if not (lo < mid < hi):
            break
        fm = f_arb(mid)
        if not (fm.upper() < 0 or fm.lower() > 0):
            break
        if (fm.upper() < 0) == neg_lo:
            lo = mid
        else:
            hi = mid
        if (hi - lo) < arb(10) ** -105 * hi:
            break
    al_box = lo.union(hi)
    r_box = lam0 * (1 - al_box) / al_box
    b_box = r_box / (1 - r_box)
    return (2 * (al_box * b_box).sqrt() / (al_box + b_box)) * ((1 + b_box) / (1 - al_box)).log()


def solve_al_mp(tau_mp, eps_mp):
    Lam = mp.log(1 / eps_mp)
    lam0 = tau_mp / eps_mp

    def f(al):
        r = lam0 * (1 - al) / al
        b = r / (1 - r)
        return (b * mp.log(1 / (1 - al)) - al * mp.log(1 + b)) / (al + b) - Lam

    lo = lam0 / (1 + lam0) * (1 + mp.mpf(10) ** -95)
    hi = 1 - mp.mpf(10) ** -95
    flo = f(lo)
    for _ in range(340):
        al = (lo + hi) / 2
        fa = f(al)
        if fa * flo > 0:
            lo, flo = al, fa
        else:
            hi = al
        if hi - lo < mp.mpf(10) ** -100 * hi:
            break
    return (lo + hi) / 2


def fro_ub(M):
    s = arb(0)
    for z in M.entries():
        s += z.abs_upper() ** 2
    return s.sqrt().upper()


def mp_mat_to_exact_arb_mat(M_mp):
    rows, cols = M_mp.rows, M_mp.cols
    out = arb_mat(rows, cols)
    for i in range(rows):
        for j in range(cols):
            out[i, j] = mpf_to_exact_arb(M_mp[i, j])
    return out


def diag_arb_mat(vals):
    n = len(vals)
    D = arb_mat(n, n)
    for i in range(n):
        D[i, i] = vals[i]
    return D


def eye_arb_mat(n):
    I = arb_mat(n, n)
    for i in range(n):
        I[i, i] = arb(1)
    return I


def main():
    t0 = time.time()
    ctx.prec = 440
    mp.mp.dps = 120

    eps_q = fmpq(1, 10)
    kap_q = fmpq(8, 1)
    eps_arb = arb(eps_q)
    kap_arb = arb(kap_q)
    eps_mp = mp.mpf("0.1")
    kap_mp = mp.mpf("8.0")
    K = 160
    dim = K // 2 + 1

    # 1. Rigorous upper bound on <0 | tau_aw | 0>
    U_tau_ub, s_arb, _Lam_arb, _h_arb = cert_upper_vac_tau(eps_arb, kap_arb, M_sub=400)
    U_tau_q = exact_arb_to_fmpq(U_tau_ub)
    U_tau_dec15 = fmpq_to_decimal_ub(U_tau_q, 15)
    U_tau_dec5 = fmpq_to_decimal_ub(U_tau_q, 5)
    print(f"[1] Rigorous upper bound <0|tau_aw|0> <= {U_tau_dec15} (<= {U_tau_dec5})", flush=True)

    # 2. Construct exact Q2 and P2 in Arb (440-bit) and untrusted seed in mpmath (120 dps)
    s_mp = kap_mp * (mp.sqrt(eps_mp) - eps_mp + eps_mp * mp.sqrt(eps_mp))
    Q2_mp = mp.zeros(dim, dim)
    P2_mp = mp.zeros(dim, dim)
    Q2_arb = arb_mat(dim, dim)
    P2_arb = arb_mat(dim, dim)
    for idx in range(dim):
        n = 2 * idx
        dv_mp = mp.mpf(K) / 2 if n == K else mp.mpf(n) + mp.mpf("0.5")
        dv_arb = arb(fmpq(K, 2)) if n == K else arb(fmpq(2 * n + 1, 2))
        Q2_mp[idx, idx] = dv_mp
        P2_mp[idx, idx] = dv_mp
        Q2_arb[idx, idx] = dv_arb
        P2_arb[idx, idx] = dv_arb
        if idx + 1 < dim:
            ov_mp = mp.sqrt(mp.mpf((n + 1) * (n + 2))) / 2
            ov_arb = arb((n + 1) * (n + 2)).sqrt() / 2
            Q2_mp[idx, idx + 1] = ov_mp; Q2_mp[idx + 1, idx] = ov_mp
            P2_mp[idx, idx + 1] = -ov_mp; P2_mp[idx + 1, idx] = -ov_mp
            Q2_arb[idx, idx + 1] = ov_arb; Q2_arb[idx + 1, idx] = ov_arb
            P2_arb[idx, idx + 1] = -ov_arb; P2_arb[idx + 1, idx] = -ov_arb

    def phi_mp(x):
        return x * mp.erf(x) + mp.exp(-x * x) / mp.sqrt(mp.pi)

    def psi_arb_eval(w_exact):
        """Rigorous Arb ball enclosure of psi(w) = phi(sqrt(w)) = sqrt(w)*erf(sqrt(w)) + exp(-w)/sqrt(pi)
        for exact w >= 0."""
        assert w_exact.rad() == 0 and w_exact >= 0, f"expected exact w >= 0, got {w_exact}"
        x = w_exact.sqrt()
        return x * x.erf() + (-w_exact).exp() / arb.pi().sqrt()

    wq_mp, Uq_mp = mp.eigh(Q2_mp)
    wp_mp, Up_mp = mp.eigh(P2_mp)

    # Convert untrusted seed eigenvectors/eigenvalues losslessly to exact dyadic arb
    Uq_arb = mp_mat_to_exact_arb_mat(Uq_mp)
    Up_arb = mp_mat_to_exact_arb_mat(Up_mp)
    wq_arb = [mpf_to_exact_arb(v) for v in wq_mp]
    wp_arb = [mpf_to_exact_arb(v) for v in wp_mp]
    assert all(w >= 0 for w in wq_arb), f"negative Q2 seed eigenvalue: {min(wq_arb)}"
    assert all(w >= 0 for w in wp_arb), f"negative P2 seed eigenvalue: {min(wp_arb)}"

    # Evaluate psi(D) rigorously in Arb balls (using arb.erf, arb.exp, arb.sqrt, arb.pi)
    psi_q_balls = [psi_arb_eval(w) for w in wq_arb]
    psi_p_balls = [psi_arb_eval(w) for w in wp_arb]

    I_dim = eye_arb_mat(dim)
    lip_psi = (1 / arb.pi().sqrt()).upper()  # ||psi'||_inf = 1/sqrt(pi) on [0, inf)

    def cert_func_err(M_arb, U_arb, w_arb, psi_balls, label):
        eps_U = fro_ub(U_arb.transpose() * U_arb - I_dim)
        assert eps_U < arb(1) / 2, f"orthogonality defect too large: {eps_U}"
        eps_M = fro_ub(M_arb - U_arb * diag_arb_mat(w_arb) * U_arb.transpose())
        u_norm2_ub = (1 + eps_U).sqrt().upper()
        w_max_ub = max(w.abs_upper() for w in w_arb)
        psi_max_ub = max(p.abs_upper() for p in psi_balls)
        # ||M - U_orth D U_orth^T||_F <= eps_M + (1 + ||U||_2) * w_max * eps_U
        eta_F = (eps_M + (1 + u_norm2_ub) * w_max_ub * eps_U).upper()
        # Daleckii-Krein Frobenius Lipschitz bound + unitary polar replacement on psi(D)
        err_phi = (lip_psi * eta_F + (1 + u_norm2_ub) * psi_max_ub * eps_U).upper()
        print(
            f"  [{label}] eps_U={fmpq_to_sci_ub(exact_arb_to_fmpq(eps_U), 4)}, "
            f"eps_M={fmpq_to_sci_ub(exact_arb_to_fmpq(eps_M), 4)}, "
            f"certified ||psi(M)-U psi(D) U^T||_2 <= {fmpq_to_sci_ub(exact_arb_to_fmpq(err_phi), 4)}",
            flush=True,
        )
        return err_phi, eps_U, eps_M

    print("[2] Certifying Daleckii-Krein operator error of (ell_aw)_160 in 440-bit Arb balls...", flush=True)
    err_phiQ, eps_Uq, eps_Mq = cert_func_err(Q2_arb, Uq_arb, wq_arb, psi_q_balls, "phi(Q)")
    err_phiP, eps_Up, eps_Mp = cert_func_err(P2_arb, Up_arb, wp_arb, psi_p_balls, "phi(P)")

    # Assemble A_ball = sqrt(s) * (Uq diag(psi_q_balls) Uq^T + Up diag(psi_p_balls) Up^T) in arb_mat
    # All Arb erf/exp/sqrt/pi and matrix assembly rounding errors are strictly enclosed inside A_ball!
    phiQ_ball = Uq_arb * diag_arb_mat(psi_q_balls) * Uq_arb.transpose()
    phiP_ball = Up_arb * diag_arb_mat(psi_p_balls) * Up_arb.transpose()
    A_ball = (phiQ_ball + phiP_ball) * s_arb.sqrt()
    eps_A = (s_arb.sqrt() * (err_phiQ + err_phiP)).upper()
    print(f"  Total certified operator error <= {fmpq_to_sci_ub(exact_arb_to_fmpq(eps_A), 5)}", flush=True)

    # Untrusted approximate eigendecomposition of A solely to pick seed vector v for j=75, 79
    phiQ_mp = Uq_mp * mp.diag([phi_mp(mp.sqrt(max(v, mp.mpf(0)))) for v in wq_mp]) * Uq_mp.T
    phiP_mp = Up_mp * mp.diag([phi_mp(mp.sqrt(max(v, mp.mpf(0)))) for v in wp_mp]) * Up_mp.T
    A_mp = mp.sqrt(s_mp) * (phiQ_mp + phiP_mp)
    _we, Ue = mp.eigh(A_mp)

    # 3. Certify mode j = 75 (interior) AND j = 79 (top) rigorously in Arb balls!
    certs = {}
    R_rad = arb(fmpq(1, 1000))
    for j in (75, 79):
        v_raw = arb_mat(dim, 1)
        for i in range(dim):
            v_raw[i, 0] = mpf_to_exact_arb(Ue[i, j])
        vnorm_sq = sum((v_raw[i, 0] ** 2 for i in range(dim)), arb(0))
        vnorm = vnorm_sq.sqrt()
        vn = arb_mat(dim, 1)
        for i in range(dim):
            vn[i, 0] = v_raw[i, 0] / vnorm

        Av = A_ball * vn
        mu_ball = sum((vn[i, 0] * Av[i, 0] for i in range(dim)), arb(0))
        res_sq_v = sum(((Av[i, 0] - mu_ball * vn[i, 0]) ** 2 for i in range(dim)), arb(0))
        res_ub = res_sq_v.abs_upper().sqrt().upper()
        delta_tot = (res_ub + 2 * eps_A).upper()
        c0_lo = abs(vn[0, 0]).lower()
        assert c0_lo > (delta_tot / R_rad).upper(), f"Overlap {c0_lo} too small vs delta/R"
        proj_weight_lo = ((c0_lo - delta_tot / R_rad) ** 2).lower()
        D_lo = (mu_ball.lower() - R_rad).lower()

        # Find tau_cert slightly below exact F_eps(D_lo) using mpmath guess, then certify in Arb!
        lo_t, hi_t = mp.mpf(10), mp.mpf(str(D_lo.str(30, radius=False))) ** 2 / (3.5 * mp.log(1 / eps_mp)) + 10

        def dmax_mp_quick(t):
            al = solve_al_mp(t, eps_mp)
            r = (t / eps_mp) * (1 - al) / al
            b = r / (1 - r)
            return 2 * mp.sqrt(al * b) / (al + b) * mp.log((1 + b) / (1 - al))

        D_lo_mp = mp.mpf(str(D_lo.str(30, radius=False)))
        while dmax_mp_quick(1 - eps_mp + mp.exp(hi_t)) < D_lo_mp:
            hi_t += 10
        for _ in range(100):
            mid = (lo_t + hi_t) / 2
            if dmax_mp_quick(1 - eps_mp + mp.exp(mid)) < D_lo_mp:
                lo_t = mid
            else:
                hi_t = mid
        tau_cert_mp = (1 - eps_mp + mp.exp(lo_t)) * mp.mpf("0.99")
        tau_cert_arb = mpf_to_exact_arb(tau_cert_mp)

        D_cert_box = dmax_arb(tau_cert_arb, eps_arb)
        D_cert_upper = D_cert_box.upper()
        assert D_cert_upper < D_lo, f"Interval monotonicity check failed: {D_cert_upper} >= {D_lo}"

        F_vac_lower = (tau_cert_arb * proj_weight_lo).lower()
        slack_upper = (U_tau_ub - F_vac_lower).upper()
        assert slack_upper < 0, f"Did not certify negative slack: {slack_upper}"

        mu_lo_q = exact_arb_to_fmpq(mu_ball.lower())
        mu_hi_q = exact_arb_to_fmpq(mu_ball.upper())
        D_lo_q = exact_arb_to_fmpq(D_lo)
        delta_q = exact_arb_to_fmpq(delta_tot)
        c0_q = exact_arb_to_fmpq(c0_lo)
        pw_q = exact_arb_to_fmpq(proj_weight_lo)
        tc_q = exact_arb_to_fmpq(tau_cert_arb)
        dcert_q = exact_arb_to_fmpq(D_cert_upper)
        F_vac_q = exact_arb_to_fmpq(F_vac_lower)
        slack_q = exact_arb_to_fmpq(slack_upper)

        certs[f"mode_j{j}"] = {
            "j": j,
            "mu_interval": [fmpq_to_decimal_lb(mu_lo_q, 13), fmpq_to_decimal_ub(mu_hi_q, 13)],
            "D_lower": fmpq_to_decimal_lb(D_lo_q, 13),
            "residual_total_upper": fmpq_to_sci_ub(delta_q, 6),
            "overlap_c0_lower": fmpq_to_sci_lb(c0_q, 12),
            "proj_weight_lower": fmpq_to_sci_lb(pw_q, 12),
            "tau_cert_F_lower": fmpq_to_sci_lb(tc_q, 12),
            "dmax_iv_upper": fmpq_to_decimal_ub(dcert_q, 13),
            "dmax_strictly_below_D_lower": bool(D_cert_upper < D_lo),
            "vac_F_lower_bound": fmpq_to_sci_lb(F_vac_q, 12),
            "vac_tau_upper_bound": U_tau_dec15,
            "vac_slack_upper_bound": fmpq_to_sci_ub(slack_q, 12),
            "CERTIFIED_NEGATIVE": bool(slack_upper < 0),
        }
        print(
            f"[3] MODE j={j} CERTIFIED: D_lo={certs[f'mode_j{j}']['D_lower']}, "
            f"dmax_arb.upper={certs[f'mode_j{j}']['dmax_iv_upper']} < D_lo | "
            f"E_0[F] >= {certs[f'mode_j{j}']['vac_F_lower_bound']} >> E_0[tau_aw] <= {U_tau_dec15} | "
            f"SLACK <= {certs[f'mode_j{j}']['vac_slack_upper_bound']} (CERTIFIED_NEGATIVE={slack_upper < 0})",
            flush=True,
        )

    out = {
        "certificate": "H1 Anti-Wick vacuum failure of (tau_aw)_K >= F_eps((ell_aw)_K)",
        "method": "python-flint Arb 440-bit ball arithmetic (arb.erf/arb.exp/arb_mat) + Daleckii-Krein Frobenius Lipschitz bound + spectral projection",
        "eps": 0.1,
        "kappa": 8.0,
        "K": K,
        "prec_bits": ctx.prec,
        "s_over_Lambda": float((s_arb / (arb(1) / eps_arb).log()).mid()),
        "vac_tau_upper_bound": U_tau_dec15,
        "eps_U_Q_upper": fmpq_to_sci_ub(exact_arb_to_fmpq(eps_Uq), 4),
        "eps_M_Q_upper": fmpq_to_sci_ub(exact_arb_to_fmpq(eps_Mq), 4),
        "err_phiQ_upper": fmpq_to_sci_ub(exact_arb_to_fmpq(err_phiQ), 4),
        "eps_U_P_upper": fmpq_to_sci_ub(exact_arb_to_fmpq(eps_Up), 4),
        "eps_M_P_upper": fmpq_to_sci_ub(exact_arb_to_fmpq(eps_Mp), 4),
        "err_phiP_upper": fmpq_to_sci_ub(exact_arb_to_fmpq(err_phiP), 4),
        "operator_error_upper_bound": fmpq_to_sci_ub(exact_arb_to_fmpq(eps_A), 8),
        "mode_certificates": certs,
        "wall_sec": round(time.time() - t0, 3),
    }
    out_path = OUT_DIR / "h1_interval_certificate.json"
    out_path.write_text(json.dumps(out, indent=2) + "\n", encoding="utf-8")
    print(f"\nDONE rigorous Arb ball certificate in {out['wall_sec']}s! Saved {out_path}", flush=True)


if __name__ == "__main__":
    main()
