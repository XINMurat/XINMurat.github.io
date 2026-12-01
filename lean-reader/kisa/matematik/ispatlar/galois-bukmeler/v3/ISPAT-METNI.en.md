---
layout: evidence
title: "`New/Congruences/FitTwistsExist.lean`: the proof bodies unfolded in mathematical language"
lang: en
translation_of: ISPAT-METNI.html
---

# `New/Congruences/FitTwistsExist.lean`: the proof bodies unfolded in mathematical language

Source: `grh-lean/grh/src/New/Congruences/FitTwistsExist.lean` (535 lines, 19 lemmas/theorems).
External names were taken from `BAGLAM-PAKETI.md`; those not in the package (`HeightLe.of_le`, `IsNegligible.sum_mul_log_le`, `IsLiftGenerator`, `HasLiftRank`, `errorUnit`, the fields of `ClearsProjection`/`HasDenominatorsLe`/`IsRegularFamily`, the bodies of `clearingBound`/`twistError`/`defectBound`/`crystallineLoss`) were found in the repository with grep. The proof bodies of external lemmas were not read.

Tags: "source" = the intermediate goal is written in the Lean text (calc line, `have` type, signature); "guess" = the intermediate goal closed by an automatic tactic (simp, gcongr, simpa, omega, positivity, unification) is not written in the source; it is my inference.

Notation: `D` data; `r = D.r`, `t = D.t = 5r`, `m = D.m`, `k = D.k` (= r+1−m), `f = D.f` (number of infinite places of E), `b = D.natB` (natural-number weight), `h = D.halfGap = r⁸`, `M = D.M = p₀p₁`, `G = D.chosenGroupOrder`, `x = D.x = e^{logX}`, `x₁ = D.x₁`, `v_l` = l-adic valuation, `T` a finite set of primes.

---

## Formulas of the definitions unfolded in this file

- `crystallineLoss h b l = v_l((2b)! · Π^{h³})`, `Π = ∏_{max(b−30h³,0) < k ≤ b+30h³} k` (LocalLoss/Basic.lean:118).
- `defectBound D l = 10⁶ · (m/k) · (b·v_l(M) + crystallineLoss(h,b,l))` (LocalLoss/Basic.lean:125).
- `localDefectBound D l = 4f · defectBound D l` (TraceRelations.lean:99).
- `twistError l D = e'_l = (4f+3)·r·v_l(G) + (1/2)^l` (SelmerHypotheses.lean:307).
- `denominatorError D l = t·v_l(oddClassBound) + 8ft·v_l(G) + 2·v_l(G) + ((4t+1)h²² + h)·v_l(G)` (natural number; `denominatorError_eq_natCast`, TraceRelations.lean:113).
- `clearingBound D l = β_l = localDefectBound + (1+2t)·twistError + denominatorError + v_l(G)` (TraceRelations.lean:128).
- `denominatorBudget = errorUnit/(m k)`, `errorUnit = f · a · (log b)³`, `a = x·b` (FitTwists.lean:153; AdmissibleData.lean:255).
- `IsNegligible C e`: ∀l, `e l ≥ 0`, and for every finite set of primes T, `Σ_{l∈T} e_l log l ≤ x^C` (FitTwists.lean:208).
- `ClearsProjection ι ϑ j β`: on Z = range(goodLift ϑ j) there is a Λ such that `exp(−dim Z · r · β) ≤ ‖ι det Λ‖` and, for every ι-integral y orthogonal to the spurious lifts, `Λ(pr_Z y)` is ι-integral (FitTwists.lean:164).
- `HasDenominatorsLe ι ϑ j β`: `ClearsProjection ι ϑ j β` and, for every main pair p (for j) and every two test forms Ξ, Ξ′, `‖ι⟨pr_φ Ξ, pr_φ Ξ′⟩‖ ≤ e^β`, φ = trivialLift (FitTwists.lean:180).
- `HasSmallRatios θ`: ∀κ=(ℓ,ι), `gcd(ℓ, N(Q(θκ))) = 1`; for every j, ramified p, s=±1, the height of the family `κ ↦ (p.ratio(θκ^j, s))⁻¹` is ≤ x₁ (FitTwists.lean:218).
- `IsRegularFamily θ` = `HasSmallRatios θ` + for every j, with γ: ℕ→ℝ, `Σ_T γ_ℓ ≤ denominatorBudget` and ∀κ, `HasDenominatorsLe κ.2 (θκ)^j j γ_{κ.1}` (FitTwists.lean:197, 229).
- `HeightLe c y`: with H≠0, α, h_l ≥ 0, ∀σ `|σH| ≤ e^α`, ∀ι `‖ι(H y_ι)‖ ≤ l^{h_l}`, `α + Σ_T h_l log l ≤ c` (Heights.lean:41).

