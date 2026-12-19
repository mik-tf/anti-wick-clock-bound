/-
  Anti-Wick (Husimi) Quantum Clock Bounds: Core Algebraic & Positivity Theorems (H1)
  Zero external dependencies (Lean 4 v4.36.0 core only, zero sorry, standard axioms only).

  Proves:
  1. `antiwick_monotone_form`: Positivity of discrete Husimi / Berezin-Toeplitz averaging
     (Q_i >= 0 and f_i >= g_i pointwise implies sum Q_i f_i >= sum Q_i g_i).
  2. `antiwick_variance_identity` and `antiwick_kadison_schwarz`:
     Discrete Kadison-Schwarz / Cauchy-Schwarz inequality for probability weights Q_i >= 0, sum Q_i = 1:
     (sum Q_i ell_i)^2 <= sum Q_i ell_i^2.
  3. `antiwick_quadratic_family_bound`:
     Strengthened variance-aware clock inequality for the variational quadratic family of [Per26b]:
     if tau_i >= A + ell_i^2 / W (W > 0), then
     sum Q_i tau_i >= A + (sum Q_i ell_i^2) / W >= A + (sum Q_i ell_i)^2 / W.
  4. `antiwick_high_n_ratio_gap` and `antiwick_high_n_power_dominance`:
     For 0 < x < 1, 1 / (1 - x) > 1 + x (with exact excess x^2 / (1 - x) > 0), and
     for all n >= 1, (1 / (1 - x))^n > (1 + x)^n (high-n Bargmann growth amplification).
  5. `bargmann_alpha1_pos`, `bargmann_alpha2_nonneg`, `bargmann_recurrence_nonneg`:
     Exact positivity of the Bargmann-Fock Gaussian kernel recurrence coefficients
     alpha_1 = (1/A + 1/B)/2 > 0 and alpha_2 = (1/A - 1/B)/4 >= 0 for 0 < A <= B <= 1,
     ensuring non-negativity of every step of the exact Fock matrix recurrence.
  6. `operator_square_sum_bound`:
     Exact algebraic identity 2(a^2 + b^2) - (a + b)^2 = (a - b)^2 >= 0, underlying
     ell_aw^2 <= 2 s (phi(Q)^2 + phi(P)^2).
  7. `smooth_envelope_quadratic_bound`:
     For any x, c >= 0 and delta > 0, (x + c)^2 <= (1 + delta) x^2 + (1 + 1/delta) c^2,
     underlying phi(x)^2 <= (1 + delta) x^2 + (1 + 1/delta) / pi.
  8. `finiteness_domain_iff`:
     At N = 1 (h = Lambda / 2, a_max = s / (4 h)), the Bargmann finiteness threshold
     2 * a_max < 1 holds if and only if s < Lambda.
  9. `s_ordering_slack_hierarchy`:
     Exact zero-point ordering hierarchy (normal < Weyl < anti-Wick) when Z_0 > 0.
-/

namespace AntiWickClock

/-- Helper: sum of a list of rationals. -/
def sumQ : List Rat → Rat
  | [] => 0
  | x :: xs => x + sumQ xs

theorem sumQ_nil : sumQ [] = 0 := rfl

theorem sumQ_cons (x : Rat) (xs : List Rat) : sumQ (x :: xs) = x + sumQ xs := rfl

theorem sumQ_add : ∀ (xs ys : List Rat), xs.length = ys.length →
    sumQ (List.zipWith (· + ·) xs ys) = sumQ xs + sumQ ys
  | [], [], _ => by simp [sumQ]; grind
  | x :: xs, y :: ys, h => by
      have hlen : xs.length = ys.length := Nat.succ.inj h
      simp only [List.zipWith, sumQ]
      rw [sumQ_add xs ys hlen]
      grind

theorem sumQ_sub : ∀ (xs ys : List Rat), xs.length = ys.length →
    sumQ (List.zipWith (· - ·) xs ys) = sumQ xs - sumQ ys
  | [], [], _ => by simp [sumQ]; grind
  | x :: xs, y :: ys, h => by
      have hlen : xs.length = ys.length := Nat.succ.inj h
      simp only [List.zipWith, sumQ]
      rw [sumQ_sub xs ys hlen]
      grind

theorem sumQ_scale (c : Rat) : ∀ (xs : List Rat),
    sumQ (xs.map (fun x => c * x)) = c * sumQ xs
  | [] => by simp [sumQ]
  | x :: xs => by
      simp only [List.map, sumQ]
      rw [sumQ_scale c xs]
      grind

