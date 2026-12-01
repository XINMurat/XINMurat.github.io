---
layout: evidence
title: "Theorem C — `LongForms.lean` proof text"
lang: en
translation_of: ISPAT-METNI.html
---

# Theorem C — `LongForms.lean` proof text

Source: `grh/src/New/Determinant/Twist/LongForms.lean` (250 lines).

## The comment at the top of the file (lines 7–29), summary
Theorem C (`integral_forms_long`): for a family of target forms spanning almost all of the target space, **covolume + 2·index** is bounded below. The target forms form a *twisted lattice* and the bound follows from `TwistedLattice.covolume_add_index_nonneg` with four inputs: (i) auxiliary forms completing a family to a basis, (ii) the family of twists ξ_ι, (iii) injectivity of the lifts Θ_ξ, (iv) the height of Z(1)/Z(ξ_ι).
Notation: d = `D.targetDim`, Y₀ = `D.spaceY 0`; x, x₁, b, a, m, k, t, f are the numbers of `D`; the inequalities between them come from `le_of_hasLogBound`. Z(ξ) = det(Θ_ξ* Θ_ξ) (`chainDeterminant`), Z_j(ξ^j) (`liftDeterminant`); `HeightLe c y`: the height of the family indexed by ι = (l, ℂ ≃ ℚ̄_l) is ≤ c; `HasSmallRatios θ`: Nm Q(ξ_ι) is prime to l and the height of the inverses of the Hecke ratios is ≤ x₁.

Note: `IsAuxiliaryForm` (43–50) is a structure definition and has no proof: y is auxiliary for γ ⇔ (a) if l ∤ Nm Q(ϑ) then γ(ϑ)·Θ_ϑ y is ι-integral, (b) for every σ ∈ Aut(ℂ), ‖σ(Θ₁ y)‖² ≤ exp(2x₁²b²).

---

## 1. `exists_span_isAuxiliaryForm_eq_top` (lines 59–101)

**Statement.** ∃ e ∈ ℤ, γ: MFoldTwist → ℂ such that γ(ϑ) ≠ 0, γ(1) = 1, |γ(ϑ)| = Nm Q(ϑ)^{e/2} · ∏_{i,j<m} turnRatio_{ij}(ϑ), and the auxiliary forms for γ span the target space.

**Idea.** Forms on Y₀ with short lifts that are integral and span Y₀, together with scalars c(ϑ), are already available (`exists_span_short_lifts_eq_top`). Normalise γ = c(ϑ)/c(1); the formula for |γ| comes from the "absolute value up to a norm power" property. The surjective projection onto the target, `goodProjTranslate 1`, carries a spanning set to a spanning set; it preserves integrality and enlarges the norm by at most a factor exp(x^99); the bound is completed by x^99 + x^202 b² ≤ 2x₁²b².

**Steps.**
1. (69) Take c: MFoldTwist → ℂˣ; |c| is F = ∏∏ turnRatio up to a norm power; and the set S = {ψ ∈ Y₀ : ∀ϑ, l ∤ Nm Q(ϑ) ⇒ (c(ϑ)/c(1))·Θ_ϑ ψ integral; ∀σ,g weylNorm²(σ∘Θ₁ψ(g)) ≤ exp(x^202 b²)} spans Y₀. **[source]**
2. (70) F := ∏_{i<m}∏_{j<m} turnRatio_{ij} (product of functions). **[source]**
3. (71–73) F(ϑ) = ∏∏ turnRatio_{ij}(ϑ) (pointwise product; `simp`). **[source]**
4. (74–77) F(1) = 1: since each turnRatio_{ij} is a ramified ratio, its value at 1 is 1. **[source]**
5. (78–81) ∀ϑ, F(ϑ) ≥ 0: ramified ratios are nonnegative, and so is their product. **[source]**
6. (82–84) ∃e ∈ ℤ, |c(ϑ)/c(1)| = Nm Q(ϑ)^{e/2}·F(ϑ) (`exists_norm_div_eq`, c(1) ≠ 0). **[source]**
7. (85–87) The same equality with F expanded (`rw [he, hF]`). **[source]**
8. (88–90) Witnesses: e, γ(ϑ) = c(ϑ)/c(1); γ ≠ 0 (quotient of nonzero elements), γ(1) = c(1)/c(1) = 1, the norm formula; spanning remains. **[source]**
9. (92–93) The image of ⊤ under goodProjTranslate 1 is ⊤ (the projection is a nonzero scalar × identity; `simp`). Intermediate goal: range(scalar·id) = ⊤. **[guess]**
10. (94) By h_span and f(span S) = span(f''S): span(goodProjTranslate 1 '' S) = ⊤. **[source]**
11. (95) Monotonicity: it suffices to show goodProjTranslate 1 '' S ⊆ {auxiliary forms}. **[source]**
12. (96) An element of the image is goodProjTranslate 1 (ψ), ψ ∈ S (h_int, h_short). **[source]**
13. (97–98) x^99 + x^202 b² ≤ 2x₁² b² (`le_of_hasLogBound`). **[source]**
14. (99) Auxiliarity splits into two conditions. **[source]**
15. (100) Integrality: (c(ϑ)/c(1))Θ_ϑ ψ integral ⇒ the lift of the projection is also integral. **[source]**
16. (101) ‖σ Θ₁(proj ψ)‖² ≤ exp(x^99 + x^202 b²) ≤ exp(2x₁²b²). **[source]**

