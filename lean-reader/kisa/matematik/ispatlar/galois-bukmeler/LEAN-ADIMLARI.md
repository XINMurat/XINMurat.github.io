---
layout: evidence
title: "FitTwistsExist.lean — ispat adımları (çeviriye bakılmadan)"
lang: tr
---

# FitTwistsExist.lean — ispat adımları (çeviriye bakılmadan)

Kaynak: grh/src/New/Congruences/FitTwistsExist.lean (536 satır). Yorumlar hariç.

## L1 DenominatorLe.clearsProjection (51-61)
- L1.1 (55) obtain ⟨Λ, h_det, h_int⟩ := h_denom — operatör, determinant alt sınırı, tamlık.
- L1.2 (56) refine ⟨Λ, ?_, …(h_int …).left⟩ — aynı Λ; temizleme koşulu h_int'in sol bileşeni.
- L1.3 (57-58) calc: exp(-(dimZ·(r·β'))) ≤ exp(-(dimZ·(card RowIndex·β)))
- L1.4 (59) rw [D.card_rowIndex] — card RowIndex = r.
- L1.5 (60) gcongr — β ≤ β' monotonluğu.
- L1.6 (61) _ ≤ ‖ι Λ.det‖ := h_det.

## L2 sum_padicValNat_mul_log_le (65-76)
- L2.1 (67-68) Σ v_l(a) log l = Σ a.factorization l · log l (factorization_def).
- L2.2 (69-70) ≤ T ∪ supp(a.factorization) üzerindeki toplam (grw, alt küme).
- L2.3 (71-73) = log a (log_nat_eq_sum_factorization, sum_of_support_subset).
- L2.4 (74-76) ≤ log b (posLog'a çevirme, posLog monoton, a ≤ b).

## L3 sum_half_pow_mul_log_le (78-84)
- L3.1 (80-81) Σ (1/2)^l log l ≤ Σ l (1/2)^l (log l ≤ l).
- L3.2 (82-83) ≤ (1/2)/(1-1/2)^2 (hasSum_coe_mul_geometric, sum_le_hasSum).
- L3.3 (84) = 2 (norm_num).

## L4 prod_Ioc_natB_le_pow (90-100)
- L4.1 (93) have h_pos : 0 < halfGap.
- L4.2 (94) set hCube := halfGap^3.
- L4.3 (95-97) have h_card : #Ioc(...) ≤ 60·hCube (Nat.card_Ioc, omega).
- L4.4 (98-99) calc: ∏ k ≤ (natB+30hCube)^#Ioc (prod_le_pow_card, her k ≤ üst uç).
- L4.5 (100) ≤ (natB+30hCube)^(60hCube) (pow_le_pow_right, h_pos ile positivity).

## L5 sum_defectBound_mul_log_le (109-130)
- L5.1 (116) set hCube.
- L5.2 (117-118) let N := (2natB)! · (∏_{Ioc} k)^hCube.
- L5.3 (119-120) have hN : N ≤ (2natB)!·((natB+30hCube)^(60hCube))^hCube (L4 ile).
- L5.4 (121-127) calc =: Σ defectBound·log l = 10⁶(m/k)(natB·Σ v_l(M) log l + Σ v_l(N) log l) (mul_sum, sum_add_distrib, push_cast defectBound/crystallineLoss, ring).
- L5.5 (128-130) ≤ hedef: gcongr; L2 ile a=b=M ve a=N ≤ b (hN).

## L6 sum_localDefectBound_mul_log_le (137-151)
- L6.1 (141-145) have h_bracket: natB log M + log((2natB)!·…) ≤ e^180·b·logB (push_cast; D.le_of_hasLogBound).
- L6.2 (146-148) calc =: Σ localDefectBound·log l = 4f·Σ defectBound·log l (simp).
- L6.3 (149-150) ≤ 4f(10⁶(m/k)(e^180 b logB)) (L5, h_bracket).
- L6.4 (151) = hedef (ring).

## L7 isNegligible_padicValNat_oddClassBound (158-171)
- L7.1 (160) refine ⟨negatif olmama, ∀T…⟩.
- L7.2 (161-163) calc: Σ v_l(oddClassBound) log l ≤ log(2^(4(N+t+3)^27)·h_E) (L2 + oddClassBound_le).
- L7.3 (164-168) = 4(N+t+3)^27 log2 + log h_E (log_mul, log_pow).
- L7.4 (169-170) ≤ … + x^30 (D.log_classNumber_le).
- L7.5 (171) ≤ x^2000 (le_of_hasLogBound).

## L8 isNegligible_twistError (176-185)
- L8.1 (178) refine ⟨negatif olmama, …⟩.
- L8.2 (179-182) calc =: (4f+3)r·Σ v_l(chosenGroupOrder) log l + Σ (1/2)^l log l.
- L8.3 (183-184) ≤ (4f+3)r log chosenGroupOrder + 2 (L2, L3).
- L8.4 (185) ≤ x^999 (le_of_hasLogBound).

## L9 isNegligible_denominatorError (192-208)
- L9.1 (194) refine ⟨toReal ≥ 0, …⟩.
- L9.2 (196) let c := 8ft+2+((4t+1)halfGap^22+halfGap).
- L9.3 (197-204) calc =: t·Σ v_l(oddClassBound) log l + c·Σ v_l(chosenGroupOrder) log l (denominatorError_eq_natCast, ring).
- L9.4 (205-207) ≤ t·x^2000 + c·log chosenGroupOrder (L7, L2).
- L9.5 (208) ≤ x^4000.

## L10 isNegligible_padicValNat_card_stdClasses (213-223)
- L10.1 (216) refine ⟨≥0, …⟩.
- L10.2 (217-219) have h_classes: #StdClasses(chosenLevel) ≤ exp(x^30) (card_stdClasses_le_exp, principalLevel_le_chosenLevel).
- L10.3 (220-222) calc: Σ ≤ log #StdClasses (L2).
- L10.4 (223) ≤ x^30 (log_le_iff_le_exp).

## L11 sum_clearingBound_add_padicValNat_le (232-255)
- L11.1 (239-247) calc =: beş toplama ayrışma: localDefect + (1+2t)·twistError + denominatorError + v_l(chosenGroupOrder) + v_l(#StdClasses) (push_cast clearingBound, ring).
- L11.2 (248-254) ≤ 4·10⁶e^180 f(m/k)b logB + (1+2t)x^999 + x^4000 + log chosenGroupOrder + x^30 (L6, L8, L9, L2, L10).
- L11.3 (255) ≤ denominatorBudget (le_of_hasLogBound).

## L12 isRepOfType_one (265-286)
- L12.1 (270-275) have h_loc: her A için önemsiz temsil sonlu tip, sıçrama {0}, X-1 öldürür (localConditions_char_of_finite_image_inertia).
- L12.2 (276) choose h_finite h_jumps h_kills.
- L12.3 (277-283) refine yapı: continuous_one; nondeg (simp, iz); trace_conj (simp); local_conditions (h_finite, h_jumps, isGoodAt_iff); labelled ?_.
- L12.4 (285) rw [← C_1, aroots_X_sub_C] — X-1'in tek kökü 1.
- L12.5 (286) simpa using h_kills.

## L13 exists_isMainSummand_mainPair (297-313)
- L13.1 (301) obtain ⟨⟨q,j⟩,hq⟩ := p.
- L13.2 (303-304) refine exists_isMainSummand_of_isRepOfType … (isLiftSetting_mainPair 1 hq) … (isRepOfType_one _) — T = 1; kalan: ağırlık koşulu.
- L13.3 (306-307) obtain h_card: card RankOneIndex z = 2z, 2 ≤ z (hasLiftRank).
- L13.4 (308-309) have h_weight: negWeight v - z + 2z/2 = negWeight v (grind).
- L13.5 (310) have h_shift: (1-(2z-1))/2 = 1-z (omega).
- L13.6 (311) have h_jump: cebirsel özdeşlik (ring).
- L13.7 (312-313) simpa … using isMainSummandWeights_mainPair hq.

## L14 range_goodLift_le_span_hasLiftHeckePolynomial (326-354)
- L14.1 (340) refine D.range_goodLift_le fun q y hy c hc hy_c ↦ ? — lift uzayı iyi özformların lift'lerince gerilir.
- L14.2 (341-342) y = 0 durumu: simp.
- L14.3 (344) let jmax := ⟨m, …⟩.
- L14.4 (345-346) have hq: q özsistemi W_m üzerinde de iyi formda görünür (goodForms_inf_eigenPart_eq_bot_of_eq_bot, karşıolumlu).
- L14.5 (347) obtain hy_good, hy_eigen.
- L14.6 (348) have h_range: singleLift y ∈ range.
- L14.7 (349-351) have h_lifts: singleLift y'nin Hecke polinomu q'nun lift'ininki (hasLiftHeckePolynomial_singleLift).
- L14.8 (352-354) exact subset_span ⟨…, c, hy_c, isLiftSetting_descentPair, range_tupleIdem_le, q, hq, h_lifts⟩.

## L15 exists_mFoldTwist_selmerLengthLe_inv_ratio_le (377-403)
- L15.1 (393) let r i := SummandCoordIndex … (A ⊕ B üzerinde indeks tipi).
- L15.2 (394-396) let S: inl a ↦ R a, inr b ↦ R₁ b.
- L15.3 (397-398) have hS: hepsi IsMainSummandLike (Sum.forall).
- L15.4 (399) obtain ⟨τ,hτ⟩ := exists_mFoldTwist_hasDivisibleSelmerLengthLe D ℓ ι hS — bükme teoremi.
- L15.5 (400) refine ⟨τ, fun j ↦ ?_⟩.
- L15.6 (401) obtain ⟨h_aux, h_divisible, h_ratio⟩ := hτ j.
- L15.7 (402-403) exact: aux, inl/inr Selmer, oran: norm_inv_le_exp_of_ellVal_le.

## L16 denominatorLe_range_goodLift (415-434)
- L16.1 (426-428) have h_char: u1Char(ϑ,j) = u1Char(1,j)·ϑ.toAutChar (simp).
- L16.2 (429-430) refine denominatorLe_clearingBound ι ϑ h_aux ((L14).trans (span_mono ?_)).
- L16.3 (431) rintro y ⟨h_mem, h_labels, q, hq, h_lifts⟩.
- L16.4 (432) obtain ⟨R, hR, h_selmer⟩ := h_summand q hq.
- L16.5 (434) exact ⟨…, R, descentPair 1 j, hR, h_char, h_selmer⟩ — y bir lift üreteci.

## L17 denominatorLe_span_trivialLift (444-464)
- L17.1 (455-457) have h_char (ϑ ile 1 arasında u1Char bağıntısı).
- L17.2 (458) refine denominatorLe_clearingBound … (span_mono (singleton_subset_iff ?_)).
- L17.3 (460-462) refine ⟨mem_span_singleton_self, ⟨X-1 etiketleri, ?_, isLiftSetting_mainPair ϑ hp, le_rfl⟩, 1, hasLiftHeckePolynomial_trivialLift, R, _, hR, h_char, h_selmer⟩.
- L17.4 (464) convert trivialLift_mem_range_typeProjection ϑ hp (DecidableEq farkı).

## L18 exists_mFoldTwist_hasDenominatorsLe (475-512)
- L18.1 (485-486) let systems: W_m üzerindeki iyi özsistemler kümesi.
- L18.2 (487) have Finite systems.
- L18.3 (488-490) have h_summands: her (j, q) için ana toplanan T (exists_isMainSummand_descentPair).
- L18.4 (491) choose R hR.
- L18.5 (492) choose R₁ hR₁ — her ana çift için (L13).
- L18.6 (493-494) obtain ⟨τ,hτ⟩ := L15 (R, R₁ ile).
- L18.7 (496) choose h_aux h_selmer h_selmer₁ h_ratio.
- L18.8 (497-499) have h_coprime: ℓ ⊥ normQ (j=1'de h_aux, coprime_prod_q_of_isAuxiliary).
- L18.9 (500-503) have h_lifts j: DenominatorLe (L16).
- L18.10 (504-506) have h_free: classAut … = ⊥ (classAut_eq_bot_of_le_chosenLevel).
- L18.11 (507) refine ⟨τ, h_coprime, h_ratio, fun j ↦ ⟨?_, fun p hp … ↦ ?_⟩⟩.
- L18.12 (508) lift'ler: (h_lifts j).clearsProjection (L1; β ≤ β + v_ℓ(#StdClasses)log ℓ).
- L18.13 (510-511) have h_line := L17 (ana çift).
- L18.14 (512) exact h_line.norm_inner_starProjection_le _ h_free hΞ hΞ'.

## L19 exists_isRegularFamily (517-535)
- L19.1 (519-526) have h_twist κ: L18 (ThePrime örneği kurularak).
- L19.2 (527) choose θ h_coprime h_ratio h_denominators.
- L19.3 (529-530) have h_error: Σ twistError·log l ≤ x₁ (L8 + le_of_hasLogBound).
- L19.4 (531-535) exact ⟨θ, {coprime; height_le: HeightLe.of_le h_error …; exists_denominator_bound: L11 + h_denominators}⟩.

Toplam: 19 lemma/teorem, 102 adım.
