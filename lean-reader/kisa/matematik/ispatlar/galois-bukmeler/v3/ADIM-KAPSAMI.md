---
layout: evidence
title: "v3 ISPAT-METNI.md — adım kapsamı ölçümü"
lang: tr
---

# v3 ISPAT-METNI.md — adım kapsamı ölçümü

Kaynaklar: `LEAN-ADIMLARI.md` (102 adım), `v3/ISPAT-METNI.md`, `grh/src/New/Congruences/FitTwistsExist.lean` ve grep ile bulunan dış önermeler.
Etiketler: K = doğru, Ks = eksik/gevşek, Y = yok, H = yanlış.

## 1. Adım kapsamı (102 adım)

| Lemma | Adımlar | Not |
|---|---|---|
| L1 | L1.1–L1.6: K K K K K K | |
| L2 | L2.1–L2.4: K K K K | |
| L3 | L3.1–L3.3: K K K | |
| L4 | L4.1–L4.5: K K K K K | |
| L5 | L5.1–L5.5: K K K K K | |
| L6 | L6.1–L6.4: K K K K | |
| L7 | L7.1–L7.5: K K K K K | `N` (= cyclotomicConductor) gösterimde tanımlanmamış, L5'teki `N` ile çakışıyor; içerik doğru. |
| L8 | L8.1–L8.4: K K K K | |
| L9 | L9.1–L9.5: K K K K K | |
| L10 | L10.1–L10.4: K K K K | |
| L11 | L11.1–L11.3: K K K | |
| L12 | L12.1 K, L12.2 K, **L12.3 Ks**, L12.4 K, L12.5 K | L12.3: `nondeg` ve özellikle `trace_conj` alanları için verilen içerik gevşek ("simp ile"); diğer alanlar (continuous, local_conditions, labelled) doğru. |
| L13 | L13.1–L13.7: K K K K K K K | h_weight, h_shift, h_jump formülleri Lean ile birebir. |
| L14 | L14.1–L14.8: K ×8 | |
| L15 | L15.1–L15.7: K ×7 | |
| L16 | L16.1–L16.5: K ×5 | |
| L17 | L17.1–L17.4: K ×4 | |
| L18 | L18.1–L18.14: K ×14 | Çeviri L18.13–L18.14'ü tek adımda (13) birleştiriyor; L18.7 adım 7'de. Kayıp yok. |
| L19 | L19.1–L19.4: K ×4 | L19.4 çeviride adım 4–5'e bölünmüş. |

**Toplam: K 101, Ks 1, Y 0, H 0.**

## 2. [tahmin] etiketleri (12)

