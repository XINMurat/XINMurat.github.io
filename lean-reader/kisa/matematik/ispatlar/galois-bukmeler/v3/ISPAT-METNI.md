---
layout: evidence
title: "`New/Congruences/FitTwistsExist.lean`: ispat gövdelerinin matematik dilinde açılımı"
lang: tr
---

# `New/Congruences/FitTwistsExist.lean`: ispat gövdelerinin matematik dilinde açılımı

Kaynak: `grh-lean/grh/src/New/Congruences/FitTwistsExist.lean` (535 satır, 19 lemma/teorem).
Dış adlar `BAGLAM-PAKETI.md`'den alındı; pakette olmayanlar (`HeightLe.of_le`, `IsNegligible.sum_mul_log_le`, `IsLiftGenerator`, `HasLiftRank`, `errorUnit`, `ClearsProjection`/`HasDenominatorsLe`/`IsRegularFamily` alanları, `clearingBound`/`twistError`/`defectBound`/`crystallineLoss` gövdeleri) depoda grep ile bulundu. Dış lemmaların ispat gövdeleri okunmadı.

Etiketler: "kaynak" = ara hedef Lean metninde (calc satırı, `have` tipi, imza) yazılı; "tahmin" = otomatik taktiğin (simp, gcongr, simpa, omega, positivity, unifikasyon) kapattığı ara hedef kaynakta yazmıyor, benim çıkarımım.

