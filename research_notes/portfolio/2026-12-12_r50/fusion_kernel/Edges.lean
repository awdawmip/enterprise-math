import EnterpriseMath.PrimeFusion

namespace EnterpriseMath.PrimeFusion.Boundary

theorem field_iff_prime (n : ℕ) : IsField (ZMod n) ↔ n.Prime := by
  refine ⟨fun h => ?_, zmod_isField_of_prime⟩
  by_cases hn : 1 < n
  · exact zmod_prime_of_isField hn h
  rcases (show n = 0 ∨ n = 1 by omega) with hz | ho
  · subst n
    change IsField ℤ at h
    obtain ⟨b, hb⟩ := h.mul_inv_cancel (show (2 : ℤ) ≠ 0 by decide)
    omega
  · subst n
    obtain ⟨x, y, hxy⟩ := h.exists_pair_ne
    exact (hxy (Subsingleton.elim x y)).elim

private theorem not_prime_abs_square (z : ℤ) : ¬(z ^ 2).natAbs.Prime := by
  rw [Int.natAbs_pow, sq, Nat.prime_mul_iff]
  rintro (⟨hp, he⟩ | ⟨hp, he⟩) <;> exact hp.ne_one he

theorem distinct_of_N_prime {a b : ℤ} (hn : (Nmodulus a b).Prime) :
    Nmodulus a b ≠ Cmodulus a b := by
  intro he
  have h : N a b = C a b := by
    rw [← coe_Nmodulus, ← coe_Cmodulus, he]
  unfold N C at h
  have hz : a * b = 0 := by linarith
  rcases mul_eq_zero.mp hz with ha | hb
  · exact not_prime_abs_square b (by simpa [Nmodulus, N, ha] using hn)
  · exact not_prime_abs_square a (by simpa [Nmodulus, N, hb] using hn)

theorem bounded_channels (a b : ℤ) :
    Nmodulus a b ≤ 2 * Cmodulus a b ∧ Cmodulus a b ≤ 2 * Nmodulus a b := by
  have h₁ : N a b ≤ 2 * C a b := by
    unfold N C
    nlinarith [sq_nonneg (a - b)]
  have h₂ : C a b ≤ 2 * N a b := by
    unfold N C
    nlinarith [sq_nonneg (a + b), sq_nonneg a, sq_nonneg b]
  rw [← coe_Nmodulus, ← coe_Cmodulus] at h₁ h₂
  exact ⟨by exact_mod_cast h₁, by exact_mod_cast h₂⟩

private theorem nontrivial_channels {n c : ℕ} (hn : n ≤ 2 * c) (hc : c ≤ 2 * n)
    (h : SquarefreeSemiprime (n * c)) : 1 < n ∧ 1 < c := by
  obtain ⟨p, q, hp, hq, _, he⟩ := h
  have h₄ : 4 ≤ n * c := by rw [he]; exact Nat.mul_le_mul hp.two_le hq.two_le
  constructor
  · by_contra ht
    have := Nat.mul_le_mul (show n ≤ 1 by omega) (show c ≤ 2 by omega)
    omega
  · by_contra ht
    have := Nat.mul_le_mul (show n ≤ 2 by omega) (show c ≤ 1 by omega)
    omega