---

## 1. `New.Selmer.DenominatorLe.clearsProjection` (51–61)

**Idea.** `DenominatorLe` (TestedForms.lean:413) gives a Λ; the determinant lower bound is written with `#RowIndex · β`. Since `#RowIndex = r` and β ≤ β′, the same Λ is a witness for the weaker `ClearsProjection … β′`. In the chain: it converts the first component of `exists_mFoldTwist_hasDenominatorsLe` (508) from DenominatorLe to ClearsProjection.

1. (55) Unfold `DenominatorLe`: Λ ∈ End(Z), `h_det: exp(−dim Z·(#RowIndex·β)) ≤ ‖ι det Λ‖`, `h_int`: for integral + orthogonal y, Λ(pr y) is integral (and a matching condition). **[source]**
2. (56) Witness Λ; the integrality condition is the first component of `h_int` (the matching condition is dropped). **[source]**
3. (57–58) calc: `exp(−dim Z·(r β′)) ≤ exp(−dim Z·(#RowIndex·β))`. **[source]**
4. (59) `#RowIndex = r` (`card_rowIndex`). **[source]**
5. (60) `gcongr`: exp is monotone; the goal is reduced to `dim Z · r · β ≤ dim Z · r · β′`, and from there to `β ≤ β′` (dim Z, r ≥ 0). **[guess]**
6. (61) `≤ ‖ι det Λ‖` = `h_det`. **[source]**

## 2. `New.Selmer.sum_padicValNat_mul_log_le` (65–76)

**Idea.** For natural numbers a ≤ b, `Σ_{l∈T} v_l(a) log l ≤ log a ≤ log b` (fundamental theorem of arithmetic). The core of all the "negligibility" computations in the file.

1. (67–68) `v_l(a) = a.factorization(l)` (l prime). **[source]**
2. (69–70) Extend from T to T ∪ supp(a); since the added terms satisfy `factorization·log l ≥ 0`, the sum increases (the nonnegativity side condition is closed by `grw`). **[guess]**
3. (71–73) `Σ_{l∈T∪supp} a.factorization(l)·log l = log a` (`log_nat_eq_sum_factorization`, terms outside the support are zero; `by simp`: 0·log l = 0 for l). **[source]**
4. (74–76) `log a ≤ log b`: written with `log⁺` (in the case a=0, log 0 = 0 in Lean), monotonicity of `posLog`, `0 ≤ a ≤ b`. **[source]**

## 3. `New.Selmer.sum_half_pow_mul_log_le` (78–84)

**Idea.** `Σ_T 2^{−l} log l ≤ 2`; the sum of the `(1/2)^l` term in twistError.

1. (80–81) `log l ≤ l` ⇒ `2^{−l} log l ≤ l·2^{−l}`. **[source]**
2. (82–83) A finite sum of nonnegative terms ≤ the sum of the series `Σ n xⁿ = x/(1−x)²`, x = 1/2 (`hasSum_coe_mul_geometric_of_norm_lt_one`). **[source]**
3. (84) `(1/2)/(1/2)² = 2`. **[source]**

## 4. `New.Selmer.prod_Ioc_natB_le_pow` (90–100)

**Idea.** `Π = ∏_{(b−30h³, b+30h³]} k ≤ (b+30h³)^{60h³}`: at most 60h³ factors, each ≤ the upper endpoint.

1. (93) `h > 0` (`k+t+1 ≤ halfGap`). **[source]**
2. (94) `hCube := h³`. **[source]**
3. (95–97) `#(Ioc) = (b+30h³) − (b−30h³) ≤ 60h³` (truncated subtraction; omega). **[source]**
4. (98–99) `Π ≤ (b+30h³)^{#Ioc}` (each k ≤ b+30h³). **[source]**
5. (100) Monotonicity in the exponent (base > 0). **[source]**

## 5. `New.Selmer.sum_defectBound_mul_log_le` (109–130)