## 2. `HasSmallRatios.heightLe_inv_rpow_mul_prod_turnRatio` (lines 108–115)

**Statement.** If θ has small ratios, then the height of the family (Nm Q(ξ_ι)^{e/2}·∏_{i,j<m} turnRatio_{ij}(ξ_ι))^{-1} is ≤ m²·t·x₁.

**Idea.** The general lemma `heightLe_inv_rpow_mul_prod` is applied on s = range m × range m: #s = m·m; the double product equals the product over the product set.

1. (113–114) From the general lemma, height ≤ #(range m × range m)·t·x₁, then `mono`. **[source]**
2. (114, `by simp`) #(range m × range m)·(t x₁) = m·m·(t x₁). **[guess]**
3. (115) ∏_{(i,j)∈s} = ∏_i ∏_j (`prod_product`). **[guess]**

## 3. `mul_completion_cost_le` (lines 120–131)

**Statement.** If n ≥ (1 − 4/b²)d and d = n + n', then n'(2x₁²b² + b) ≤ d·b.

**Idea.** n' ≤ 4d/b²; the b² in the cost cancels and 4(2x₁² + b^{-1}) ≤ b.

1. (124) b > 0. **[source]**
2. (125) d = n + n' (in the reals). **[source]**
3. (126) n' ≤ (4/b²)d (`linarith`). **[source]**
4. (127) 4(2x₁² + b^{-1}) ≤ b. **[source]**
5. (128–129) n'(2x₁²b²+b) ≤ (4/b²)d(2x₁²b²+b) (`gcongr`). **[source]**
6. (130) = d·4(2x₁² + b^{-1}) (`field`). **[source]**
7. (131) ≤ d·b (`gcongr`). **[source]**

## 4. `exists_hasSmallRatios_heightLe_liftDeterminant_div` (lines 139–151)

**Statement.** ∃θ with small ratios such that, ∀ 1≤j≤m, the height of the family Z_j(1)/Z_j(ξ_ι^j) is ≤ d(f a log⁴b / m − k·directionAmount).

**Idea.** Any regular family works; its single-lift bound is d·k(log b · denominatorBudget − directionAmount), and k·log b·denominatorBudget = f a log⁴b / m.

1. (144) Take a regular family θ. **[source]**
2. (145) θ has small ratios; the height for j ∈ [1,m] remains. **[source]**
3. (146) k ≠ 0. **[source]**
4. (147–149) k·(log b·denominatorBudget) = f a log⁴b/m (definitions unfolded, `field_simp`). **[source]**
5. (150) The goal is rewritten in the form d·k(log b·denominatorBudget − directionAmount) (distributivity). **[guess]**
6. (151) `heightLe_liftDeterminant_ratio`. **[source]**

## 5. `exists_chainDeterminant_one_div_eq` (lines 162–172)

**Statement.** ∃e, ∀ϑ: Z(1)/Z(ϑ) = (Nm Q(ϑ)^{e/2}·∏_{0<i<j≤m} quotientRatio_{ij}(ϑ))^{-d} · ∏_{j=1}^m Z_j(1)/Z_j(ϑ).

**Idea.** The known factorisation of Z(ϑ)/Z(1) is inverted.

1. (168) e and ∀ϑ: Z(ϑ)>0, Z_j(ϑ)>0, Z(ϑ)/Z(1) = s(ϑ)^d·∏ Z_j(ϑ)/Z_j(1). **[source]**
2. (169) Witness e; fix ϑ. **[source]**
3. (170) Only the ratio equality is taken. **[source]**
4. (171) Z(1)/Z(ϑ) = (Z(ϑ)/Z(1))^{-1} = (s^{-1})^d·∏(Z_j(ϑ)/Z_j(1))^{-1}. **[guess]**
5. (172) The result by (a/b)^{-1} = b/a. **[guess]**