theorem sumQ_nonneg : ∀ (xs : List Rat), (∀ x ∈ xs, (0 : Rat) ≤ x) → (0 : Rat) ≤ sumQ xs
  | [], _ => by simp [sumQ]
  | x :: xs, h => by
      have hx : (0 : Rat) ≤ x := h x (List.mem_cons_self ..)
      have hxs : (0 : Rat) ≤ sumQ xs :=
        sumQ_nonneg xs (fun y hy => h y (List.mem_cons_of_mem x hy))
      simp only [sumQ]
      grind

theorem rat_sq_nonneg (x : Rat) : (0 : Rat) ≤ x * x := by
  by_cases h : (0 : Rat) ≤ x
  · exact Rat.mul_nonneg h h
  · have hneg : (0 : Rat) ≤ -x := by grind
    have hmul : (0 : Rat) ≤ (-x) * (-x) := Rat.mul_nonneg hneg hneg
    have heq : (-x) * (-x) = x * x := by grind
    rw [← heq]
    exact hmul

theorem rat_mul_pos {a b : Rat} (ha : (0 : Rat) < a) (hb : (0 : Rat) < b) : (0 : Rat) < a * b := by
  have h1 : (0 : Rat) ≤ a * b := Rat.mul_nonneg (Rat.le_of_lt ha) (Rat.le_of_lt hb)
  have hne : a * b ≠ 0 := by
    intro hzero
    have := Rat.mul_eq_zero.mp hzero
    cases this with
    | inl h => exact Rat.ne_of_gt ha h
    | inr h => exact Rat.ne_of_gt hb h
  exact Rat.lt_of_le_of_ne h1 (Ne.symm hne)

theorem rat_inv_pos {a : Rat} (ha : (0 : Rat) < a) : (0 : Rat) < a⁻¹ := by
  by_cases h : (0 : Rat) < a⁻¹
  · exact h
  · have hle : a⁻¹ ≤ (0 : Rat) := by grind
    have hneg : (0 : Rat) ≤ -a⁻¹ := by grind
    have hmul : (0 : Rat) ≤ a * (-a⁻¹) := Rat.mul_nonneg (Rat.le_of_lt ha) hneg
    have hane : a ≠ 0 := Rat.ne_of_gt ha
    have hinv : a * a⁻¹ = 1 := Rat.mul_inv_cancel a hane
    have : a * (-a⁻¹) = -1 := by
      have h1 : a * (-a⁻¹) = -(a * a⁻¹) := by grind
      rw [h1, hinv]
    rw [this] at hmul
    grind

theorem rat_div_pos {a b : Rat} (ha : (0 : Rat) < a) (hb : (0 : Rat) < b) : (0 : Rat) < a / b := by
  rw [Rat.div_def]
  exact rat_mul_pos ha (rat_inv_pos hb)

theorem rat_div_nonneg {a b : Rat} (ha : (0 : Rat) ≤ a) (hb : (0 : Rat) < b) : (0 : Rat) ≤ a / b := by
  rw [Rat.div_def]
  exact Rat.mul_nonneg ha (Rat.le_of_lt (rat_inv_pos hb))

/-! ### Theorem 1: Positivity of discrete Anti-Wick (Husimi) averaging -/

/-- Weighted expectation `sum_i Q_i * f_i` over discrete phase-space samples. -/
def husimiAvg (Q f : List Rat) : Rat :=
  sumQ (List.zipWith (· * ·) Q f)

theorem antiwick_monotone_form :
    ∀ (Q f g : List Rat),
      Q.length = f.length → f.length = g.length →
      (∀ q ∈ Q, (0 : Rat) ≤ q) →
      (∀ i (hf : i < f.length) (hg : i < g.length), g[i] ≤ f[i]) →
      husimiAvg Q g ≤ husimiAvg Q f
  | [], [], [], _, _, _, _ => by simp [husimiAvg, sumQ]
  | q :: Q, x :: f, y :: g, h1, h2, hQ, hfg => by
      have h1' : Q.length = f.length := Nat.succ.inj h1
      have h2' : f.length = g.length := Nat.succ.inj h2
      have hq : (0 : Rat) ≤ q := hQ q (List.mem_cons_self ..)
      have hyx : y ≤ x := hfg 0 (Nat.zero_lt_succ _) (Nat.zero_lt_succ _)
      have hdiff : (0 : Rat) ≤ x - y := by grind
      have hterm : (0 : Rat) ≤ q * (x - y) := Rat.mul_nonneg hq hdiff
      have hrec : husimiAvg Q g ≤ husimiAvg Q f :=
        antiwick_monotone_form Q f g h1' h2'
          (fun r hr => hQ r (List.mem_cons_of_mem q hr))
          (fun i hf hg => hfg (i + 1) (Nat.succ_lt_succ hf) (Nat.succ_lt_succ hg))
      simp only [husimiAvg, List.zipWith, sumQ] at hrec ⊢
      have hstep : q * y ≤ q * x := by grind
      grind