**Idea.** `Σ_T defectBound·log l ≤ 10⁶(m/k)(b log M + log((2b)!·((b+30h³)^{60h³})^{h³}))`: defectBound is a linear combination of two valuations; each is bounded by a log via Lemma 2.

1. (116) `hCube := h³`.  **[source]**
2. (117–118) `N := (2b)! · Π^{h³}` (so that crystallineLoss = v_l(N)). **[source]**
3. (119–120) `N ≤ (2b)!·((b+30h³)^{60h³})^{h³}` (Lemma 4 + monotonicity of powers). **[source]**
4. (121–127) The equality `Σ defectBound·log l = 10⁶(m/k)(b·Σ v_l(M) log l + Σ v_l(N) log l)`; definitions unfolded termwise, then `ring`. The per-term intermediate goal `10⁶(m/k)(b v_l(M)+v_l(N)) log l = …` is not written in the source. **[guess]**
5. (128–130) `gcongr` leaves two subgoals: `Σ v_l(M) log l ≤ log M` (Lemma 2, a=b=M) and `Σ v_l(N) log l ≤ log(upper bound)` (Lemma 2 + step 3); the nonnegativity of the coefficients (10⁶, m/k, b) is handled inside gcongr. **[guess]**

## 6. `New.Selmer.sum_localDefectBound_mul_log_le` (137–151)

**Idea.** Sum of the local losses `≤ 4·10⁶·e¹⁸⁰·f·(m/k)·b·log b` (b = e^{logB} real). The bound of the bracket by `e¹⁸⁰ b log b` comes from the magnitude lemma.

1. (141–145) `h_bracket: b log M + log((2b)!·…) ≤ e¹⁸⁰·b·logB` — `D.le_of_hasLogBound` (in the invoked lemma; the mechanism is not here). **[source]**
2. (146–148) `Σ loc·log l = 4f·Σ defectBound·log l` (unfolding the definition). **[source]**
3. (149–150) Substitute Lemma 5 and h_bracket. **[source]**
4. (151) `ring`. **[source]**

## 7. `New.Selmer.isNegligible_padicValNat_oddClassBound` (158–171)

**Idea.** `l ↦ v_l(oddClassBound)` is negligible with exponent 2000: `oddClassBound ≤ 2^{4(N+t+3)^{27}}·h_E`, `log h_E ≤ x³⁰`.

1. (160) Nonnegativity (natural number); arbitrary T. **[source]**
2. (161–163) `Σ ≤ log(2^{4(N+t+3)^{27}} h_E)` (Lemma 2 + `oddClassBound_le`). **[source]**
3. (164–168) `= 4(N+t+3)^{27} log 2 + log h_E` (`log_mul`, `log_pow`, h_E ≠ 0). **[source]**
4. (169–170) `≤ … + x³⁰` (`log_classNumber_le`). **[source]**
5. (171) `≤ x²⁰⁰⁰` (`le_of_hasLogBound`, in the invoked lemma). **[source]**

## 8. `New.Selmer.isNegligible_twistError` (176–185)

**Idea.** `e'_l` is negligible with exponent 999.

1. (178) Nonnegativity (NNReal). **[source]**
2. (179–182) `Σ e'_l log l = (4f+3) r Σ v_l(G) log l + Σ 2^{−l} log l`. **[source]**
3. (183–184) `≤ (4f+3) r log G + 2` (Lemma 2, Lemma 3). **[source]**
4. (185) `≤ x⁹⁹⁹` (`le_of_hasLogBound`). **[source]**

## 9. `New.Selmer.isNegligible_denominatorError` (192–208)

**Idea.** `denominatorError` = t·v_l(oddClassBound) + c·v_l(G), c = 8ft+2+((4t+1)h²²+h); negligible with exponent 4000.

1. (194) Nonnegativity (`toReal ≥ 0`). **[source]**
2. (196) `c := 8ft + 2 + ((4t+1)h²² + h)`. **[source]**
3. (197–204) `Σ e_l log l = t·Σ v_l(oddClassBound) log l + c·Σ v_l(G) log l` (`denominatorError_eq_natCast`, ring). **[source]**
4. (205–207) `≤ t x²⁰⁰⁰ + c log G` (Lemma 7, Lemma 2). **[source]**
5. (208) `≤ x⁴⁰⁰⁰` (`le_of_hasLogBound`). **[source]**