## 6. `heightLe_chainDeterminant_one_div` (lines 180–204)

**Statement.** If θ has small ratios and, ∀j, the height of Z_j(1)/Z_j(ξ_ι) is ≤ d(f a log⁴b/m − k·dirAmt), then the height of Z(1)/Z(ξ_ι) is ≤ d(b + f a log⁴b − mainAmount).

**Idea.** The heights of the factors in the factorisation of Lemma 5 are added: inverse of the scalar ≤ b (d-th power ⇒ d·b); the sum of the single lifts is m·d(f a log⁴b/m − k dirAmt) = d(f a log⁴b − mainAmount).

1. (187) Factorisation (e, h_factor). **[source]**
2. (188–189) scalar(ϑ) := Nm Q(ϑ)^{e/2}·∏ quotientRatio_{ij}(ϑ). **[source]**
3. (193) m·m·(t x₁) ≤ b. **[source]**
4. (192, 194) height of scalar(ξ_ι)^{-1} ≤ b (`heightLe_inv_rpow_mul_prod_quotientRatio` + mono). **[source]**
5. (199) m ≠ 0. **[source]**
6. (196, 200) height of ∏_{j=1}^m (Z_j(1)/Z_j(ξ_ι)) ≤ ∑_j d(…) (`HeightLe.prod`), mono with an equality. **[source]**
7. (201) ∑_{j∈[1,m]} constant = m·d(f a log⁴b/m − k dirAmt); mainAmount = m k dirAmt is unfolded. **[guess]**
8. (202) m·d(f a log⁴b/m − k dirAmt) = d(f a log⁴b − m k dirAmt) (`field_simp`). **[guess]**
9. (203) height of (scalar^{-1})^d·∏ ≤ d·b + d(f a log⁴b − mainAmount) = d(b + f a log⁴b − mainAmount) (`pow`, `mul`, `ring`). **[guess]**
10. (203) Pointwise equality of the families is required. **[source]**
11. (204) By h_factor, Z(1)/Z(ξ_ι) = (scalar^{-1})^d·∏… pointwise. **[guess]**

## 7. `integral_forms_long` — Theorem C (lines 214–248)

**Statement.** If y_1,…,y_n are independent, n ≥ (1 − 4/b²)d, index ≤ δ, covolume ≤ c, then d(mainAmount − 3 f a log⁴b) ≤ c + 2δ.

**Idea.** Choose twists θ and auxiliary forms (γ); complete y to a basis with auxiliary forms (z). The twisted lattice inequality gives 0 ≤ c + 2δ + n'(2x₁²b² + b) + d(b + f a log⁴b − mainAmount). The completion cost is ≤ d·b and b ≤ f a log⁴b; the two d·b terms are absorbed into the error, and `linarith` finishes.

1. (219) θ with small ratios, with the single-lift bounds (Lemma 4). **[source]**
2. (220) e, γ: γ ≠ 0, the formula for |γ|, the auxiliaries span (Lemma 1). **[source]**
3. (221) z: Fin n' → auxiliary forms, (y,z) independent, d = n + n'. **[source]**
4. (222) Each z_i is auxiliary. **[source]**
5. (223–225) l ∤ Nm Q(ϑ) ⇒ γ(ϑ)Θ_ϑ z_i is ι-integral. **[source]**
6. (226–228) lattice norm ‖σ z_i‖² = ‖σΘ₁ z_i‖² ≤ exp(2x₁²b²). **[source]**
7. (231) 2·m·m·t·x₁ ≤ b. **[source]**
8. (230, 232–233) height of |γ(ξ_ι)|^{-2} ≤ b: square of Lemma 2 (≤ 2m²t x₁), mono. **[source]**
9. (234) |γ(ξ_ι)|^{-2} = ((Nm Q^{e/2}·∏ turnRatio)^{-1})² (hγ_norm, inv_pow). **[guess]**
10. (235–237) vol(1)/vol(ξ_ι) = Z(1)/Z(ξ_ι) (`volume_targetLattice`). **[guess]**
11. (238) Height ≤ d(b + f a log⁴b − mainAmount) (Lemma 6). **[source]**
12. (241) `injective_lift_targetLattice`: each Θ_ϑ is injective; `hθ.coprime`: θ is admissible for the prime of ι. **[source]**
13. (239–242) 0 ≤ c + 2δ + n'(2x₁²b² + b) + d(b + f a log⁴b − mainAmount) (`covolume_add_index_nonneg`, b_short = 2x₁²b², b_denom = b). **[source]**
14. (243–244) n'(2x₁²b² + b) ≤ d·b (Lemma 3). **[source]**
15. (246–247) d·b ≤ d·f a log⁴b. **[source]**
16. (248) Linear combination: c + 2δ ≥ d·mainAmount − d f a log⁴b − 2d·b ≥ d(mainAmount − 3 f a log⁴b) (`linarith`; the statement of the theorem as the goal). **[source]**