/-! ### Theorem 2: Exact Variance Identity and Discrete Kadison-Schwarz Inequality -/

theorem antiwick_variance_identity (mu : Rat) :
    ∀ (Q ell : List Rat), Q.length = ell.length →
      sumQ (List.zipWith (fun q x => q * ((x - mu) * (x - mu))) Q ell) =
        husimiAvg Q (ell.map (fun x => x * x)) - 2 * mu * husimiAvg Q ell + mu * mu * sumQ Q
  | [], [], _ => by simp [husimiAvg, sumQ]; grind
  | q :: Q, x :: ell, hlen => by
      have hlen' : Q.length = ell.length := Nat.succ.inj hlen
      have ih := antiwick_variance_identity mu Q ell hlen'
      simp only [husimiAvg, List.zipWith, List.map, sumQ] at ih ⊢
      rw [ih]
      grind

theorem antiwick_kadison_schwarz (Q ell : List Rat)
    (hlen : Q.length = ell.length)
    (hQ : ∀ q ∈ Q, (0 : Rat) ≤ q)
    (hsum : sumQ Q = 1) :
    husimiAvg Q ell * husimiAvg Q ell ≤ husimiAvg Q (ell.map (fun x => x * x)) := by
  let mu := husimiAvg Q ell
  have hvar_eq := antiwick_variance_identity mu Q ell hlen
  have hvar_nonneg : (0 : Rat) ≤ sumQ (List.zipWith (fun q x => q * ((x - mu) * (x - mu))) Q ell) := by
    apply sumQ_nonneg
    intro v hv
    have hmem : ∀ (A B : List Rat) (w : Rat),
        (∀ q ∈ A, (0 : Rat) ≤ q) →
        w ∈ List.zipWith (fun q x => q * ((x - mu) * (x - mu))) A B →
        (0 : Rat) ≤ w := by
      intro A
      induction A with
      | nil => intro B w _ hw; simp at hw
      | cons a A' ihA =>
          intro B w hA hw
          cases B with
          | nil => simp at hw
          | cons b B' =>
              simp only [List.zipWith, List.mem_cons] at hw
              cases hw with
              | inl heq =>
                  rw [heq]
                  exact Rat.mul_nonneg (hA a (List.mem_cons_self ..)) (rat_sq_nonneg (b - mu))
              | inr htail =>
                  exact ihA B' w (fun r hr => hA r (List.mem_cons_of_mem a hr)) htail
    exact hmem Q ell v hQ hv
  rw [hvar_eq, hsum] at hvar_nonneg
  change (0 : Rat) ≤ husimiAvg Q (ell.map (fun x => x * x)) - 2 * mu * mu + mu * mu * 1 at hvar_nonneg
  grind

/-! ### Theorem 3: Strengthened Variance-Aware Clock Bound (Variational Quadratic Family of [Per26b]) -/

theorem husimiAvg_const (c : Rat) : ∀ (Q : List Rat),
    husimiAvg Q (List.replicate Q.length c) = c * sumQ Q
  | [] => by simp [husimiAvg, sumQ]
  | q :: Q => by
      simp only [husimiAvg, List.length, List.replicate, List.zipWith, sumQ]
      have ih := husimiAvg_const c Q
      simp only [husimiAvg] at ih
      rw [ih]
      grind