## 10. `New.Selmer.isNegligible_padicValNat_card_stdClasses` (213–223)

**Idea.** `h = #(U(1) classes, level chosenLevel) ≤ exp(x³⁰)`, hence `Σ v_l(h) log l ≤ log h ≤ x³⁰`.

1. (216) Nonnegativity. **[source]**
2. (217–219) `#StdClasses ≤ exp(x³⁰)`: `card_stdClasses_le_exp`, since `principalLevel(π_M π_N) ≤ chosenLevel` (π_M | π_Mπ_N) and `#Unit = 1 ≤ n_m`. **[source]**
3. (220–222) `Σ ≤ log #StdClasses` (Lemma 2). **[source]**
4. (223) `log # ≤ x³⁰ ⇔ # ≤ exp(x³⁰)`, # > 0. **[source]**

## 11. `New.Selmer.sum_clearingBound_add_padicValNat_le` (232–255)

**Idea.** `Σ_T (β_l + v_l(#StdClasses)) log l ≤ denominatorBudget`. Splits β_l into its components, bounds each piece by the previous lemmas, and fits the total into the budget.

1. (239–247) `Σ = Σ loc·log + (1+2t) Σ e'·log + Σ e·log + Σ v(G)·log + Σ v(#)·log` (unfolding clearingBound; ring). **[source]**
2. (248–254) `≤ 4·10⁶e¹⁸⁰ f(m/k) b logB + (1+2t)x⁹⁹⁹ + x⁴⁰⁰⁰ + log G + x³⁰` (Lemmas 6, 8, 9, 2, 10). **[source]**
3. (255) `≤ denominatorBudget` (`le_of_hasLogBound`; the size comparison is in the invoked lemma). **[source]**

## 12. `New.Selmer.isRepOfType_one` (265–286)

**Idea.** The rank-1 trivial ℓ-adic representation is `IsRepOfType`, with labels X−1, jumps {0}, level ∅, for every descent pair whose W has rank 1 (Unit). The main summand of the main pairs comes from this representation (Lemma 13).

1. (270–275) For each A: finite type, jump {0}, `X−1` kills every s — `localConditions_char_of_finite_image_inertia`, μ = 1 is continuous and its image on inertia is finite (`by simp`). **[source]**
2. (276) Split into three functions with `choose`. **[source]**
3. (278) Continuity: `continuous_one`. **[source]**
4. (279) Trace nondegeneracy: r(g) = 1 ⇒ span = scalars; `tr(x·1) = 0 ⇒ x = 0` (1×1 matrix). **[guess]**
5. (280) The conjugate self-duality trace condition, for the trivial representation, by simp. **[guess]**
6. (281–282) Local conditions: finite type, jumps, and good behaviour via `isGoodAt_iff`. **[source]**
7. (283) The `labelled` field is left open: at the chosen place, inertia passes through the label roots. **[source]**
8. (285–286) The roots of `X − 1 = X − C 1` are {1}; the goal reduces to `h_kills A s`. **[guess]**

## 13. `New.Selmer.exists_isMainSummand_mainPair` (297–313)

**Idea.** For each main pair p=(ν,z), gives a main summand T for the trivial representation, the untwisted U(1)→U(2z) lift and the constant eigensystem 1. The mechanism is in `exists_isMainSummand_of_isRepOfType`; here only the weight/jump arithmetic is matched.

1. (301) p = ((q,j), hq), `hq: q.IsMainPair j`. **[source]**
2. (303–304) Apply `exists_isMainSummand_of_isRepOfType`: lift setting `isLiftSetting_mainPair 1 hq`, b = 1, J = {0}, R = 1, Lemma 12; remaining: the trace condition and the weight condition. **[source]**
3. (304, `by simp`) Trace condition: `tr 1 = 1 = ι(1)`, limit of a constant sequence. **[guess]**
4. (306–307) `#RankOneIndex z = 2z`, `2 ≤ z` (`hasLiftRank`). **[source]**
5. (308–309) `c_v − z + 2z/2 = c_v` (integer division; grind with `le_negWeight`). **[source]**
6. (310) `(1 − (2z−1))/2 = 1 − z` (omega). **[source]**
7. (311) `0 − (1 − z − s·(−c)) = z − 1 − s·c` (ring). **[source]**
8. (312–313) The shifted jump `0 − ((1 − rankDiff)/2 − ε·weight)` turns into `z − 1 − ε c` by these equalities; closed by `isMainSummandWeights_mainPair hq` (the exact form of the relation rankDiff = 2z − 1, weight = −c is not written in the source). **[guess]**