---

## External lemmas invoked

| Name | Statement (mathematics) | Use |
|---|---|---|
| `exists_span_short_lifts_eq_top` | ∃c: twist→ℂˣ, |c| is ∏∏turnRatio up to a norm power; the ψ with (c(ϑ)/c(1))Θ_ϑψ integral and weylNorm² ≤ exp(x^202 b²) span Y₀ | L1 step 1 |
| `HasAbsUpToNormPower.exists_norm_div_eq` | f(1)=1, f≥0, c(1)≠0 ⇒ ∃e, |c(ϑ)/c(1)| = Nm Q(ϑ)^{e/2} f(ϑ) | L1 step 6 |
| `isRamifiedRatio_turnRatio` (+`.apply_one`, `.nonneg`) | i,j<m ⇒ turnRatio_{ij} is a ramified ratio | L1 steps 4–5 |
| `goodProjTranslate_mem_integralForms` | c·Θ_ϑ z integral ⇒ c·Θ_ϑ(goodProjTranslate s z) integral | L1 step 15 |
| `normSqAt_goodProjTranslate_le` | ∀g weylNorm²(σ∘Θ₁z(g)) ≤ e^B ⇒ ‖σΘ₁(proj z)‖² ≤ e^{x^99+B} | L1 step 16 |
| `HasSmallRatios.heightLe_inv_rpow_mul_prod` | F_a ramified for a∈s ⇒ height of (Nm Q^{e/2}∏F_a)^{-1} ≤ #s·t·x₁ | L2 |
| `isRamifiedRatio_turnRatio_of_mem` | s ∈ product set ⇒ turnRatio ramified | L2 |
| `exists_isRegularFamily` | a regular twist family θ exists | L4 |
| `IsRegularFamily.toHasSmallRatios` (statement not found by grep; from the name) | regular ⇒ small ratios | L4 |
| `heightLe_liftDeterminant_ratio` | regular θ: height of Z_j(1)/Z_j(ξ_ι) ≤ d·k(log b·denomBudget − dirAmt) | L4 |
| `exists_chainDeterminant_pos_and_div_chainDeterminant_one_eq` | ∃e: Z>0, Z_j>0, Z(ϑ)/Z(1) = s(ϑ)^d ∏ Z_j(ϑ)/Z_j(1) | L5 |
| `HasSmallRatios.heightLe_inv_rpow_mul_prod_quotientRatio` | height of (Nm Q^{e/2}∏quotientRatio)^{-1} ≤ m²t x₁ | L6 |
| `HeightLe.mono/.mul/.pow/.prod` (statement not found by grep; from usage) | enlarging the bound; heights add under products; multiplied by k under the k-th power | L2, L6, L7 |
| `exists_extend_basis_of_span_eq_top` | y independent, span S = V ⇒ ∃z ⊆ S, (y,z) independent, dim V = n+n' | L7 step 3 |
| `normSqAt_targetLattice` | lattice norm = ‖σΘ₁y‖² | L7 step 6 |
| `volume_targetLattice` | vol(ϑ) = Z(ϑ) (definitional) | L7 step 10 |
| `injective_lift_targetLattice` | Θ_ϑ injective | L7 step 12 |
| `TwistedLattice.covolume_add_index_nonneg` | injectivity, independence, admissible θ, covolume ≤ c, index ≤ δ, γ≠0, γΘz integral, ‖z‖² ≤ e^{b_short}, height of |γ|^{-2} ≤ b_denom, height of volume ratio ≤ b_vol ⇒ 0 ≤ c+2δ+n'(b_short+b_denom)+b_vol | L7 step 13 |
| `le_of_hasLogBound`, `HasLogBound.pos` | inequalities between parameters / positivity | in many places |

## Steps whose internals I could not explain
- L1 step 9 (92–93): which scalar multiple `simp [range_smul, NeZero.ne, End.one_eq_id]` identifies goodProjTranslate 1 with is not visible from the file (the definition was not read).
- The exact statements of the `HeightLe.*` helpers and of `toHasSmallRatios` could not be found by grep; they were inferred from usage.
- L6 steps 7–8: the exact intermediate goal closed by `field_simp` after `Nat.card_Icc`, `add_tsub_cancel_right`.