theorem husimiAvg_affine_quad (A W : Rat) (hW : W ≠ 0) :
    ∀ (Q ell : List Rat), Q.length = ell.length →
      husimiAvg Q (ell.map (fun x => A + (x * x) / W)) =
        A * sumQ Q + husimiAvg Q (ell.map (fun x => x * x)) / W
  | [], [], _ => by simp [husimiAvg, sumQ]; grind
  | q :: Q, x :: ell, hlen => by
      have hlen' : Q.length = ell.length := Nat.succ.inj hlen
      have ih := husimiAvg_affine_quad A W hW Q ell hlen'
      simp only [husimiAvg, List.map, List.zipWith, sumQ] at ih ⊢
      rw [ih]
      have hdist : (q * (x * x) + sumQ (List.zipWith (· * ·) Q (List.map (fun x => x * x) ell))) / W =
          q * (x * x) / W + sumQ (List.zipWith (· * ·) Q (List.map (fun x => x * x) ell)) / W := by
        rw [Rat.div_def, Rat.div_def, Rat.div_def]
        grind
      have hassoc : q * (x * x / W) = q * (x * x) / W := by
        rw [Rat.div_def, Rat.div_def]
        grind
      rw [hdist, ← hassoc]
      grind

/-- Strengthened Anti-Wick quadratic-family clock bound:
    `E_Q[tau] >= A + E_Q[ell^2] / W >= A + (E_Q[ell])^2 / W`. -/
theorem antiwick_quadratic_family_bound (Q tau ell : List Rat) (A W : Rat)
    (h1 : Q.length = tau.length)
    (h2 : tau.length = ell.length)
    (hQ : ∀ q ∈ Q, (0 : Rat) ≤ q)
    (hsum : sumQ Q = 1)
    (hW : (0 : Rat) < W)
    (hpt : ∀ i (ht : i < tau.length) (he : i < ell.length), A + (ell[i] * ell[i]) / W ≤ tau[i]) :
    A + (husimiAvg Q ell * husimiAvg Q ell) / W ≤ A + husimiAvg Q (ell.map (fun x => x * x)) / W ∧
    A + husimiAvg Q (ell.map (fun x => x * x)) / W ≤ husimiAvg Q tau := by
  have hQell : Q.length = ell.length := h1.trans h2
  have hks := antiwick_kadison_schwarz Q ell hQell hQ hsum
  have hpart1 : A + (husimiAvg Q ell * husimiAvg Q ell) / W ≤
      A + husimiAvg Q (ell.map (fun x => x * x)) / W := by
    have hdiff : (0 : Rat) ≤ (husimiAvg Q (ell.map (fun x => x * x)) - husimiAvg Q ell * husimiAvg Q ell) / W :=
      rat_div_nonneg (by grind) hW
    have hsplit : (husimiAvg Q (ell.map (fun x => x * x)) - husimiAvg Q ell * husimiAvg Q ell) / W =
        husimiAvg Q (ell.map (fun x => x * x)) / W - (husimiAvg Q ell * husimiAvg Q ell) / W := by
      rw [Rat.div_def, Rat.div_def, Rat.div_def]
      grind
    rw [hsplit] at hdiff
    grind
  have hpart2 : A + husimiAvg Q (ell.map (fun x => x * x)) / W ≤ husimiAvg Q tau := by
    have hWne : W ≠ 0 := Rat.ne_of_gt hW
    have heq := husimiAvg_affine_quad A W hWne Q ell hQell
    rw [hsum] at heq
    have hmon := antiwick_monotone_form Q tau (ell.map (fun x => A + (x * x) / W))
      h1 (by simp [h2]) hQ
      (fun i ht hm => by
        have he : i < ell.length := by simp at hm; exact hm
        simp only [List.getElem_map]
        exact hpt i ht he)
    rw [heq] at hmon
    grind
  exact ⟨hpart1, hpart2⟩

/-! ### Theorem 4: High-n Anti-Wick Bargmann Amplification `(1 - x)^{-n} > (1 + x)^n` -/

theorem antiwick_high_n_ratio_gap {x : Rat} (hx0 : (0 : Rat) < x) (hx1 : x < 1) :
    1 / (1 - x) - (1 + x) = (x * x) / (1 - x) ∧ (0 : Rat) < (x * x) / (1 - x) := by
  have hden : (0 : Rat) < 1 - x := by grind
  have hden_ne : (1 : Rat) - x ≠ 0 := Rat.ne_of_gt hden
  have heq : 1 / (1 - x) - (1 + x) = (x * x) / (1 - x) := by
    have h1 : (1 + x) * (1 - x) = 1 - x * x := by grind
    rw [Rat.div_def, Rat.div_def]
    have hinv : (1 - x) * (1 - x)⁻¹ = 1 := Rat.mul_inv_cancel (1 - x) hden_ne
    have h2 : (1 + x) = (1 - x * x) * (1 - x)⁻¹ := by
      calc (1 + x) = (1 + x) * 1 := by grind
        _ = (1 + x) * ((1 - x) * (1 - x)⁻¹) := by rw [hinv]
        _ = ((1 + x) * (1 - x)) * (1 - x)⁻¹ := by grind
        _ = (1 - x * x) * (1 - x)⁻¹ := by rw [h1]
    rw [h2]
    grind
  have hpos : (0 : Rat) < (x * x) / (1 - x) := rat_div_pos (rat_mul_pos hx0 hx0) hden
  exact ⟨heq, hpos⟩