| Yer | Çevirinin tahmini | Lean'deki gerçek ara hedef | Sonuç |
|---|---|---|---|
| L1 adım 5 (60) | gcongr hedefi β ≤ β′'ye indirir | `rw [card_rowIndex]` sonrası `exp(−(dimZ·(r·β′))) ≤ exp(−(dimZ·(r·β)))`; gcongr bağlamdaki `hββ'` ile kapatır | uyuşuyor |
| L2 adım 2 (69–70) | T ⊆ T∪supp, terimler ≥ 0, grw yan koşulu | `grw [← T.subset_union_left]`: alt küme üzerinde toplam monotonluğu, negatif olmama yan hedefi | uyuşuyor |
| L5 adım 4 (121–127) | terim hedefi `10⁶(m/k)(b v_l(M)+v_l(N)) log l = …` | `mul_sum, ← sum_add_distrib, mul_sum` sonrası terim hedefi `defectBound·log l = 10⁶(m/k)·(b·(v_l(M)·log l)) + …` biçiminde (dağılmış); eşdeğer ama yazım farklı | kısmen |
| L5 adım 5 (128–130) | gcongr iki toplam sınırı bırakır | `exacts [sum_padicValNat_mul_log_le … le_rfl, … hN]` tam bu iki hedef | uyuşuyor |
| L12 adım 4 (279) | 1×1 matriste `tr(x·1)=0 ⇒ x=0` | `simp +contextual [IsTraceNondeg, Matrix.trace, ← Matrix.ext_iff]`; yön makul ama IsTraceNondeg tanımı okunmadan doğrulanamadı | kısmen |
| L12 adım 5 (280) | öz-dualite iz koşulu simp ile | yalnız `by simp`; çevirinin ifadesi bir ara hedef belirtmiyor | anlaşılamıyor |
| L12 adım 8 (285–286) | X−C 1'in kökleri {1}; hedef `h_kills A s` | `rw [← C_1, aroots_X_sub_C]; simpa using h_kills A s` | uyuşuyor |
| L13 adım 3 (304) | iz koşulu: sabit 1 dizisinin limiti tr 1 | `h_trace : ∀ g, Tendsto (ι(b x.place 1)) … (nhds (R g).trace)`, b = 1, R = 1 | uyuşuyor |
| L13 adım 8 (312–313) | `0 − ((1−rankDiff)/2 − ε·weight)` → `z−1−εc` | `hJ`: `J σ` haritası `u − ((card r − rankDiff)/2 − cmSign σ·O.weight)`; `isMainSummandWeights_mainPair` sıçramaları `{z−1−cmSign σ·negWeight}` | uyuşuyor |
| L14 adım 2 (341–342) | y = 0 ise lift 0 ∈ span | `obtain rfl | hy_ne …; · simp` | uyuşuyor |
| L18 adım 8 (497–499) | j=1'de IsAuxTwist + coprime_prod_q; powTwist 1'in Q'su τ ile tanımsal | `h_aux ⟨1,…⟩`'ün yardımcılık kısmı, `(coprime_prod_q_of_isAuxiliary _).left` doğrudan `τ.normQ` hedefini kapatır | uyuşuyor |
| L18 adım 13 (509–512) | Y.chosenLevel ↔ D.chosenLevel unifikasyonla | `norm_inner_starProjection_le` sonucu `exp(β + v_ℓ(#StdClasses Y.chosenLevel) log ℓ)`; hedef D.chosenLevel ile; `exact` kapatıyor | uyuşuyor |

**Toplam: uyuşuyor 9, kısmen 2, uyuşmuyor 0, anlaşılamıyor 1.**

## 3. Dış lemma tablosu (39 satır)

| # | Ad | Sonuç | Not |
|---|---|---|---|
| 1 | card_rowIndex | uyuşuyor | |
| 2 | Mathlib grubu | küçük fark | satır "…" ile kısaltılmış; posLog/prod_le_pow_card/card_Ioc içerikleri yazılmamış |
| 3 | k_add_t_add_one_le_halfGap | uyuşuyor | halfGap = r⁸ |
| 4 | crystallineLoss, defectBound | uyuşuyor | |
| 5 | localDefectBound | uyuşuyor | |
| 6 | Data.le_of_hasLogBound | uyuşuyor | |
| 7 | nat_le_of_hasLogBound | uyuşuyor | |
| 8 | oddClassBound, oddClassBound_le | uyuşuyor | |
| 9 | log_classNumber_le | uyuşuyor | |
| 10 | twistError | uyuşuyor | |
| 11 | denominatorError_eq_natCast | uyuşuyor | |
| 12 | IsNegligible.sum_mul_log_le | uyuşuyor | yapı alanı (FitTwists.lean:208 yapısı) |
| 13 | card_stdClasses_le_exp | küçük fark | hipotezler (principalLevel(π_Mπ_N) ≤ K, #n ≤ n_m) satırda yok |
| 14 | principalLevel_le_chosenLevel | uyuşuyor | |
| 15 | clearingBound | uyuşuyor | |
| 16 | localConditions_char_of_finite_image_inertia | uyuşuyor | |
| 17 | isGoodAt_iff | küçük fark | çeviri "bulunamadı" diyor; Lean'de var: Lib/PadicHodge/Characters.lean:255, `IsGoodAt r A ↔ IsFiniteTypeAt r A ∧ ∀ s ∈ atalet, PolyKillsAt r A s (X−1)`; satırın "yerel iyi davranış" içeriği yanlış değil ama boş |
| 18 | aroots_X_sub_C | uyuşuyor | |
| 19 | exists_isMainSummand_of_isRepOfType | uyuşuyor | lift ortamı hipotezi satırda yok (önemsiz) |
| 20 | isLiftSetting_mainPair | uyuşuyor | |
| 21 | isMainSummandWeights_mainPair | uyuşuyor | |
| 22 | range_goodLift_le | uyuşuyor | |
| 23 | goodForms_inf_eigenPart_eq_bot_of_eq_bot | uyuşuyor | Lean genel V, V′ (boşluk koşullu) |
| 24 | hasLiftHeckePolynomial_singleLift | uyuşuyor | |
| 25 | isLiftSetting_descentPair | uyuşuyor | |
| 26 | range_tupleIdem_le | uyuşuyor | |
| 27 | exists_mFoldTwist_hasDivisibleSelmerLengthLe | uyuşuyor | |
| 28 | norm_inv_le_exp_of_ellVal_le | uyuşuyor | exp(c log ℓ) = ℓ^c |
| 29 | toAutChar_one_and_toTwist_one_and_Q_one | küçük fark | `(1 : MFoldTwist).toTwist = 1` bileşeni yazılmamış |
| 30 | denominatorLe_clearingBound | uyuşuyor | |
| 31 | IsLiftGenerator | uyuşuyor | |
| 32 | LValueData.hasLiftHeckePolynomial_trivialLift | uyuşuyor | |
| 33 | trivialLift_mem_range_typeProjection | uyuşuyor | |
| 34 | finite_setOf_inf_eigenPart_ne_bot | uyuşuyor | |
| 35 | exists_isMainSummand_descentPair | uyuşuyor | |
| 36 | coprime_prod_q_of_isAuxiliary | küçük fark | Lean ayrıca `(M N) ⊥ N(Q)` verir |
| 37 | classAut_eq_bot_of_le_chosenLevel | küçük fark | hipotezler (K ≤ chosenLevel, #n ≤ 2 n_m) yazılmamış |
| 38 | DenominatorLe.norm_inner_starProjection_le | uyuşuyor | |
| 39 | HeightLe.of_le | uyuşuyor | |

**Toplam: uyuşuyor 33, küçük fark 6, uyuşmuyor 0, bulunamadı 0.**

## 4. Bütünsel özet iddiaları (5)

| # | İddia | Sonuç | Gerekçe |
|---|---|---|---|
| 1 | Ana toplananlar: rank-r çağrılan lemmada, rank-1 trivial temsilden; bu dosyada yerel koşullar ve sıçrama aritmetiği | doğru | 270–275, 306–313, 488–490 |
| 2 | Lift uzayı ϑ'dan bağımsız sonlu çok özsistemle gerilir; sonluluk 487 | doğru | 326–354, 485–487 |
| 3 | Bükme teoremi çağrılan lemmada; dosya iki aileyi birleştirir | doğru | 393–403 |
| 4 | Selmer ⇒ payda ≤ ℓ^{β_ℓ}; dosya lift üreteci koşulunu doğrular ve iç çarpıma çevirir | kısmen | sınır aslında boyut ve rank başına (`exp(−dimZ·r·β_ℓ log ℓ)`); kısaltma kesin değil, geri kalanı doğru |
| 5 | Asallar üzerinden toplama "bu dosyada tam" | kısmen | parçalara ayırma ve lemma zinciri burada; son büyüklük karşılaştırmaları (`x⁹⁹⁹ ≤ x₁`, beş terim ≤ bütçe) `le_of_hasLogBound` örnek mekanizmasında — çevirinin kendi "açıklayamadığım" bölümüyle de çelişiyor |

**Toplam: doğru 3, kısmen 2, yanlış 0, doğrulanamaz 0.**

## 5. Tanım formülleri (13)

| Tanım | Sonuç |
|---|---|
| crystallineLoss | doğru |
| defectBound | doğru |
| localDefectBound | doğru |
| twistError | doğru |
| denominatorError | doğru (Lean'de ℝ≥0∞ tanımı; doğal sayı biçimi `denominatorError_eq_natCast` ile) |
| clearingBound | doğru |
| denominatorBudget / errorUnit (f·a·logB³, a = x·b) | doğru |
| IsNegligible | doğru |
| ClearsProjection | doğru |
| HasDenominatorsLe | doğru |
| HasSmallRatios | doğru |
| IsRegularFamily (IsDenominatorBound ile) | doğru |
| HeightLe | doğru |

**Toplam: doğru 13, kısmen 0, yanlış 0.**