private theorem nonsquare {n : ℕ} (hn : 1 < n) (h : SquarefreeSemiprime (n * n)) :
    False := by
  obtain ⟨p, q, hp, hq, hne, he⟩ := h
  have hd : p ∣ n := or_self_iff.mp (hp.dvd_mul.mp (show p ∣ n * n from ⟨q, he⟩))
  obtain ⟨k, hk⟩ := hd
  have hx : p * (k * n) = p * q := by rw [← Nat.mul_assoc, ← hk, he]
  have hkn : k * n = q := Nat.mul_left_cancel hp.pos hx
  have hq' : n ∣ q := hkn ▸ Nat.dvd_mul_left n k
  have heq := (hq.eq_one_or_self_of_dvd n hq').resolve_left (Nat.ne_of_gt hn)
  have hnp : p ∣ q := ⟨k, heq.symm.trans hk⟩
  exact hne ((hq.eq_one_or_self_of_dvd p hnp).resolve_left hp.ne_one)

theorem dual_iff_semiprime (a b : ℤ) :
    ((Nmodulus a b).Prime ∧ (Cmodulus a b).Prime) ↔ SquarefreeSemiprime (Hmodulus a b) := by
  constructor
  · rintro ⟨hn, hc⟩
    exact ⟨_, _, hn, hc, distinct_of_N_prime hn, Hmodulus_eq_mul a b⟩
  · intro h
    rw [Hmodulus_eq_mul] at h
    obtain ⟨hn, hc⟩ := bounded_channels a b
    obtain ⟨hn', hc'⟩ := nontrivial_channels hn hc h
    have hne : Nmodulus a b ≠ Cmodulus a b := by
      intro he
      rw [← he] at h
      exact nonsquare hn' h
    exact (dualPrime_iff_squarefreeSemiprime_mul hn' hc' hne).mpr h

theorem fields_iff_dual (a b : ℤ) :
    FixedChannelPrimeFieldPair a b ↔ ((Nmodulus a b).Prime ∧ (Cmodulus a b).Prime) := by
  unfold FixedChannelPrimeFieldPair
  rw [field_iff_prime, field_iff_prime]
  exact ⟨fun h => ⟨h.1, h.2.1⟩, fun h => ⟨h.1, h.2, distinct_of_N_prime h.1⟩⟩

theorem fields_iff_semiprime (a b : ℤ) :
    FixedChannelPrimeFieldPair a b ↔ SquarefreeSemiprime (Hmodulus a b) :=
  (fields_iff_dual a b).trans (dual_iff_semiprime a b)

theorem primitive_of_semiprime {a b : ℤ} (h : SquarefreeSemiprime (Hmodulus a b)) :
    IsCoprime a b := by
  obtain ⟨hn, hc⟩ := (dual_iff_semiprime a b).mpr h
  have hcp := (Nat.coprime_primes hn hc).mpr (distinct_of_N_prime hn)
  have hg : Int.gcd (N a b) (C a b) = 1 := hcp.gcd_eq_one
  rw [channel_gcd_exact, Nat.pow_eq_one] at hg
  exact Int.isCoprime_iff_gcd_eq_one.mpr (hg.resolve_right (by decide))

theorem product_of_semiprime {a b : ℤ} (h : SquarefreeSemiprime (Hmodulus a b)) :
    Nonempty (Field (ZMod (Nmodulus a b))) ∧ Nonempty (Field (ZMod (Cmodulus a b))) ∧
      Nonempty (ZMod (Hmodulus a b) ≃+* ZMod (Nmodulus a b) × ZMod (Cmodulus a b)) :=
  fixed_channel_prime_field_product (primitive_of_semiprime h) ((fields_iff_semiprime a b).mpr h)

#print axioms field_iff_prime
#print axioms dual_iff_semiprime
#print axioms fields_iff_semiprime
#print axioms primitive_of_semiprime
#print axioms product_of_semiprime


/-- The two unordered factors are already ordered by positivity. -/
private theorem sorted_primes {p q r s : ℕ}
    (hp : p.Prime) (hr : r.Prime) (hs : s.Prime) (hq : q < p)
    (ht : s < r) (he : p * q = r * s) : p = r ∧ q = s := by
  have hd : p ∣ r * s := ⟨q, he.symm⟩
  rcases hp.dvd_mul.mp hd with hd | hd
  · have hx := (hr.eq_one_or_self_of_dvd p hd).resolve_left hp.ne_one
    subst r
    exact ⟨rfl, Nat.mul_left_cancel hp.pos he⟩
  · have hx := (hs.eq_one_or_self_of_dvd p hd).resolve_left hp.ne_one
    subst s
    rw [Nat.mul_comm r p] at he
    have := Nat.mul_left_cancel hp.pos he
    omega

def Strict (h : ℕ) (z : ℤ × ℤ) : Prop :=
  0 < z.2 ∧ z.2 < z.1 ∧ Hmodulus z.1 z.2 = h

def Gate (h : ℕ) : Prop :=
  ∃ n c : ℕ, n.Prime ∧ c.Prime ∧ c < n ∧ h = n * c ∧
    (∃ U : ℤ, U ^ 2 = 3 * (n : ℤ) - 2 * c) ∧ (∃ V : ℤ, V ^ 2 = 2 * (c : ℤ) - n)

private theorem orientation {a b : ℤ} (ha : 0 < a) (hb : 0 < b) :
    Cmodulus a b < Nmodulus a b := by
  have h := positive_cell_channel_orientation ha hb
  rw [← coe_Nmodulus, ← coe_Cmodulus] at h
  exact_mod_cast h

theorem unique_strict {h : ℕ} (hh : SquarefreeSemiprime h) {x y : ℤ × ℤ}
    (hx : Strict h x) (hy : Strict h y) : x = y := by
  obtain ⟨a,b⟩ := x
  obtain ⟨c,d⟩ := y
  change 0 < b ∧ b < a ∧ Hmodulus a b = h at hx
  change 0 < d ∧ d < c ∧ Hmodulus c d = h at hy
  obtain ⟨hb, ha, he⟩ := hx
  obtain ⟨hd, hc, hf⟩ := hy
  have p := (dual_iff_semiprime a b).mpr (he.symm ▸ hh)
  have r := (dual_iff_semiprime c d).mpr (hf.symm ▸ hh)
  rw [Hmodulus_eq_mul] at he hf
  obtain ⟨hn, hk⟩ := sorted_primes p.1 r.1 r.2 (orientation (hb.trans ha) hb)
    (orientation (hd.trans hc) hd) (he.trans hf.symm)
  have hs : N a b = N c d := by rw [← coe_Nmodulus, ← coe_Nmodulus, hn]
  have ht : C a b = C c d := by rw [← coe_Cmodulus, ← coe_Cmodulus, hk]
  have hu : u a b ^ 2 = u c d ^ 2 := by
    rw [u_sq_eq_three_N_sub_two_C, u_sq_eq_three_N_sub_two_C, hs, ht]
  have hv : v a b ^ 2 = v c d ^ 2 := by
    rw [v_sq_eq_two_C_sub_N, v_sq_eq_two_C_sub_N, hs, ht]
  unfold u at hu
  unfold v at hv
  have h₁ := sq_eq_sq_iff_eq_or_eq_neg.mp hu
  have h₂ := sq_eq_sq_iff_eq_or_eq_neg.mp hv
  exact Prod.ext (by dsimp; omega) (by dsimp; omega)

private theorem strict_exists {h : ℕ} (g : Gate h) : ∃ z, Strict h z := by
  obtain ⟨n,c,hn,hc,hlt,he,⟨U,hu⟩,⟨V,hv⟩⟩ := g
  have hlt' : (c : ℤ) < n := by exact_mod_cast hlt
  have huv : 0 < |U| := abs_pos.mpr (by
    intro hz
    subst U
    nlinarith [sq_nonneg V])
  have hu' : |U| ^ 2 = 3 * (n : ℤ) - 2 * c := by rw [sq_abs, hu]
  have hv' : |V| ^ 2 = 2 * (c : ℤ) - n := by rw [sq_abs, hv]
  obtain ⟨a,b,ha,hb,hN,hC⟩ := reconstruct_positive_cell_of_diagonal_roots hlt' hu' hv'
    huv (abs_nonneg V)
  have hn' : Nmodulus a b = n := by
    rw [← coe_Nmodulus] at hN
    exact_mod_cast hN
  have hc' : Cmodulus a b = c := by
    rw [← coe_Cmodulus] at hC
    exact_mod_cast hC
  have hh : Hmodulus a b = h := by rw [Hmodulus_eq_mul, hn', hc', he]
  rcases lt_trichotomy a b with hl | hm | hr
  · refine ⟨(b,a),ha,hl,?_⟩
    change Hmodulus b a = h
    have hN' : N b a = N a b := by unfold N; ring
    have hC' : C b a = C a b := by unfold C; ring
    unfold Hmodulus at hh ⊢
    rw [hN', hC', hh]
  · subst b
    have hx : C a a = a ^ 2 := by unfold C; ring
    have hp : (Cmodulus a a).Prime := hc'.symm ▸ hc
    exact (not_prime_abs_square a (by simpa [Cmodulus, hx] using hp)).elim
  · exact ⟨(a,b),hb,hr,hh⟩

theorem gate_iff_unique (h : ℕ) :
    Gate h ↔ SquarefreeSemiprime h ∧ ∃! z, Strict h z := by
  constructor
  · intro g
    obtain ⟨z, hz⟩ := strict_exists g
    obtain ⟨n,c,hn,hc,hlt,he,_⟩ := g
    have hh : SquarefreeSemiprime h := ⟨n,c,hn,hc,ne_of_gt hlt,he⟩
    exact ⟨hh,z,hz,fun _ hx => unique_strict hh hx hz⟩
  · rintro ⟨hh,⟨⟨a,b⟩,hz,_⟩⟩
    change 0 < b ∧ b < a ∧ Hmodulus a b = h at hz
    obtain ⟨hb,ha,he⟩ := hz
    have hp := (dual_iff_semiprime a b).mpr (he.symm ▸ hh)
    refine ⟨_,_,hp.1,hp.2,orientation (hb.trans ha) hb,he.symm.trans (Hmodulus_eq_mul a b),?_⟩
    exact reconstruction_square_gate_necessary (coe_Nmodulus a b).symm (coe_Cmodulus a b).symm

#print axioms unique_strict
#print axioms gate_iff_unique

end EnterpriseMath.PrimeFusion.Boundary