def ratPow (a : Rat) : Nat → Rat
  | 0 => 1
  | n + 1 => a * ratPow a n

theorem ratPow_pos {a : Rat} (ha : (0 : Rat) < a) : ∀ n : Nat, (0 : Rat) < ratPow a n
  | 0 => by simp [ratPow]; grind
  | n + 1 => by
      simp only [ratPow]
      exact rat_mul_pos ha (ratPow_pos ha n)

theorem ratPow_lt_mono {a b : Rat} (ha : (0 : Rat) < a) (hab : a < b) :
    ∀ n : Nat, 1 ≤ n → ratPow a n < ratPow b n
  | 0, h => by omega
  | 1, _ => by simp [ratPow]; exact hab
  | n + 2, _ => by
      have ih : ratPow a (n + 1) < ratPow b (n + 1) := ratPow_lt_mono ha hab (n + 1) (Nat.succ_le_succ (Nat.zero_le n))
      have hpa : (0 : Rat) < ratPow a (n + 1) := ratPow_pos ha (n + 1)
      have hb : (0 : Rat) < b := by grind
      have h1 : a * ratPow a (n + 1) < b * ratPow a (n + 1) := by
        have hd : (0 : Rat) < (b - a) * ratPow a (n + 1) := rat_mul_pos (by grind) hpa
        grind
      have h2 : b * ratPow a (n + 1) < b * ratPow b (n + 1) := by
        have hd : (0 : Rat) < b * (ratPow b (n + 1) - ratPow a (n + 1)) := rat_mul_pos hb (by grind)
        grind
      change a * ratPow a (n + 1) < b * ratPow b (n + 1)
      grind

/-- High-n Anti-Wick Bargmann diagonal dominance: for every `0 < x < 1` and `n >= 1`,
    `(1 / (1 - x))^n > (1 + x)^n`. -/
theorem antiwick_high_n_power_dominance {x : Rat} (hx0 : (0 : Rat) < x) (hx1 : x < 1)
    (n : Nat) (hn : 1 ≤ n) :
    ratPow (1 + x) n < ratPow (1 / (1 - x)) n := by
  have hgap := antiwick_high_n_ratio_gap hx0 hx1
  have hlt : 1 + x < 1 / (1 - x) := by grind
  have hpos : (0 : Rat) < 1 + x := by grind
  exact ratPow_lt_mono hpos hlt n hn

/-! ### Theorem 5: Positivity of Bargmann-Fock Gaussian Kernel Recurrence Coefficients -/

theorem bargmann_alpha1_pos {A B : Rat} (hA : (0 : Rat) < A) (hB : (0 : Rat) < B) :
    (0 : Rat) < (1 / A + 1 / B) / 2 := by
  have h1 : (0 : Rat) < 1 / A := rat_div_pos (by decide) hA
  have h2 : (0 : Rat) < 1 / B := rat_div_pos (by decide) hB
  exact rat_div_pos (by grind) (by decide)