Gösterim: `D` veri; `r = D.r`, `t = D.t = 5r`, `m = D.m`, `k = D.k` (= r+1−m), `f = D.f` (E'nin sonsuz yer sayısı), `b = D.natB` (doğal sayı ağırlığı), `h = D.halfGap = r⁸`, `M = D.M = p₀p₁`, `G = D.chosenGroupOrder`, `x = D.x = e^{logX}`, `x₁ = D.x₁`, `v_l` = l-adik değerleme, `T` sonlu asal kümesi.

---

## Bu dosyada açılan tanımların formülleri

- `crystallineLoss h b l = v_l((2b)! · Π^{h³})`, `Π = ∏_{max(b−30h³,0) < k ≤ b+30h³} k` (LocalLoss/Basic.lean:118).
- `defectBound D l = 10⁶ · (m/k) · (b·v_l(M) + crystallineLoss(h,b,l))` (LocalLoss/Basic.lean:125).
- `localDefectBound D l = 4f · defectBound D l` (TraceRelations.lean:99).
- `twistError l D = e'_l = (4f+3)·r·v_l(G) + (1/2)^l` (SelmerHypotheses.lean:307).
- `denominatorError D l = t·v_l(oddClassBound) + 8ft·v_l(G) + 2·v_l(G) + ((4t+1)h²² + h)·v_l(G)` (doğal sayı; `denominatorError_eq_natCast`, TraceRelations.lean:113).
- `clearingBound D l = β_l = localDefectBound + (1+2t)·twistError + denominatorError + v_l(G)` (TraceRelations.lean:128).
- `denominatorBudget = errorUnit/(m k)`, `errorUnit = f · a · (log b)³`, `a = x·b` (FitTwists.lean:153; AdmissibleData.lean:255).
- `IsNegligible C e`: ∀l, `e l ≥ 0`, ve her sonlu asal kümesi T için `Σ_{l∈T} e_l log l ≤ x^C` (FitTwists.lean:208).
- `ClearsProjection ι ϑ j β`: Z = range(goodLift ϑ j) üzerinde bir Λ vardır ki `exp(−dim Z · r · β) ≤ ‖ι det Λ‖` ve sahte liftlere dik her ι-integral y için `Λ(pr_Z y)` ι-integral (FitTwists.lean:164).
- `HasDenominatorsLe ι ϑ j β`: `ClearsProjection ι ϑ j β` ve her ana çift p (j için) ile her iki test formu Ξ, Ξ′ için `‖ι⟨pr_φ Ξ, pr_φ Ξ′⟩‖ ≤ e^β`, φ = trivialLift (FitTwists.lean:180).
- `HasSmallRatios θ`: ∀κ=(ℓ,ι), `gcd(ℓ, N(Q(θκ))) = 1`; her j, dallanmış p, s=±1 için `κ ↦ (p.ratio(θκ^j, s))⁻¹` ailesinin yüksekliği ≤ x₁ (FitTwists.lean:218).
- `IsRegularFamily θ` = `HasSmallRatios θ` + her j için γ: ℕ→ℝ ile `Σ_T γ_ℓ ≤ denominatorBudget` ve ∀κ, `HasDenominatorsLe κ.2 (θκ)^j j γ_{κ.1}` (FitTwists.lean:197, 229).
- `HeightLe c y`: H≠0, α, h_l ≥ 0 ile ∀σ `|σH| ≤ e^α`, ∀ι `‖ι(H y_ι)‖ ≤ l^{h_l}`, `α + Σ_T h_l log l ≤ c` (Heights.lean:41).

---

## 1. `New.Selmer.DenominatorLe.clearsProjection` (51–61)

**Fikir.** `DenominatorLe` (TestedForms.lean:413) bir Λ verir; determinant alt sınırı `#RowIndex · β` ile yazılıdır. `#RowIndex = r` ve β ≤ β′ olduğundan aynı Λ, daha zayıf olan `ClearsProjection … β′` tanıklığıdır. Zincirde: `exists_mFoldTwist_hasDenominatorsLe`'nin birinci bileşenini (508) DenominatorLe'den ClearsProjection'a çevirir.

1. (55) `DenominatorLe`'yi aç: Λ ∈ End(Z), `h_det: exp(−dim Z·(#RowIndex·β)) ≤ ‖ι det Λ‖`, `h_int`: integral + dik y için Λ(pr y) integral (ve eşleşme koşulu). **[kaynak]**
2. (56) Tanık Λ; integral koşulu `h_int`'in ilk bileşeni (eşleşme koşulu atılır). **[kaynak]**
3. (57–58) calc: `exp(−dim Z·(r β′)) ≤ exp(−dim Z·(#RowIndex·β))`. **[kaynak]**
4. (59) `#RowIndex = r` (`card_rowIndex`). **[kaynak]**
5. (60) `gcongr`: exp monoton; hedef `dim Z · r · β ≤ dim Z · r · β′`'ye, oradan `β ≤ β′`'ye (dim Z, r ≥ 0) indirgenir. **[tahmin]**
6. (61) `≤ ‖ι det Λ‖` = `h_det`. **[kaynak]**

## 2. `New.Selmer.sum_padicValNat_mul_log_le` (65–76)

**Fikir.** a ≤ b doğal sayılar için `Σ_{l∈T} v_l(a) log l ≤ log a ≤ log b` (aritmetiğin temel teoremi). Dosyadaki tüm "ihmal edilebilirlik" hesaplarının çekirdeği.

1. (67–68) `v_l(a) = a.factorization(l)` (l asal). **[kaynak]**
2. (69–70) T'den T ∪ supp(a)'ya genişlet; eklenen terimler `factorization·log l ≥ 0` olduğundan toplam büyür (negatif olmama yan koşulu `grw` tarafından kapanır). **[tahmin]**
3. (71–73) `Σ_{l∈T∪supp} a.factorization(l)·log l = log a` (`log_nat_eq_sum_factorization`, destek dışı terimler sıfır; `by simp`: l için 0·log l = 0). **[kaynak]**
4. (74–76) `log a ≤ log b`: `log⁺` ile yazılıp (a=0 durumunda Lean'de log 0 = 0) `posLog` monotonluğu, `0 ≤ a ≤ b`. **[kaynak]**

## 3. `New.Selmer.sum_half_pow_mul_log_le` (78–84)

**Fikir.** `Σ_T 2^{−l} log l ≤ 2`; twistError'daki `(1/2)^l` teriminin toplamı.

1. (80–81) `log l ≤ l` ⇒ `2^{−l} log l ≤ l·2^{−l}`. **[kaynak]**
2. (82–83) Negatif olmayan terimlerin sonlu toplamı ≤ seri toplamı `Σ n xⁿ = x/(1−x)²`, x = 1/2 (`hasSum_coe_mul_geometric_of_norm_lt_one`). **[kaynak]**
3. (84) `(1/2)/(1/2)² = 2`. **[kaynak]**

## 4. `New.Selmer.prod_Ioc_natB_le_pow` (90–100)

**Fikir.** `Π = ∏_{(b−30h³, b+30h³]} k ≤ (b+30h³)^{60h³}`: en çok 60h³ çarpan, her biri ≤ üst uç.

1. (93) `h > 0` (`k+t+1 ≤ halfGap`). **[kaynak]**
2. (94) `hCube := h³`. **[kaynak]**
3. (95–97) `#(Ioc) = (b+30h³) − (b−30h³) ≤ 60h³` (kesik çıkarma; omega). **[kaynak]**
4. (98–99) `Π ≤ (b+30h³)^{#Ioc}` (her k ≤ b+30h³). **[kaynak]**
5. (100) Üs monotonluğu (taban > 0). **[kaynak]**

## 5. `New.Selmer.sum_defectBound_mul_log_le` (109–130)

**Fikir.** `Σ_T defectBound·log l ≤ 10⁶(m/k)(b log M + log((2b)!·((b+30h³)^{60h³})^{h³}))`: defectBound iki değerlemenin doğrusal birleşimi; her biri lemma 2 ile log'a sınırlanır.

1. (116) `hCube := h³`.  **[kaynak]**
2. (117–118) `N := (2b)! · Π^{h³}` (böylece crystallineLoss = v_l(N)). **[kaynak]**
3. (119–120) `N ≤ (2b)!·((b+30h³)^{60h³})^{h³}` (lemma 4 + kuvvet monotonluğu). **[kaynak]**
4. (121–127) Eşitlik `Σ defectBound·log l = 10⁶(m/k)(b·Σ v_l(M) log l + Σ v_l(N) log l)`; terim düzeyinde tanımlar açılıp `ring`. Terim başına ara hedef `10⁶(m/k)(b v_l(M)+v_l(N)) log l = …` kaynakta yazmıyor. **[tahmin]**
5. (128–130) `gcongr` iki alt hedef bırakır: `Σ v_l(M) log l ≤ log M` (lemma 2, a=b=M) ve `Σ v_l(N) log l ≤ log(üst sınır)` (lemma 2 + adım 3); katsayıların (10⁶, m/k, b) negatif olmaması gcongr içinde. **[tahmin]**

## 6. `New.Selmer.sum_localDefectBound_mul_log_le` (137–151)

**Fikir.** Yerel kayıp toplamı `≤ 4·10⁶·e¹⁸⁰·f·(m/k)·b·log b` (b = e^{logB} gerçel). Köşeli parantezin `e¹⁸⁰ b log b` ile sınırı büyüklük lemmasından.

1. (141–145) `h_bracket: b log M + log((2b)!·…) ≤ e¹⁸⁰·b·logB` — `D.le_of_hasLogBound` (çağrılan lemmada; mekanizma burada yok). **[kaynak]**
2. (146–148) `Σ loc·log l = 4f·Σ defectBound·log l` (tanım açma). **[kaynak]**
3. (149–150) Lemma 5 ve h_bracket ile yerine koy. **[kaynak]**
4. (151) `ring`. **[kaynak]**

## 7. `New.Selmer.isNegligible_padicValNat_oddClassBound` (158–171)

**Fikir.** `l ↦ v_l(oddClassBound)` üs 2000 ile ihmal edilebilir: `oddClassBound ≤ 2^{4(N+t+3)^{27}}·h_E`, `log h_E ≤ x³⁰`.

1. (160) Negatif olmama (doğal sayı); keyfi T. **[kaynak]**
2. (161–163) `Σ ≤ log(2^{4(N+t+3)^{27}} h_E)` (lemma 2 + `oddClassBound_le`). **[kaynak]**
3. (164–168) `= 4(N+t+3)^{27} log 2 + log h_E` (`log_mul`, `log_pow`, h_E ≠ 0). **[kaynak]**
4. (169–170) `≤ … + x³⁰` (`log_classNumber_le`). **[kaynak]**
5. (171) `≤ x²⁰⁰⁰` (`le_of_hasLogBound`, çağrılan lemmada). **[kaynak]**

## 8. `New.Selmer.isNegligible_twistError` (176–185)

**Fikir.** `e'_l` üs 999 ile ihmal edilebilir.

1. (178) Negatif olmama (NNReal). **[kaynak]**
2. (179–182) `Σ e'_l log l = (4f+3) r Σ v_l(G) log l + Σ 2^{−l} log l`. **[kaynak]**
3. (183–184) `≤ (4f+3) r log G + 2` (lemma 2, lemma 3). **[kaynak]**
4. (185) `≤ x⁹⁹⁹` (`le_of_hasLogBound`). **[kaynak]**

## 9. `New.Selmer.isNegligible_denominatorError` (192–208)

**Fikir.** `denominatorError` = t·v_l(oddClassBound) + c·v_l(G), c = 8ft+2+((4t+1)h²²+h); üs 4000 ile ihmal edilebilir.

1. (194) Negatif olmama (`toReal ≥ 0`). **[kaynak]**
2. (196) `c := 8ft + 2 + ((4t+1)h²² + h)`. **[kaynak]**
3. (197–204) `Σ e_l log l = t·Σ v_l(oddClassBound) log l + c·Σ v_l(G) log l` (`denominatorError_eq_natCast`, ring). **[kaynak]**
4. (205–207) `≤ t x²⁰⁰⁰ + c log G` (lemma 7, lemma 2). **[kaynak]**
5. (208) `≤ x⁴⁰⁰⁰` (`le_of_hasLogBound`). **[kaynak]**

## 10. `New.Selmer.isNegligible_padicValNat_card_stdClasses` (213–223)

**Fikir.** `h = #(U(1) sınıfları, seviye chosenLevel) ≤ exp(x³⁰)`, dolayısıyla `Σ v_l(h) log l ≤ log h ≤ x³⁰`.

1. (216) Negatif olmama. **[kaynak]**
2. (217–219) `#StdClasses ≤ exp(x³⁰)`: `card_stdClasses_le_exp`, çünkü `principalLevel(π_M π_N) ≤ chosenLevel` (π_M | π_Mπ_N) ve `#Unit = 1 ≤ n_m`. **[kaynak]**
3. (220–222) `Σ ≤ log #StdClasses` (lemma 2). **[kaynak]**
4. (223) `log # ≤ x³⁰ ⇔ # ≤ exp(x³⁰)`, # > 0. **[kaynak]**

## 11. `New.Selmer.sum_clearingBound_add_padicValNat_le` (232–255)

**Fikir.** `Σ_T (β_l + v_l(#StdClasses)) log l ≤ denominatorBudget`. β_l'yi bileşenlerine ayırır, her parçayı önceki lemmalarla sınırlar, toplamı bütçeye yerleştirir.

1. (239–247) `Σ = Σ loc·log + (1+2t) Σ e'·log + Σ e·log + Σ v(G)·log + Σ v(#)·log` (clearingBound açılımı; ring). **[kaynak]**
2. (248–254) `≤ 4·10⁶e¹⁸⁰ f(m/k) b logB + (1+2t)x⁹⁹⁹ + x⁴⁰⁰⁰ + log G + x³⁰` (lemma 6, 8, 9, 2, 10). **[kaynak]**
3. (255) `≤ denominatorBudget` (`le_of_hasLogBound`; büyüklük karşılaştırması çağrılan lemmada). **[kaynak]**

## 12. `New.Selmer.isRepOfType_one` (265–286)

**Fikir.** Rank-1 trivial ℓ-adik temsil, W rank-1 (Unit) olan her iniş çifti için, etiketler X−1, sıçramalar {0}, seviye ∅ ile `IsRepOfType`'tır. Ana çiftlerin ana toplananı bu temsilden gelir (lemma 13).

1. (270–275) Her A için: sonlu tip, sıçrama {0}, `X−1` her s'yi öldürür — `localConditions_char_of_finite_image_inertia`, μ = 1 sürekli ve ataletteki görüntüsü sonlu (`by simp`). **[kaynak]**
2. (276) `choose` ile üç fonksiyona ayır. **[kaynak]**
3. (278) Süreklilik: `continuous_one`. **[kaynak]**
4. (279) İz-nondejenerelik: r(g) = 1 ⇒ span = skalerler; `tr(x·1) = 0 ⇒ x = 0` (1×1 matris). **[tahmin]**
5. (280) Eşlenik öz-dualite iz koşulu trivial temsilde simp ile. **[tahmin]**
6. (281–282) Yerel koşullar: sonlu tip, sıçramalar, ve `isGoodAt_iff` ile iyi davranış. **[kaynak]**
7. (283) `labelled` alanı açık bırakılır: seçilmiş yerde atalet etiket köklerinden geçer. **[kaynak]**
8. (285–286) `X − 1 = X − C 1`'in kökleri {1}; hedef `h_kills A s`'ye indirgenir. **[tahmin]**

## 13. `New.Selmer.exists_isMainSummand_mainPair` (297–313)

**Fikir.** Her ana çift p=(ν,z) için trivial temsil, bükülmemiş U(1)→U(2z) lifti ve sabit özsistem 1 için bir ana toplanan T verir. Mekanizma `exists_isMainSummand_of_isRepOfType`'ta; burada yalnız ağırlık/sıçrama aritmetiği eşlenir.

1. (301) p = ((q,j), hq), `hq: q.IsMainPair j`. **[kaynak]**
2. (303–304) `exists_isMainSummand_of_isRepOfType` uygula: lift ortamı `isLiftSetting_mainPair 1 hq`, b = 1, J = {0}, R = 1, lemma 12; kalan: iz koşulu ve ağırlık koşulu. **[kaynak]**
3. (304, `by simp`) İz koşulu: `tr 1 = 1 = ι(1)` sabit dizi limiti. **[tahmin]**
4. (306–307) `#RankOneIndex z = 2z`, `2 ≤ z` (`hasLiftRank`). **[kaynak]**
5. (308–309) `c_v − z + 2z/2 = c_v` (tamsayı bölme; `le_negWeight` ile grind). **[kaynak]**
6. (310) `(1 − (2z−1))/2 = 1 − z` (omega). **[kaynak]**
7. (311) `0 − (1 − z − s·(−c)) = z − 1 − s·c` (ring). **[kaynak]**
8. (312–313) Kaydırılmış sıçrama `0 − ((1 − rankDiff)/2 − ε·weight)`, bu eşitliklerle `z − 1 − ε c`'ye döner; `isMainSummandWeights_mainPair hq` ile kapanır (rankDiff = 2z − 1, weight = −c ilişkisinin tam biçimi kaynakta yazmıyor). **[tahmin]**

## 14. `New.Selmer.range_goodLift_le_span_hasLiftHeckePolynomial` (326–354)

**Fikir.** Lift uzayı Z_j = range(goodLift ϑ j), (i) bir iyi etiket ailesinin tip-izdüşümü görüntüsünde, (ii) W_m'de görülen bir Hecke özsisteminin lift Hecke polinomuna sahip formlarca gerilir. Özsistemler ϑ'dan bağımsızdır; sonlu çoklukta ana toplanan seçimine bu izin verir.

1. (340) `range_goodLift_le`: her q, iyi özform y ∈ W_j, iyi aile c ve `singleLift y ∈ range(tupleIdem c)` için `singleLift y`'nin span'da olduğunu göstermek yeter. **[kaynak]**
2. (341–342) y = 0 ise lift 0 ∈ span. **[tahmin]**
3. (344) `jmax = m ∈ [1,m]` (1 ≤ m, `nat_le_of_hasLogBound`). **[kaynak]**
4. (345–346) q W_m'nin iyi formlarında görülür: aksi halde `goodForms_inf_eigenPart_eq_bot_of_eq_bot` ile W_j'de de yok, y = 0 çelişkisi. **[kaynak]**
5. (347) y ∈ goodForms(W_j) ∧ y ∈ eigenPart(W_j, q). **[kaynak]**
6. (348) `singleLift y ∈ Z_j`. **[kaynak]**
7. (349–351) Lift, q'nun lift Hecke polinomuna sahip (`hasLiftHeckePolynomial_singleLift`). **[kaynak]**
8. (352–354) Gerici kümesine ait: c, `isLiftSetting_descentPair`, `range_tupleIdem_le` (range(tupleIdem c) ⊆ range(e₀)), q, hq. **[kaynak]**

## 15. `New.Selmer.exists_mFoldTwist_selmerLengthLe_inv_ratio_le` (377–403)

**Fikir.** Bükme teoremini (rank-r ailesi R ve rank-1 ailesi R₁ için) tek aileye A ⊕ B üzerinden uygulayan sarmalayıcı; L-değeri oranının değerleme sınırını norm sınırına çevirir.

1. (393) İndeks: `r(inl a) = RowIndex`, `r(inr b) = Unit` (`SummandCoordIndex`, `getRight?.map 0`). **[kaynak]**
2. (394–396) `S(inl a) = R a`, `S(inr b) = R₁ b`. **[kaynak]**
3. (397–398) Her S i `IsMainSummandLike`. **[kaynak]**
4. (399) `exists_mFoldTwist_hasDivisibleSelmerLengthLe` ⇒ τ (bükme teoremi; mekanizma çağrılan lemmada). **[kaynak]**
5. (400) τ tanık, keyfi j. **[kaynak]**
6. (401) j için: IsAuxTwist, bölünebilir Selmer uzunluğu ≤ e'_ℓ, oran değerlemesi ≤ e'_ℓ. **[kaynak]**
7. (402–403) Birleştir; `v(ι ratio) ≤ e'` ⇒ `‖ι ratio⁻¹‖ ≤ exp(e' log ℓ) = ℓ^{e'}` (`norm_inv_le_exp_of_ellVal_le`). **[kaynak]**

## 16. `New.Selmer.denominatorLe_range_goodLift` (415–434)

**Fikir.** Yardımcı bükme ve her W_m-özsistemi için kısa Selmer'li ana toplanan varsa, Z_j'ye izdüşümün paydası `ℓ^{dim Z·r·β_ℓ}` ile temizlenir. Payda sınırının kendisi `denominatorLe_clearingBound`'da; burada Z'nin "lift üreteçleri" ile gerildiği doğrulanır.

1. (426–428) `μ_{ϑ,j} = μ_{1,j} · ϑ` (liftChar = untwisted·ϑ, trivial bükmenin karakteri 1). **[kaynak]**
2. (429–430) `denominatorLe_clearingBound` uygula; lemma 14 ve `span_mono` ile hedef: lemma 14'ün kümesindeki her y bir `IsLiftGenerator`. **[kaynak]**
3. (431) y: Z'de, tip/lift ortamı koşulları, q, hq, Hecke polinomu. **[kaynak]**
4. (432) `h_summand q hq` ⇒ R, IsMainSummand, Selmer sınırı. **[kaynak]**
5. (434) IsLiftGenerator tanığı: V = descentPair(1, j), hR, h_char, Selmer. **[kaynak]**

## 17. `New.Selmer.denominatorLe_span_trivialLift` (444–464)

**Fikir.** Ana çiftin U(1)→U(2z) liftinin doğrusu ℂ·φ için aynı mekanizma, β_ℓ ile (r = Unit, dim = 1).

1. (455–457) `μ(lValueData ϑ) = μ(lValueData 1)·ϑ`. **[kaynak]**
2. (458) `denominatorLe_clearingBound` uygula; tek eleman kümesi için φ'nin lift üreteci olması yeter. **[kaynak]**
3. (460–462) φ ∈ ℂφ; etiketler X−1, `isLiftSetting_mainPair`, E = tupleIdem kendisi (le_rfl); özsistem 1 (`hasLiftHeckePolynomial_trivialLift`); R, hR, h_char, Selmer. **[kaynak]**
4. (464) `φ ∈ range typeProjection` (`trivialLift_mem_range_typeProjection`; DecidableEq örnekleri yalnız önermesel eşit olduğu için `convert`). **[kaynak]**

## 18. `New.Selmer.exists_mFoldTwist_hasDenominatorsLe` (475–512)

**Fikir.** Tek asal ℓ ve ι için: sonlu çok ana toplanan topla (j × W_m-özsistemi ve ana çiftler), bükme teoremi tek τ verir; τ^j için oranlar küçük, payda sınırları β_ℓ log ℓ (+ sınıf sayısı ℓ-parçası).

1. (485–486) `systems = {q : goodForms(W_m) ∩ eigenPart q ≠ 0}`. **[kaynak]**
2. (487) Sonlu (`finite_setOf_inf_eigenPart_ne_bot`). **[kaynak]**
3. (488–490) Her (j,q) için ana toplanan T (`exists_isMainSummand_descentPair`). **[kaynak]**
4. (491) R seçimi. **[kaynak]**
5. (492) R₁: her ana çift için (lemma 13). **[kaynak]**
6. (493–494) Lemma 15, A = LiftIndex × systems, B = ana çiftler; `IsMainSummandLike` = `hR.left`. **[kaynak]**
7. (496) j'ye göre dört bileşen. **[kaynak]**
8. (497–499) `gcd(ℓ, N(Q)) = 1`: j = 1'de IsAuxTwist'in yardımcılık kısmı + `coprime_prod_q_of_isAuxiliary`; τ^1'in Q'su τ'nunkiyle aynı (tanımsal) olmalı. **[tahmin]**
9. (500–503) Her j: `DenominatorLe` Z_j için (lemma 16). **[kaynak]**
10. (504–506) U(1)'in chosenLevel'daki dengeleyicileri trivial (`classAut_eq_bot_of_le_chosenLevel`). **[kaynak]**
11. (507) HasDenominatorsLe yapısı: τ, coprime, oran, iki alan. **[kaynak]**
12. (508) ClearsProjection: lemma 1, `β ≤ β + v_ℓ(#)·log ℓ` (positivity). **[kaynak]**
13. (509–512) Ana çift: lemma 17 + `norm_inner_starProjection_le` ⇒ `‖ι⟨…⟩‖ ≤ exp(β + v_ℓ(#StdClasses(Y.chosenLevel)) log ℓ)`; Y.chosenLevel'ın D.chosenLevel ile eşleşmesi unifikasyonla. **[tahmin]**

## 19. `New.exists_isRegularFamily` (517–535)

**Fikir.** Ana sonuç: her κ = (ℓ, ι) için lemma 18'in τ'su seçilir; ℓ üzerinden toplanan sınırlar yükseklik ≤ x₁ ve payda bütçesini verir.

1. (519–526) Her κ için lemma 18 (`ThePrime` örneği kurularak). **[kaynak]**
2. (527) θ, coprime, oran, payda fonksiyonları seçilir. **[kaynak]**
3. (529–530) `Σ_T e'_l log l ≤ x₁` (lemma 8 + `x⁹⁹⁹ ≤ x₁`). **[kaynak]**
4. (531–533) coprime; `height_le`: `HeightLe.of_le`, e_l = e'_l log l, norm sınırı h_ratio. **[kaynak]**
5. (534–535) γ_l = β_l log l + v_l(#) log l; toplam lemma 11, sınırlar h_denominators. **[kaynak]**

---

## Dış lemmalar ve tanımlar tablosu

| Ad | Dosya:satır | Matematik karşılığı | Kullanım |
|---|---|---|---|
| `card_rowIndex` | UpperBound/Objects/LabelsAndIndexTypes.lean:275 | #RowIndex = r | L1 |
| `log_nat_eq_sum_factorization`, `Finsupp.sum_of_support_subset`, `posLog_le_posLog`, `hasSum_coe_mul_geometric_of_norm_lt_one`, `prod_le_pow_card`, `Nat.card_Ioc` | Mathlib (bulunamadı depoda; standart) | log n = Σ v_p(n) log p; Σ n xⁿ = x/(1−x)²; … | L2–L4 |
| `k_add_t_add_one_le_halfGap` | Reduction/Data/Magnitudes.lean:605 | k+t+1 ≤ r⁸ | L4 |
| `crystallineLoss`, `defectBound` | LocalLoss/Basic.lean:118, 125 | yukarıdaki formüller | L5 |
| `localDefectBound` | TraceRelations.lean:99 | 4f·defect | L6 |
| `Data.le_of_hasLogBound` | Reduction/Data/Magnitudes.lean:405 | \|F\| ≤ e^l, e^{l'} ≤ G, l<l' ⇒ F ≤ G | L6,7,8,9,11,19 |
| `nat_le_of_hasLogBound` | Magnitudes.lean:411 | doğal sayı sürümü | L10,14,18 |
| `oddClassBound`, `oddClassBound_le` | TraceRelations.lean:74, 82 | ≤ 2^{4(N+t+3)^{27}} h_E | L7 |
| `log_classNumber_le` | Reduction/Data/Sizes.lean:161 | log h_E ≤ x³⁰ | L7 |
| `twistError` | SelmerHypotheses.lean:307 | (4f+3) r v_ℓ(G) + 2^{−ℓ} | L8 |
| `denominatorError_eq_natCast` | TraceRelations.lean:113 | açık doğal sayı formülü | L9 |
| `IsNegligible.sum_mul_log_le` | Determinant/Twist/FitTwists.lean:212 | Σ e_l log l ≤ x^C | L9,11,19 |
| `card_stdClasses_le_exp` | UpperBound/Size/Estimates.lean:303 | #Γ\G_f/K ≤ exp(x³⁰) | L10 |
| `principalLevel_le_chosenLevel` | UpperBound/Objects/LiftChains.lean:510 | π_M \| a ⇒ K(a) ⊆ chosenLevel | L10 |
| `clearingBound` | TraceRelations.lean:128 | β_ℓ | L11,16,17,18 |
| `localConditions_char_of_finite_image_inertia` | Lib/PadicHodge/Characters.lean:993 | sonlu atalet görüntülü karakter: sonlu tip, sıçrama 0, X−μ(s) öldürür | L12 |
| `isGoodAt_iff` | bulunamadı (grep yapılmadı/paket dışı) | yerel iyi davranış | L12 |
| `aroots_X_sub_C` | Mathlib | X − a'nın kökleri {a} | L12 |
| `exists_isMainSummand_of_isRepOfType` | GaloisRepresentations/RowsFromEigensystems.lean:391 | tip temsili + iz limiti + ağırlık koşulu ⇒ ana toplanan | L13 |
| `isLiftSetting_mainPair` | AttachedRepresentations.lean:123 | X−1 etiketli ana çift lift ortamı | L13,17 |
| `isMainSummandWeights_mainPair` | RowsFromEigensystems.lean:202 | sıçramalar z−1−εc koşulları sağlar | L13 |
| `range_goodLift_le` | Determinant/Chain/NormOfChain.lean:499 | Z_j, iyi özformların liftleriyle gerilir | L14 |
| `goodForms_inf_eigenPart_eq_bot_of_eq_bot` | Spanning/Multiplicities/EqualMultiplicities.lean:398 | W_m'de olmayan özsistem W_j'de de yok | L14 |
| `hasLiftHeckePolynomial_singleLift` | Determinant/Norms/AdjointThetaLift.lean:1030 | liftin Hecke polinomu = q-Pochhammer × rank-r polinom | L14 |
| `isLiftSetting_descentPair` | AttachedRepresentations.lean:81 | iyi aile ⇒ lift ortamı | L14 |
| `range_tupleIdem_le` | NormOfChain.lean:454 | range(tupleIdem c) ⊆ range(e₀) | L14 |
| `exists_mFoldTwist_hasDivisibleSelmerLengthLe` | Selmer/TwistingTheorem.lean:370 | bükme teoremi | L15 |
| `norm_inv_le_exp_of_ellVal_le` | TwistingTheorem.lean:55 | v(ιx) ≤ c ⇒ ‖ι x⁻¹‖ ≤ ℓ^c | L15 |
| `toAutChar_one_and_toTwist_one_and_Q_one` | Determinant/Twist/FitTwists.lean:69 | trivial bükme: karakter 1, Q = ∅ | L16,17 |
| `denominatorLe_clearingBound` | FirstOrder/DenominatorBound.lean:1321 | yardımcı bükme + lift üreteçleri ⇒ DenominatorLe(β_ℓ log ℓ) | L16,17 |
| `IsLiftGenerator` | DenominatorBound.lean:742 | Z'de, lift ortamı tipinde, kısa Selmer'li ana toplananlı özsistemi lifter | L16,17 |
| `LValueData.hasLiftHeckePolynomial_trivialLift` | OneLift/HeckeValues/CharacterLiftNorm.lean:215 | φ trivial sistemin liftidir | L17 |
| `trivialLift_mem_range_typeProjection` | AttachedRepresentations.lean:151 | φ ∈ range(e_{X−1}) | L17 |
| `finite_setOf_inf_eigenPart_ne_bot` | Spanning/Multiplicities/HeckeEigensystems.lean:438 | sonlu çok özsistem | L18 |
| `exists_isMainSummand_descentPair` | RowsFromEigensystems.lean:480 | W_m-özsistemi ⇒ ana toplanan | L18 |
| `coprime_prod_q_of_isAuxiliary` | Selmer/ClassSums.lean:390 | yardımcı Q ⇒ ℓ ∤ N(Q) | L18 |
| `classAut_eq_bot_of_le_chosenLevel` | UpperBound/Objects/LiftChains.lean:535 | dengeleyiciler trivial | L18 |
| `DenominatorLe.norm_inner_starProjection_le` | OneLift/HeckeValues/CentralAction.lean:324 | ‖ι⟨pr Ξ, pr Ξ′⟩‖ ≤ exp(β + v_ℓ(h_{U(1)}) log ℓ) | L18 |
| `HeightLe.of_le` | Reduction/Lattices/Heights.lean:125 | Σ e_l ≤ c ve ‖ι y‖ ≤ e^{e_l} ⇒ yükseklik ≤ c | L19 |

## Açıklayamadığım adımlar

- L12 adım 4–5 (279–280): `IsTraceNondeg` ve `trace_conj` alanlarını `simp`'in tam olarak hangi ara hedefe indirdiği (IsConjSelfDual tanımı okunmadı).
- L12 adım 6 (282): `isGoodAt_iff` önermesi aranmadı/bulunamadı; yalnız kullanım biçiminden "sonlu tip + öldürme" eşdeğerliği okunuyor.
- L13 adım 8: `DescentPair.weight` ile `negWeight` arasındaki işaret/kaydırma ilişkisi (h_weight neden O.weight'i yeniden yazar) kaynakta açık değil.
- L18 adım 8: `powTwist 1`'in Q kümesinin τ.Q ile tanımsal eşitliği.
- `le_of_hasLogBound` çağrılarındaki büyüklük karşılaştırmaları (ör. `x⁹⁹⁹ ≤ x₁`, beş terimin toplamı ≤ bütçe) tamamen çağrılan lemmada/örnek mekanizmasında.

## Galois/Selmer tarafının özeti

1. **Ana toplananların varlığı (bu dosyada yalnız eşleme):** W_m-Hecke özsistemleri için rank-r ana toplanan `exists_isMainSummand_descentPair` (çağrılan lemmada, kullanım 488–490); ana çiftler için rank-1 ana toplanan trivial karakterden: `isRepOfType_one` (265) + `exists_isMainSummand_mainPair` (297). Bu dosyada yapılan iş: trivial temsilin yerel koşulları (270–275) ve sıçrama aritmetiği (306–313).
2. **Sonluluk:** Lift uzayı ϑ'dan bağımsız sonlu sayıda özsistemle gerilir — `range_goodLift_le_span_hasLiftHeckePolynomial` (326); özsistemlerin sonluluğu 487. Bu sayede tek bir bükme tüm j ve özsistemler için çalışır.
3. **Bükme teoremi:** Tüm ana toplananları aynı anda kısa Selmer'li yapan ve L-oranlarını küçük tutan τ — çağrılan lemmada (`exists_mFoldTwist_hasDivisibleSelmerLengthLe`, TwistingTheorem.lean:370); bu dosya yalnız iki aileyi birleştirir (`exists_mFoldTwist_selmerLengthLe_inv_ratio_le`, 377).
4. **Selmer ⇒ payda:** Kısa Selmer grubu + yardımcı bükme ⇒ izdüşüm paydası ≤ ℓ^{β_ℓ} — çağrılan lemmada (`denominatorLe_clearingBound`); bu dosya lift üreteci koşulunu doğrular (`denominatorLe_range_goodLift` 415, `denominatorLe_span_trivialLift` 444) ve iç çarpım sınırına çevirir (çağrılan `norm_inner_starProjection_le`, 512).
5. **Asallar üzerinden toplama (bu dosyada tam):** β_l ve hata terimlerinin Σ log l ağırlıklı toplamı bütçe içinde: lemmalar 2–11; son birleştirme `exists_isRegularFamily` (517) — yükseklik ≤ x₁ (529–533) ve payda bütçesi (534–535).