## 14. `New.Selmer.range_goodLift_le_span_hasLiftHeckePolynomial` (326–354)

**Idea.** The lift space Z_j = range(goodLift ϑ j) is spanned by forms (i) in the image of the type projection of a good label family, (ii) having the lift Hecke polynomial of a Hecke eigensystem seen in W_m. The eigensystems are independent of ϑ; this permits choosing main summands with finite multiplicity.

1. (340) `range_goodLift_le`: for every q, good eigenform y ∈ W_j, good family c and `singleLift y ∈ range(tupleIdem c)`, it suffices to show that `singleLift y` is in the span. **[source]**
2. (341–342) If y = 0, the lift 0 ∈ span. **[guess]**
3. (344) `jmax = m ∈ [1,m]` (1 ≤ m, `nat_le_of_hasLogBound`). **[source]**
4. (345–346) q is seen among the good forms of W_m: otherwise, by `goodForms_inf_eigenPart_eq_bot_of_eq_bot`, it is not in W_j either, contradicting y ≠ 0. **[source]**
5. (347) y ∈ goodForms(W_j) ∧ y ∈ eigenPart(W_j, q). **[source]**
6. (348) `singleLift y ∈ Z_j`. **[source]**
7. (349–351) The lift has the lift Hecke polynomial of q (`hasLiftHeckePolynomial_singleLift`). **[source]**
8. (352–354) It belongs to the spanning set: c, `isLiftSetting_descentPair`, `range_tupleIdem_le` (range(tupleIdem c) ⊆ range(e₀)), q, hq. **[source]**

## 15. `New.Selmer.exists_mFoldTwist_selmerLengthLe_inv_ratio_le` (377–403)

**Idea.** A wrapper that applies the twisting theorem (for the rank-r family R and the rank-1 family R₁) to a single family over A ⊕ B; it converts the valuation bound of the L-value ratio into a norm bound.

1. (393) Index: `r(inl a) = RowIndex`, `r(inr b) = Unit` (`SummandCoordIndex`, `getRight?.map 0`). **[source]**
2. (394–396) `S(inl a) = R a`, `S(inr b) = R₁ b`. **[source]**
3. (397–398) Each S i is `IsMainSummandLike`. **[source]**
4. (399) `exists_mFoldTwist_hasDivisibleSelmerLengthLe` ⇒ τ (twisting theorem; mechanism in the invoked lemma). **[source]**
5. (400) Witness τ, arbitrary j. **[source]**
6. (401) For j: IsAuxTwist, divisible Selmer length ≤ e'_ℓ, ratio valuation ≤ e'_ℓ. **[source]**
7. (402–403) Combine; `v(ι ratio) ≤ e'` ⇒ `‖ι ratio⁻¹‖ ≤ exp(e' log ℓ) = ℓ^{e'}` (`norm_inv_le_exp_of_ellVal_le`). **[source]**

## 16. `New.Selmer.denominatorLe_range_goodLift` (415–434)

**Idea.** If there is an auxiliary twist and, for each W_m-eigensystem, a main summand with short Selmer, then the denominator of the projection onto Z_j is cleared by `ℓ^{dim Z·r·β_ℓ}`. The denominator bound itself is in `denominatorLe_clearingBound`; here it is verified that Z is spanned by "lift generators".

1. (426–428) `μ_{ϑ,j} = μ_{1,j} · ϑ` (liftChar = untwisted·ϑ, the character of the trivial twist is 1). **[source]**
2. (429–430) Apply `denominatorLe_clearingBound`; with Lemma 14 and `span_mono`, the goal: every y in the set of Lemma 14 is an `IsLiftGenerator`. **[source]**
3. (431) y: in Z, type/lift setting conditions, q, hq, Hecke polynomial. **[source]**
4. (432) `h_summand q hq` ⇒ R, IsMainSummand, Selmer bound. **[source]**
5. (434) IsLiftGenerator witness: V = descentPair(1, j), hR, h_char, Selmer. **[source]**

## 17. `New.Selmer.denominatorLe_span_trivialLift` (444–464)