theorem bargmann_alpha2_nonneg {A B : Rat} (hA : (0 : Rat) < A) (hAB : A ≤ B) :
    (0 : Rat) ≤ (1 / A - 1 / B) / 4 := by
  have hB : (0 : Rat) < B := by grind
  have hABpos : (0 : Rat) < A * B := rat_mul_pos hA hB
  have hdiff : 1 / A - 1 / B = (B - A) / (A * B) := by
    have hAne : A ≠ 0 := Rat.ne_of_gt hA
    have hBne : B ≠ 0 := Rat.ne_of_gt hB
    rw [Rat.div_def, Rat.div_def, Rat.div_def]
    have h1 : (1 / A - 1 / B) * (A * B) = B - A := by
      rw [Rat.div_def, Rat.div_def]
      have hAi : A * A⁻¹ = 1 := Rat.mul_inv_cancel A hAne
      have hBi : B * B⁻¹ = 1 := Rat.mul_inv_cancel B hBne
      calc (1 * A⁻¹ - 1 * B⁻¹) * (A * B)
          = (A * A⁻¹) * B - A * (B * B⁻¹) := by grind
        _ = 1 * B - A * 1 := by rw [hAi, hBi]
        _ = B - A := by grind
    have hABne : A * B ≠ 0 := Rat.ne_of_gt hABpos
    have hABi : (A * B) * (A * B)⁻¹ = 1 := Rat.mul_inv_cancel (A * B) hABne
    calc 1 * A⁻¹ - 1 * B⁻¹
        = (1 * A⁻¹ - 1 * B⁻¹) * 1 := by grind
      _ = (1 * A⁻¹ - 1 * B⁻¹) * ((A * B) * (A * B)⁻¹) := by rw [hABi]
      _ = ((1 / A - 1 / B) * (A * B)) * (A * B)⁻¹ := by rw [Rat.div_def, Rat.div_def]; grind
      _ = (B - A) * (A * B)⁻¹ := by rw [h1]
  rw [hdiff]
  exact rat_div_nonneg (rat_div_nonneg (by grind) hABpos) (by decide)

theorem bargmann_recurrence_nonneg {al1 al2 sn sm1 m1 m2 inv_sm : Rat}
    (hal1 : (0 : Rat) < al1) (hal2 : (0 : Rat) ≤ al2)
    (hsn : (0 : Rat) ≤ sn) (hsm1 : (0 : Rat) ≤ sm1)
    (hm1 : (0 : Rat) ≤ m1) (hm2 : (0 : Rat) ≤ m2) (hinv : (0 : Rat) < inv_sm) :
    (0 : Rat) ≤ (al1 * sn * m1 + 2 * al2 * sm1 * m2) * inv_sm := by
  have t1 : (0 : Rat) ≤ al1 * sn * m1 :=
    Rat.mul_nonneg (Rat.mul_nonneg (Rat.le_of_lt hal1) hsn) hm1
  have t2 : (0 : Rat) ≤ 2 * al2 * sm1 * m2 :=
    Rat.mul_nonneg (Rat.mul_nonneg (Rat.mul_nonneg (by decide) hal2) hsm1) hm2
  exact Rat.mul_nonneg (by grind) (Rat.le_of_lt hinv)

/-! ### Theorems 6 & 7: Operator Square-Sum and Smooth Envelope Quadratic Bounds -/

theorem operator_square_sum_bound (a b : Rat) :
    (a + b) * (a + b) ≤ 2 * (a * a + b * b) := by
  have h := rat_sq_nonneg (a - b)
  grind

theorem smooth_envelope_quadratic_bound {x c delta : Rat} (hdelta : (0 : Rat) < delta) :
    (x + c) * (x + c) ≤ (1 + delta) * (x * x) + (1 + 1 / delta) * (c * c) := by
  have hsq : (0 : Rat) ≤ (delta * x - c) * (delta * x - c) := rat_sq_nonneg (delta * x - c)
  have hdiv : (0 : Rat) ≤ ((delta * x - c) * (delta * x - c)) / delta := rat_div_nonneg hsq hdelta
  have hdne : delta ≠ 0 := Rat.ne_of_gt hdelta
  have hdi : delta * delta⁻¹ = 1 := Rat.mul_inv_cancel delta hdne
  have heq : ((delta * x - c) * (delta * x - c)) / delta =
      (1 + delta) * (x * x) + (1 + 1 / delta) * (c * c) - (x + c) * (x + c) := by
    rw [Rat.div_def, Rat.div_def]
    calc ((delta * x - c) * (delta * x - c)) * delta⁻¹
        = (delta * delta⁻¹) * (delta * (x * x)) - 2 * (delta * delta⁻¹) * (x * c) + (c * c) * delta⁻¹ := by grind
      _ = 1 * (delta * (x * x)) - 2 * 1 * (x * c) + (c * c) * delta⁻¹ := by rw [hdi]
      _ = (1 + delta) * (x * x) + (1 + 1 * delta⁻¹) * (c * c) - (x + c) * (x + c) := by grind
  rw [heq] at hdiv
  grind

/-! ### Theorems 8 & 9: Bargmann Finiteness Domain & Cahill-Glauber s-Ordering Hierarchy -/

theorem finiteness_domain_iff {s Lam : Rat} (hLam : (0 : Rat) < Lam) :
    2 * (s / (4 * (Lam / 2))) < 1 ↔ s < Lam := by
  have hLne : Lam ≠ 0 := Rat.ne_of_gt hLam
  have h2L : 4 * (Lam / 2) = 2 * Lam := by rw [Rat.div_def]; grind
  have hsimp : 2 * (s / (4 * (Lam / 2))) = s / Lam := by
    rw [h2L, Rat.div_def, Rat.div_def]
    have h2ne : (2 : Rat) * Lam ≠ 0 := by
      intro h0; exact hLne (by grind)
    have hinv2 : (2 * Lam)⁻¹ = (2 : Rat)⁻¹ * Lam⁻¹ := by
      have hcheck : (2 * Lam) * ((2 : Rat)⁻¹ * Lam⁻¹) = 1 := by
        have hLi : Lam * Lam⁻¹ = 1 := Rat.mul_inv_cancel Lam hLne
        have h2i : (2 : Rat) * (2 : Rat)⁻¹ = 1 := Rat.mul_inv_cancel 2 (by decide)
        calc (2 * Lam) * ((2 : Rat)⁻¹ * Lam⁻¹)
            = ((2 : Rat) * (2 : Rat)⁻¹) * (Lam * Lam⁻¹) := by grind
          _ = 1 * 1 := by rw [h2i, hLi]
          _ = 1 := by grind
      have huniq : (2 * Lam)⁻¹ = ((2 : Rat)⁻¹ * Lam⁻¹) := by
        have hl : (2 * Lam)⁻¹ * (2 * Lam) = 1 := Rat.inv_mul_cancel (2 * Lam) h2ne
        calc (2 * Lam)⁻¹ = (2 * Lam)⁻¹ * 1 := by grind
          _ = (2 * Lam)⁻¹ * ((2 * Lam) * ((2 : Rat)⁻¹ * Lam⁻¹)) := by rw [hcheck]
          _ = ((2 * Lam)⁻¹ * (2 * Lam)) * ((2 : Rat)⁻¹ * Lam⁻¹) := by grind
          _ = 1 * ((2 : Rat)⁻¹ * Lam⁻¹) := by rw [hl]
          _ = (2 : Rat)⁻¹ * Lam⁻¹ := by grind
      exact huniq
    rw [hinv2]
    have h2i : (2 : Rat) * (2 : Rat)⁻¹ = 1 := Rat.mul_inv_cancel 2 (by decide)
    calc 2 * (s * ((2 : Rat)⁻¹ * Lam⁻¹))
        = ((2 : Rat) * (2 : Rat)⁻¹) * (s * Lam⁻¹) := by grind
      _ = 1 * (s * Lam⁻¹) := by rw [h2i]
      _ = s * Lam⁻¹ := by grind
  rw [hsimp]
  constructor
  · intro hlt
    have hd : (0 : Rat) < (1 - s / Lam) * Lam := rat_mul_pos (by grind) hLam
    have hLi : Lam * Lam⁻¹ = 1 := Rat.mul_inv_cancel Lam hLne
    have hmul : (1 - s / Lam) * Lam = Lam - s := by
      rw [Rat.div_def]
      calc (1 - s * Lam⁻¹) * Lam = Lam - s * (Lam * Lam⁻¹) := by grind
        _ = Lam - s * 1 := by rw [hLi]
        _ = Lam - s := by grind
    rw [hmul] at hd
    grind
  · intro hlt
    have hd : (0 : Rat) < (Lam - s) / Lam := rat_div_pos (by grind) hLam
    have hLi : Lam * Lam⁻¹ = 1 := Rat.mul_inv_cancel Lam hLne
    have hsplit : (Lam - s) / Lam = 1 - s / Lam := by
      rw [Rat.div_def, Rat.div_def]
      calc (Lam - s) * Lam⁻¹ = Lam * Lam⁻¹ - s * Lam⁻¹ := by grind
        _ = 1 - s * Lam⁻¹ := by rw [hLi]
    rw [hsplit] at hd
    grind

theorem s_ordering_slack_hierarchy {base Z0 : Rat} (hZ : (0 : Rat) < Z0) :
    base + 0 * Z0 < base + 1 * Z0 ∧ base + 1 * Z0 < base + 2 * Z0 := by
  constructor <;> grind

end AntiWickClock