**Idea.** The same mechanism for the line ℂ·φ of the U(1)→U(2z) lift of the main pair, with β_ℓ (r = Unit, dim = 1).

1. (455–457) `μ(lValueData ϑ) = μ(lValueData 1)·ϑ`. **[source]**
2. (458) Apply `denominatorLe_clearingBound`; for the singleton set it suffices that φ is a lift generator. **[source]**
3. (460–462) φ ∈ ℂφ; labels X−1, `isLiftSetting_mainPair`, E = tupleIdem itself (le_rfl); eigensystem 1 (`hasLiftHeckePolynomial_trivialLift`); R, hR, h_char, Selmer. **[source]**
4. (464) `φ ∈ range typeProjection` (`trivialLift_mem_range_typeProjection`; `convert` because the DecidableEq instances are only propositionally equal). **[source]**

## 18. `New.Selmer.exists_mFoldTwist_hasDenominatorsLe` (475–512)

**Idea.** For a single prime ℓ and ι: collect finitely many main summands (j × W_m-eigensystem, and the main pairs); the twisting theorem gives a single τ; for τ^j the ratios are small and the denominator bounds are β_ℓ log ℓ (+ the ℓ-part of the class number).

1. (485–486) `systems = {q : goodForms(W_m) ∩ eigenPart q ≠ 0}`. **[source]**
2. (487) Finite (`finite_setOf_inf_eigenPart_ne_bot`). **[source]**
3. (488–490) For each (j,q), a main summand T (`exists_isMainSummand_descentPair`). **[source]**
4. (491) Choice of R. **[source]**
5. (492) R₁: for each main pair (Lemma 13). **[source]**
6. (493–494) Lemma 15, A = LiftIndex × systems, B = main pairs; `IsMainSummandLike` = `hR.left`. **[source]**
7. (496) Four components, depending on j. **[source]**
8. (497–499) `gcd(ℓ, N(Q)) = 1`: at j = 1, the auxiliarity part of IsAuxTwist + `coprime_prod_q_of_isAuxiliary`; the Q of τ^1 must be the same as that of τ (definitionally). **[guess]**
9. (500–503) For each j: `DenominatorLe` for Z_j (Lemma 16). **[source]**
10. (504–506) The stabilisers of U(1) at chosenLevel are trivial (`classAut_eq_bot_of_le_chosenLevel`). **[source]**
11. (507) HasDenominatorsLe structure: τ, coprime, ratio, two fields. **[source]**
12. (508) ClearsProjection: Lemma 1, `β ≤ β + v_ℓ(#)·log ℓ` (positivity). **[source]**
13. (509–512) Main pair: Lemma 17 + `norm_inner_starProjection_le` ⇒ `‖ι⟨…⟩‖ ≤ exp(β + v_ℓ(#StdClasses(Y.chosenLevel)) log ℓ)`; Y.chosenLevel is matched with D.chosenLevel by unification. **[guess]**

## 19. `New.exists_isRegularFamily` (517–535)

**Idea.** The main result: for each κ = (ℓ, ι), the τ of Lemma 18 is chosen; the bounds summed over ℓ give height ≤ x₁ and the denominator budget.

1. (519–526) Lemma 18 for each κ (by constructing a `ThePrime` instance). **[source]**
2. (527) Choose θ, coprime, ratio, denominator functions. **[source]**
3. (529–530) `Σ_T e'_l log l ≤ x₁` (Lemma 8 + `x⁹⁹⁹ ≤ x₁`). **[source]**
4. (531–533) coprime; `height_le`: `HeightLe.of_le`, e_l = e'_l log l, norm bound h_ratio. **[source]**
5. (534–535) γ_l = β_l log l + v_l(#) log l; the total by Lemma 11, the bounds by h_denominators. **[source]**

---

## Table of external lemmas and definitions

| Name | File:line | Mathematical counterpart | Use |
|---|---|---|---|
| `card_rowIndex` | UpperBound/Objects/LabelsAndIndexTypes.lean:275 | #RowIndex = r | L1 |
| `log_nat_eq_sum_factorization`, `Finsupp.sum_of_support_subset`, `posLog_le_posLog`, `hasSum_coe_mul_geometric_of_norm_lt_one`, `prod_le_pow_card`, `Nat.card_Ioc` | Mathlib (not found in the repository; standard) | log n = Σ v_p(n) log p; Σ n xⁿ = x/(1−x)²; … | L2–L4 |
| `k_add_t_add_one_le_halfGap` | Reduction/Data/Magnitudes.lean:605 | k+t+1 ≤ r⁸ | L4 |
| `crystallineLoss`, `defectBound` | LocalLoss/Basic.lean:118, 125 | the formulas above | L5 |
| `localDefectBound` | TraceRelations.lean:99 | 4f·defect | L6 |
| `Data.le_of_hasLogBound` | Reduction/Data/Magnitudes.lean:405 | \|F\| ≤ e^l, e^{l'} ≤ G, l<l' ⇒ F ≤ G | L6,7,8,9,11,19 |
| `nat_le_of_hasLogBound` | Magnitudes.lean:411 | natural-number version | L10,14,18 |
| `oddClassBound`, `oddClassBound_le` | TraceRelations.lean:74, 82 | ≤ 2^{4(N+t+3)^{27}} h_E | L7 |
| `log_classNumber_le` | Reduction/Data/Sizes.lean:161 | log h_E ≤ x³⁰ | L7 |
| `twistError` | SelmerHypotheses.lean:307 | (4f+3) r v_ℓ(G) + 2^{−ℓ} | L8 |
| `denominatorError_eq_natCast` | TraceRelations.lean:113 | explicit natural-number formula | L9 |
| `IsNegligible.sum_mul_log_le` | Determinant/Twist/FitTwists.lean:212 | Σ e_l log l ≤ x^C | L9,11,19 |
| `card_stdClasses_le_exp` | UpperBound/Size/Estimates.lean:303 | #Γ\G_f/K ≤ exp(x³⁰) | L10 |
| `principalLevel_le_chosenLevel` | UpperBound/Objects/LiftChains.lean:510 | π_M \| a ⇒ K(a) ⊆ chosenLevel | L10 |
| `clearingBound` | TraceRelations.lean:128 | β_ℓ | L11,16,17,18 |
| `localConditions_char_of_finite_image_inertia` | Lib/PadicHodge/Characters.lean:993 | character with finite inertia image: finite type, jump 0, X−μ(s) kills | L12 |
| `isGoodAt_iff` | not found (not grepped / outside the package) | local good behaviour | L12 |
| `aroots_X_sub_C` | Mathlib | the roots of X − a are {a} | L12 |
| `exists_isMainSummand_of_isRepOfType` | GaloisRepresentations/RowsFromEigensystems.lean:391 | representation of type + trace limit + weight condition ⇒ main summand | L13 |
| `isLiftSetting_mainPair` | AttachedRepresentations.lean:123 | lift setting of a main pair labelled X−1 | L13,17 |
| `isMainSummandWeights_mainPair` | RowsFromEigensystems.lean:202 | the jumps satisfy the z−1−εc conditions | L13 |
| `range_goodLift_le` | Determinant/Chain/NormOfChain.lean:499 | Z_j is spanned by the lifts of good eigenforms | L14 |
| `goodForms_inf_eigenPart_eq_bot_of_eq_bot` | Spanning/Multiplicities/EqualMultiplicities.lean:398 | an eigensystem not in W_m is not in W_j either | L14 |
| `hasLiftHeckePolynomial_singleLift` | Determinant/Norms/AdjointThetaLift.lean:1030 | Hecke polynomial of the lift = q-Pochhammer × rank-r polynomial | L14 |
| `isLiftSetting_descentPair` | AttachedRepresentations.lean:81 | good family ⇒ lift setting | L14 |
| `range_tupleIdem_le` | NormOfChain.lean:454 | range(tupleIdem c) ⊆ range(e₀) | L14 |
| `exists_mFoldTwist_hasDivisibleSelmerLengthLe` | Selmer/TwistingTheorem.lean:370 | twisting theorem | L15 |
| `norm_inv_le_exp_of_ellVal_le` | TwistingTheorem.lean:55 | v(ιx) ≤ c ⇒ ‖ι x⁻¹‖ ≤ ℓ^c | L15 |
| `toAutChar_one_and_toTwist_one_and_Q_one` | Determinant/Twist/FitTwists.lean:69 | trivial twist: character 1, Q = ∅ | L16,17 |
| `denominatorLe_clearingBound` | FirstOrder/DenominatorBound.lean:1321 | auxiliary twist + lift generators ⇒ DenominatorLe(β_ℓ log ℓ) | L16,17 |
| `IsLiftGenerator` | DenominatorBound.lean:742 | in Z, of lift-setting type, lifts an eigensystem with a main summand with short Selmer | L16,17 |
| `LValueData.hasLiftHeckePolynomial_trivialLift` | OneLift/HeckeValues/CharacterLiftNorm.lean:215 | φ is a lift of the trivial system | L17 |
| `trivialLift_mem_range_typeProjection` | AttachedRepresentations.lean:151 | φ ∈ range(e_{X−1}) | L17 |
| `finite_setOf_inf_eigenPart_ne_bot` | Spanning/Multiplicities/HeckeEigensystems.lean:438 | finitely many eigensystems | L18 |
| `exists_isMainSummand_descentPair` | RowsFromEigensystems.lean:480 | W_m-eigensystem ⇒ main summand | L18 |
| `coprime_prod_q_of_isAuxiliary` | Selmer/ClassSums.lean:390 | auxiliary Q ⇒ ℓ ∤ N(Q) | L18 |
| `classAut_eq_bot_of_le_chosenLevel` | UpperBound/Objects/LiftChains.lean:535 | stabilisers trivial | L18 |
| `DenominatorLe.norm_inner_starProjection_le` | OneLift/HeckeValues/CentralAction.lean:324 | ‖ι⟨pr Ξ, pr Ξ′⟩‖ ≤ exp(β + v_ℓ(h_{U(1)}) log ℓ) | L18 |
| `HeightLe.of_le` | Reduction/Lattices/Heights.lean:125 | Σ e_l ≤ c and ‖ι y‖ ≤ e^{e_l} ⇒ height ≤ c | L19 |

## Steps I could not explain

- L12 steps 4–5 (279–280): exactly which intermediate goal `simp` reduces the `IsTraceNondeg` and `trace_conj` fields to (the definition of IsConjSelfDual was not read).
- L12 step 6 (282): the statement of `isGoodAt_iff` was not searched for / not found; only from the form of its use can the "finite type + killing" equivalence be read off.
- L13 step 8: the sign/shift relation between `DescentPair.weight` and `negWeight` (why h_weight rewrites O.weight) is not explicit in the source.
- L18 step 8: the definitional equality of the Q set of `powTwist 1` with τ.Q.
- The size comparisons in the `le_of_hasLogBound` calls (e.g. `x⁹⁹⁹ ≤ x₁`, the sum of five terms ≤ budget) lie entirely in the invoked lemma / the instance mechanism.

## Summary of the Galois/Selmer side

1. **Existence of the main summands (only matching in this file):** for the W_m-Hecke eigensystems, the rank-r main summand `exists_isMainSummand_descentPair` (in the invoked lemma, used at 488–490); for the main pairs, the rank-1 main summand from the trivial character: `isRepOfType_one` (265) + `exists_isMainSummand_mainPair` (297). The work done in this file: the local conditions of the trivial representation (270–275) and the jump arithmetic (306–313).
2. **Finiteness:** The lift space is spanned by finitely many eigensystems independent of ϑ — `range_goodLift_le_span_hasLiftHeckePolynomial` (326); finiteness of the eigensystems at 487. Thanks to this, a single twist works for all j and eigensystems.
3. **Twisting theorem:** The τ that makes all main summands simultaneously have short Selmer and keeps the L-ratios small — in the invoked lemma (`exists_mFoldTwist_hasDivisibleSelmerLengthLe`, TwistingTheorem.lean:370); this file only combines the two families (`exists_mFoldTwist_selmerLengthLe_inv_ratio_le`, 377).
4. **Selmer ⇒ denominator:** Short Selmer group + auxiliary twist ⇒ projection denominator ≤ ℓ^{β_ℓ} — in the invoked lemma (`denominatorLe_clearingBound`); this file verifies the lift generator condition (`denominatorLe_range_goodLift` 415, `denominatorLe_span_trivialLift` 444) and converts it into an inner product bound (invoked `norm_inner_starProjection_le`, 512).
5. **Summation over primes (complete in this file):** the Σ log l-weighted sum of β_l and the error terms is within the budget: Lemmas 2–11; final assembly `exists_isRegularFamily` (517) — height ≤ x₁ (529–533) and the denominator budget (534–535).
