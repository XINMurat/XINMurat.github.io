---
layout: evidence
title: "FitTwistsExist.lean — ispatların matematik metni"
lang: tr
---

# FitTwistsExist.lean — ispatların matematik metni

Kaynak: `grh/src/New/Congruences/FitTwistsExist.lean` (535 satır, 19 lemma/teorem).
İşaretler: **[kaynak]** = ara hedef Lean metninde açıkça yazılı (`have`/`calc` satırı, önerme); **[tahmin]** = otomatik taktiğin (`simp`, `omega`, `grind`, `gcongr`, `positivity`, `ring`, `norm_num`, `convert`) kapattığı ara hedef kaynakta yazmıyor, burada yeniden kurulmuştur.

## Dosya başı açıklama bloğu (satır 7–43)

Dosya Selmer argümanının sonucunu ifade eder. Ana sonuç: her `D` verisi için, her asal ℓ ve her ι : ℂ ≃ ℚ̄_ℓ için bir *m-katlı büküm* (twist) seçilebilir ve bu aile *düzenlidir* (`IsRegularFamily`): ailenin elemanlarının ilk m kuvveti için L-değer oranlarının tersleri yüksekliği en çok `D.x₁` olan sayılardır; liftlere izdüşümlerin paydalarının logaritmaları asallar üzerinden toplanınca en çok `D.denominatorBudget` eder. Ara sonuçlar: tek asal için büküm (`exists_mFoldTwist_hasDenominatorsLe`) ve lift uzayının, bükümden bağımsız sonlu çoklukta Hecke özsisteminin liftleriyle gerildiği (`range_goodLift_le_span_hasLiftHeckePolynomial`). Literatür: projeksiyon paydaları Selmer sınıfları verir (Ribet, Wiles, Prasanna, Klosin); büküm Selmer rankını düşürür (Mazur–Rubin).

Kısaltmalar: `v_l` = l-adik değerleme; "ihmal edilebilir üs C" (`IsNegligible C`) = negatif olmayan e_l sayıları için her sonlu asal kümesi T'de ∑_{l∈T} e_l log l ≤ x^C, x = `D.x`.

---

## 1. `New.Selmer.DenominatorLe.clearsProjection` (satır 51–61)

**Fikir.** `DenominatorLe … β` bir Λ operatörü verir: det Λ'nın ι-normu ≥ exp(−dim Z · |RowIndex| · β) ve Λ paydaları temizler. β ≤ β' ise aynı Λ daha zayıf `ClearsProjection … β'` önermesini sağlar. Zincirde: `DenominatorLe` biçimindeki payda sınırlarını `HasDenominatorsLe` yapısının istediği `ClearsProjection` biçimine çevirir.

1. (55) `obtain`: h_denom'dan Λ, h_det : ‖ι det Λ‖ ≥ exp(−dim Z·(|RowIndex|·β)), h_int (bütünlük/temizleme) çıkarılır. **[kaynak]**
2. (56) `refine`: tanık Λ; temizleme koşulu h_int'in ilk bileşeninden; kalan hedef determinant eşitsizliği. **[kaynak]**
3. (57–60) `calc` ilk adım: exp(−dim Z·(r·β')) ≤ exp(−dim Z·(|RowIndex|·β)). `D.card_rowIndex` ile |RowIndex| = r yazılır; `gcongr` monotonluktan r·β ≤ r·β' (yani β ≤ β', r ≥ 0, dim ≥ 0) kalır. **[tahmin]** (gcongr'ın ürettiği yan koşullar yazmıyor)
4. (61) `calc` ikinci adım: ≤ ‖ι det Λ‖, h_det. **[kaynak]**

## 2. `New.Selmer.sum_padicValNat_mul_log_le` (satır 65–76)

**Fikir.** a ≤ b doğal sayılar, T asal kümesi ise ∑_{l∈T} v_l(a) log l ≤ log b. Çünkü bu toplam a'nın asal çarpanlara ayrılmasının T'ye kısıtlanmışıdır, tam toplam log a'dır. Dosyadaki bütün "ihmal edilebilirlik" hesaplarının temel aracı.

1. (67–68) v_l(a) = a'nın çarpanlara ayrılmasında l'nin üssü (`factorization_def`, l asal). **[kaynak]**
2. (69–70) Toplamı T ∪ supp(fact a) kümesine genişletmek toplamı büyütür (terimler ≥ 0). **[kaynak]** (hedef calc'ta yazılı; negatif-olmama yan koşulu grw içinde [tahmin] değil, hedef açık)
3. (71–73) Genişletilmiş toplam = log a (`log_nat_eq_sum_factorization`, destek alt kümesi; destek dışı terimler 0 — `by simp`). **[kaynak]**
4. (74–76) log a ≤ log b: posLog'a çevrilip posLog'un monotonluğu, 0 ≤ a (`linarith`) ve a ≤ b. **[kaynak]**

## 3. `New.Selmer.sum_half_pow_mul_log_le` (satır 78–84)

**Fikir.** ∑_{l∈T} (1/2)^l log l ≤ 2. log l ≤ l ve ∑ l·(1/2)^l = (1/2)/(1/2)² = 2. `twistError`'daki 2^{-ℓ} teriminin toplamını sınırlar.

1. (80–81) Terim terim (1/2)^l log l ≤ l (1/2)^l (`log_le_self`). **[kaynak]**
2. (82–83) Sonlu toplam ≤ tam seri ∑ n xⁿ = x/(1−x)², x = 1/2 (terimler ≥ 0, `by simp`). **[kaynak]**
3. (84) (1/2)/(1/2)² = 2, `norm_num`. **[kaynak]**

## 4. `New.Selmer.prod_Ioc_natB_le_pow` (satır 90–100)

**Fikir.** h = halfGap, H = h³. (b−30H, b+30H] aralığındaki tam sayıların çarpımı ≤ (b+30H)^{60H}: her çarpan ≤ b+30H, çarpan sayısı ≤ 60H. Kristal kaybının (crystallineLoss) boyut sınırı.

1. (93) h > 0 (`k_add_t_add_one_le_halfGap`'ten). **[kaynak]**
2. (94) H := h³ kısaltması. **[kaynak]**
3. (95–97) |(b−30H, b+30H]| ≤ 60H: kardinal = (b+30H) − (b ∸ 30H), `omega`. **[kaynak]** (hedef yazılı; omega'nın aritmetiği açık)
4. (98–99) Çarpım ≤ (b+30H)^{kardinal}, her eleman ≤ üst uç. **[kaynak]**
5. (100) Üs monotonluğu, taban > 0 (`positivity`). **[kaynak]**

## 5. `New.Selmer.sum_defectBound_mul_log_le` (satır 109–130)

**Fikir.** defectBound(l) = 10⁶(m/k)(b·v_l(M) + v_l(N)), N = (2b)!·Π^H. Log-ağırlıklı toplam, Lemma 2 ile her değerleme toplamını logaritmayla sınırlayarak ≤ 10⁶(m/k)(b log M + log((2b)!((b+30H)^{60H})^H)).

1. (116) H := h³. **[kaynak]**
2. (117–118) N := (2b)!·(∏_{k∈(b−30H,b+30H]} k)^H. **[kaynak]**
3. (119–120) N ≤ (2b)!·((b+30H)^{60H})^H (Lemma 4 + çarpım/üs monotonluğu). **[kaynak]**
4. (121–127) `calc` eşitlik: ∑ defectBound·log l = 10⁶(m/k)(b ∑ v_l(M) log l + ∑ v_l(N) log l). Toplama dağıtılıp terim terim; `push_cast` tanımları açar (defectBound, crystallineLoss), `ring`. Açılan tanımın tam biçimi (v_l((2b)!Π^H) = v_l(N) eşleşmesi) kaynakta yazmıyor. **[tahmin]**
5. (128–130) `gcongr` ile iki toplam ayrı ayrı: ∑ v_l(M) log l ≤ log M ve ∑ v_l(N) log l ≤ log(üst sınır) (Lemma 2, sırasıyla M ≤ M ve adım 3). gcongr'ın ürettiği iki alt hedef ve pozitiflik yan koşulları yazmıyor. **[tahmin]**

## 6. `New.Selmer.sum_localDefectBound_mul_log_le` (satır 137–151)

**Fikir.** localDefectBound = 4f·defectBound. Lemma 5'in köşeli parantezi `D.le_of_hasLogBound` ile ≤ e^{180} b log b; böylece toplam ≤ 4·10⁶ e^{180} f (m/k) b log b.

1. (141–145) `have h_bracket`: b log M + log((2b)!(…)) ≤ e^{180}·b·logB; `push_cast` sonra `le_of_hasLogBound` (verinin büyüklük hiyerarşisi). **[kaynak]**
2. (146–148) ∑ localDefectBound·log l = 4f ∑ defectBound·log l (`simp`, tanım açılımı). **[kaynak]**
3. (149–150) ≤ 4f·(10⁶(m/k)(e^{180} b logB)) — Lemma 5 ve h_bracket'in `grw` ile yerleştirilmesi (çarpanların ≥ 0 olması yan koşul). **[kaynak]**
4. (151) Yeniden düzenleme, `ring`. **[kaynak]**

## 7. `New.Selmer.isNegligible_padicValNat_oddClassBound` (satır 158–171)

**Fikir.** oddClassBound ≤ 2^{4(N+t+3)^{27}}·h_E (sınıf sayısı). Lemma 2 ile log-ağırlıklı değerleme toplamı ≤ bu sayının logu; log h_E ≤ x^{30}; hepsi ≤ x^{2000}. Tek (odd) Galois kohomoloji sınıflarının (Sha_odd) uzunluklarının toplamı ihmal edilebilir.

1. (160) `refine`: negatif olmama (doğal sayı cast ≥ 0) ve toplam sınırı hedefi. **[kaynak]**
2. (161–163) ∑ v_l(oddClassBound) log l ≤ log(2^{…}·h_E), Lemma 2 + `oddClassBound_le`. **[kaynak]**
3. (164–168) = 4(N+t+3)^{27} log 2 + log h_E (log çarpım/kuvvet; h_E ≠ 0). **[kaynak]**
4. (169–170) log h_E ≤ x^{30} (`log_classNumber_le`). **[kaynak]**
5. (171) ≤ x^{2000}, `le_of_hasLogBound`. **[kaynak]**

## 8. `New.Selmer.isNegligible_twistError` (satır 176–185)

**Fikir.** twistError(l) = (4f+3) r v_l(G) + 2^{-l}, G = chosenGroupOrder. Toplam ≤ (4f+3) r log G + 2 ≤ x^{999}.

1. (178) `refine`: negatif olmama + toplam hedefi. **[kaynak]**
2. (179–182) Toplamın ikiye ayrılması (`simp` tanımı açar, dağıtır). **[kaynak]**
3. (183–184) Lemma 2 ve Lemma 3 ile ≤ (4f+3) r log G + 2. **[kaynak]**
4. (185) ≤ x^{999}. **[kaynak]**

## 9. `New.Selmer.isNegligible_denominatorError` (satır 192–208)

**Fikir.** denominatorError(l) = t·v_l(oddClassBound) + c·v_l(G), c = 8ft + 2 + (4t+1)h^{22} + h. Toplam ≤ t x^{2000} + c log G ≤ x^{4000}.

1. (194) `refine`: ENNReal→ℝ değeri ≥ 0, toplam hedefi. **[kaynak]**
2. (196) c'nin tanımı. **[kaynak]**
3. (197–204) Toplam = t ∑ v_l(oddClassBound) log l + c ∑ v_l(G) log l; `denominatorError_eq_natCast` ile doğal sayıya, `push_cast`, `ring`. denominatorError'ın açık formülü kaynakta (bu dosyada) yazmıyor; eşleşme c'den çıkarıldı. **[tahmin]**
4. (205–207) Lemma 7 (toplam ≤ x^{2000}) ve Lemma 2. **[kaynak]**
5. (208) ≤ x^{4000}. **[kaynak]**

## 10. `New.Selmer.isNegligible_padicValNat_card_stdClasses` (satır 213–223)

**Fikir.** U(1)'in seçilmiş seviyedeki sınıf sayısı ≤ exp(x^{30}); Lemma 2 ile değerleme toplamı ≤ log(sınıf sayısı) ≤ x^{30}.

1. (216) `refine`: negatif olmama + toplam hedefi. **[kaynak]**
2. (217–219) #StdClasses ≤ exp(x^{30}) (`card_stdClasses_le_exp`; principalLevel ≤ chosenLevel, |Unit| = 1 ≤ …). **[kaynak]**
3. (220–222) Toplam ≤ log #StdClasses (Lemma 2). **[kaynak]**
4. (223) log ≤ x^{30} ⇔ ≤ exp(x^{30}) (sınıf sayısı > 0). **[kaynak]**

## 11. `New.Selmer.sum_clearingBound_add_padicValNat_le` (satır 232–255)

**Fikir.** clearingBound(l) = localDefectBound + (1+2t)·twistError + denominatorError + v_l(G). Her parça önceki lemmalarla sınırlanır; toplam ve sınıf-sayısı değerlemesi birlikte ≤ denominatorBudget = errorUnit/(mk). Asallar üzerinden payda bütçesi.

1. (239–247) Toplamın beş toplama ayrılması; `push_cast [clearingBound, …]`, `ring`. clearingBound'un tanımının açık formülü bu dosyada yazmıyor (yalnız docstring'de sözel). **[tahmin]**
2. (248–254) Beş sınırın yerleştirilmesi: Lemma 6, Lemma 8, Lemma 9, Lemma 2 (G), Lemma 10. **[kaynak]**
3. (255) 4·10⁶e^{180} f(m/k) b logB + (1+2t)x^{999} + x^{4000} + log G + x^{30} ≤ denominatorBudget, `le_of_hasLogBound`. **[kaynak]**

## 12. `New.Selmer.isRepOfType_one` (satır 265–286)

**Fikir.** Rank-1 aşikâr ℓ-adik temsil, seçilmiş yerlerdeki etiketi X−1 olan, seviyesi ∅, Hodge–Tate sıçraması {0} olan "tip" koşullarını (`IsRepOfType`) sağlar. Ana çiftler için ana toplananın (main summand) kaynağı budur.

1. (270–275) `have h_loc`: her kapanış yeri A için aşikâr temsil sonlu tiptedir, sıçramaları {0}, ve her s için X−1 polinomu A'da onu öldürür; sonlu imgeli eylemsizlik karakteri lemması, μ = 1, `simpa`. **[kaynak]** (önerme açık; simpa'nın eşleştirmesi ayrıntısız)
2. (276) `choose`: üç bileşen fonksiyon olarak ayrılır. **[kaynak]**
3. (277–283) Yapı alanları: süreklilik (sabit 1); iz-tekdüzlüğü/nondeg (`simp`: 1×1 birim matrisin izi 1 ≠ 0 tipi bir hedef) **[tahmin]**; trace_conj (`simp`: 1'in eşlenik-öz-dualliği) **[tahmin]**; yerel koşullar h_finite, h_jumps ve `isGoodAt_iff`. 
4. (285–286) `labelled` alanı: X−1'in tek kökü 1 (`aroots_X_sub_C`), sonra h_kills. **[kaynak]**

## 13. `New.Selmer.exists_isMainSummand_mainPair` (satır 297–313)

**Fikir.** Ana çift p = (ν, z) için, bükülmemiş U(1)→U(2z) lifti ve sabit özsistem 1 için bir rank-1 ana toplanan T vardır. `exists_isMainSummand_of_isRepOfType` aşikâr temsile (Lemma 12) uygulanır; geriye ağırlık/sıçrama uyumu kalır.

1. (301) `obtain`: p'yi (q, j) ve hq : q ana çift olarak aç. **[kaynak]**
2. (303–304) `refine`: dış lemma, lift ayarı `isLiftSetting_mainPair`, b = 1, J = {0}, R = 1, Lemma 12; iz yakınsaması `by simp` (sabit 1 izi 1'e yakınsar) **[tahmin]**; kalan: ağırlık koşulu.
3. (306–307) |RankOneIndex z| = 2z ve 2 ≤ z (hasLiftRank). **[kaynak]**
4. (308–309) negWeight(v) − z + 2z/2 = negWeight(v), `grind`. **[kaynak]**
5. (310) (1 − (2z−1))/2 = 1 − z (tam sayı bölme), `omega`. **[kaynak]**
6. (311) 0 − (1 − z − s(−c)) = z − 1 − s c, `ring`. **[kaynak]**
7. (312–313) Bu eşitliklerle `isMainSummandWeights_mainPair hq` hedefe dönüştürülür (`simpa only`). Dönüşümün ara biçimi yazmıyor. **[tahmin]**

## 14. `New.Selmer.range_goodLift_le_span_hasLiftHeckePolynomial` (satır 326–354)

**Fikir.** Lift uzayı Z = range(goodLift ϑ j), (a) bir lift ayarı c'nin tip izdüşümünde yatan ve (b) W_m üzerindeki iyi formlarda görülen bir Hecke özsistemi q'nun liftinin Hecke polinomuna sahip y'lerce gerilir. Böylece özsistemler sonlu ve bükümden bağımsızdır.

1. (340) `refine D.range_goodLift_le`: W_j üzerindeki iyi öz-formların tek liftlerinin istenen kümede olduğunu göstermek yeter (q, y, c verilmiş). **[kaynak]**
2. (341–342) y = 0 durumu: 0 her germede; `simp`. **[tahmin]** (hedef `0 ∈ span …`)
3. (344) jmax := m indeksi. **[kaynak]**
4. (345–346) q, W_m üzerinde de görülür: aksi halde W_j'deki iyi∩öz-parça da ⊥ olurdu ve y = 0 çelişkisi. **[kaynak]**
5. (347) y ∈ goodForms(W_j) ve y ∈ eigenPart(W_j, q). **[kaynak]**
6. (348) singleLift y ∈ Z. **[kaynak]**
7. (349–351) singleLift y, q'nun lift Hecke polinomuna sahiptir. **[kaynak]**
8. (352–354) `subset_span` ile üye olduğu gösterilir: c, tip izdüşümü, `isLiftSetting_descentPair`, `range_tupleIdem_le`, q, adım 4, adım 7. **[kaynak]**

## 15. `New.Selmer.exists_mFoldTwist_selmerLengthLe_inv_ratio_le` (satır 377–403)

**Fikir.** Rank r ve rank 1 iki sonlu ana-toplanan ailesini A ⊕ B üzerinde birleştirip twisting teoremi `exists_mFoldTwist_hasDivisibleSelmerLengthLe`'yi bir kez uygular: bulunan τ'nun her kuvveti yardımcıdır, her toplanan için bölünebilir Selmer uzunluğu ≤ e, ve L-oranlarının ℓ-değerlemesi ≤ e; bu sonuncusu norm biçimine çevrilir.

1. (393) Birleşik indeks tipi r(i): solda RowIndex, sağda Unit. **[kaynak]**
2. (394–396) S(inl a) = R a, S(inr b) = R₁ b. **[kaynak]**
3. (397–398) Her S i ana-toplanan-benzeri (hR, hR₁). **[kaynak]**
4. (399) Twisting teoremi: τ ve hτ. **[kaynak]**
5. (400) τ tanık; j sabitlenir. **[kaynak]**
6. (401) hτ j'den h_aux, h_divisible, h_ratio. **[kaynak]**
7. (402–403) Bileşenler; h_ratio (ℓ-değerleme ≤ e) `norm_inv_le_exp_of_ellVal_le` ile ‖ι(oran)^{-1}‖ ≤ exp(e log ℓ). **[kaynak]**

## 16. `New.Selmer.denominatorLe_range_goodLift` (satır 415–434)

**Fikir.** ϑ yardımcı ve her W_m özsistemi için bükümsüz descent çiftinde, ϑ^{-1}-bükümü kısa Selmer'li bir ana toplanan varsa, Z = range(goodLift ϑ j)'ye izdüşümün paydası clearingBound·log ℓ ile sınırlıdır. `denominatorLe_clearingBound` lift-üreteçleriyle gerilmeyi ister; Lemma 14 bunu sağlar.

1. (426–428) u1Char(ϑ-çifti) = u1Char(bükümsüz çift)·ϑ.toAutChar; `simp` tanım açılımı. **[kaynak]**
2. (429–430) `denominatorLe_clearingBound` uygulanır; Z ≤ span(Lemma 14 kümesi) ≤ span(lift-üreteçleri) (`span_mono`), kalan: küme içerilmesi. **[kaynak]**
3. (431) y, üyelik, etiketler, q, hq, h_lifts açılır. **[kaynak]**
4. (432) h_summand'dan R, IsMainSummand, Selmer koşulu. **[kaynak]**
5. (434) y'nin `IsLiftGenerator` olduğu: tüm parçalar birleştirilir. **[kaynak]**

## 17. `New.Selmer.denominatorLe_span_trivialLift` (satır 444–464)

**Fikir.** Lemma 16'nın ana çift sürümü: tek boyutlu ℂ·trivialLift doğrusuna izdüşümün paydası, X−1 etiket idempotenti için clearingBound·log ℓ ile sınırlı.

1. (455–457) u1Char eşitliği (bükümlü = bükümsüz · ϑ), `simp`. **[kaynak]**
2. (458) `denominatorLe_clearingBound`; doğru, {trivialLift}'in germesi; kalan: trivialLift bir lift-üreteci. **[kaynak]**
3. (460–462) Tanık: kendi germesinde üyelik, etiket X−1, `isLiftSetting_mainPair`, özsistem 1 ve `hasLiftHeckePolynomial_trivialLift`, R, hR, h_char, h_selmer. **[kaynak]**
4. (464) trivialLift ∈ range(typeProjection) — `convert`, iki DecidableEq örneği yalnız önermesel eşit. Üretilen eşitlik hedefleri yazmıyor. **[tahmin]**

## 18. `New.Selmer.exists_mFoldTwist_hasDenominatorsLe` (satır 475–512)

**Fikir.** Tek ℓ ve ι için: sonlu çoklukta ana toplanan seçilir (her j ve W_m-özsistemi için rank r; her ana çift için rank 1); Lemma 15 tüm bunlar için kısa Selmer'li τ verir; Lemma 16–17 payda sınırlarını, Lemma 1 bunların `ClearsProjection` biçimini verir. Ayrıca normQ ℓ'ye asaldır.

1. (485–486) systems := W_m'de görülen özsistemler kümesi. **[kaynak]**
2. (487) systems sonlu. **[kaynak]**
3. (488–490) Her (j, q) için ana toplanan T (`exists_isMainSummand_descentPair`). **[kaynak]**
4. (491) `choose R hR`. **[kaynak]**
5. (492) `choose R₁ hR₁` (Lemma 13). **[kaynak]**
6. (493–494) Lemma 15: τ, hτ. **[kaynak]**
7. (496) `choose h_aux h_selmer h_selmer₁ h_ratio`. **[kaynak]**
8. (497–499) ℓ ⊥ normQ: j = 1 için yardımcılıktan `coprime_prod_q_of_isAuxiliary`. **[kaynak]**
9. (500–503) Her j için Z'ye DenominatorLe (Lemma 16). **[kaynak]**
10. (504–506) Seçilmiş seviyede her g için classAut = ⊥ (serbestlik). **[kaynak]**
11. (507) Tanık τ; HasDenominatorsLe iki parçaya ayrılır. **[kaynak]**
12. (508) Lift uzayı parçası: Lemma 1, β ≤ β + (≥0 terim) (`positivity`: v_ℓ·log ℓ ≥ 0). **[tahmin]**
13. (510–511) Ana çift için doğru paydası (Lemma 17). **[kaynak]**
14. (512) `norm_inner_starProjection_le` ile iç çarpım sınırı. Hedefin tam biçimi (HasDenominatorsLe'nin ikinci alanı) bu dosyada yazmıyor. **[tahmin]**

## 19. `New.exists_isRegularFamily` (satır 517–535)

**Fikir.** Her κ = (ℓ, ι) için Lemma 18'i uygula, `choose` ile θ ailesini kur; asallar üzerinden toplamlar Lemma 8 (yükseklik) ve Lemma 11 (payda bütçesi) ile sınırlanır. Dosyanın son sonucu.

1. (519–526) `have h_twist`: her κ için Lemma 18'in sonucu (ThePrime örneği kurularak). **[kaynak]**
2. (527) `choose θ …`. **[kaynak]**
3. (529–530) ∑ twistError(l) log l ≤ x₁ (Lemma 8 + le_of_hasLogBound). **[kaynak]**
4. (532) coprime alanı. **[kaynak]**
5. (533) height_le: `HeightLe.of_le` h_error ve h_ratio ile. **[kaynak]**
6. (534–535) exists_denominator_bound: Lemma 11 ve h_denominators. **[kaynak]**

---

## Çağrılan dış lemmalar (yalnız önermeleri)

| Ad | Matematik karşılığı | Kullanım |
|---|---|---|
| `D.le_of_hasLogBound` (Reduction/Data/Magnitudes) | Büyüklük hiyerarşisinden F ≤ G çıkarımı | Tüm "≤ x^C", "≤ budget" son adımları |
| `D.nat_le_of_hasLogBound` | Aynısı, doğal sayılar | m ≥ 1, |Unit| ≤ … |
| `denominatorLe_clearingBound` (FirstOrder/DenominatorBound) | ϑ yardımcı ve Z lift-üreteçlerince geriliyorsa DenominatorLe(Z, clearingBound·log ℓ) | Lemma 16, 17 |
| `exists_mFoldTwist_hasDivisibleSelmerLengthLe` (Selmer/TwistingTheorem) | Sonlu ana-toplanan ailesi için kuvvetleri yardımcı, Selmer uzunluğu ≤ e, oran değerlemesi ≤ e olan m-katlı büküm | Lemma 15 |
| `norm_inv_le_exp_of_ellVal_le` | v_ℓ(ιx) ≤ c ⇒ ‖ι x^{-1}‖ ≤ exp(c log ℓ) | Lemma 15 |
| `exists_isMainSummand_of_isRepOfType` (RowsFromEigensystems) | Tip koşullu, izleri b'ye yakınsayan, ağırlıkları uygun R bir ana toplanandır | Lemma 13 |
| `exists_isMainSummand_descentPair` | W_m özsistemi için bükümsüz çiftte ana toplanan var | Lemma 18 |
| `D.range_goodLift_le` (Determinant/Chain/NormOfChain) | Lift uzayı, iyi öz-formların tek liftlerini içeren her alt uzayda | Lemma 14 |
| `localConditions_char_of_finite_image_inertia` | Eylemsizlik imgesi sonlu karakterin yerel koşulları | Lemma 12 |
| `isMainSummandWeights_mainPair`, `isLiftSetting_mainPair`, `isLiftSetting_descentPair`, `range_tupleIdem_le`, `hasLiftHeckePolynomial_singleLift`, `LValueData.hasLiftHeckePolynomial_trivialLift`, `trivialLift_mem_range_typeProjection` | Ana çift/descent çiftinin ağırlık, lift ayarı, Hecke polinomu, tip izdüşümü olgular | Lemma 13, 14, 16, 17 |
| `goodForms_inf_eigenPart_eq_bot_of_eq_bot`, `finite_setOf_inf_eigenPart_ne_bot` | Özsistem W_m'de yoksa W_j'de de yok; özsistemler sonlu | Lemma 14, 18 |
| `oddClassBound_le`, `log_classNumber_le`, `card_stdClasses_le_exp`, `principalLevel_le_chosenLevel`, `classAut_eq_bot_of_le_chosenLevel`, `coprime_prod_q_of_isAuxiliary`, `card_rowIndex`, `k_add_t_add_one_le_halfGap` | Sayısal sınırlar ve yapısal olgular | Lemma 1, 4, 7, 10, 18 |
| `IsNegligible.sum_mul_log_le`, `HeightLe.of_le`, `DenominatorLe.norm_inner_starProjection_le` | Tanım açıcılar / sınır aktarımları | Lemma 9, 11, 18, 19 |
| Mathlib: `factorization_def`, `log_nat_eq_sum_factorization`, `posLog_le_posLog`, `hasSum_coe_mul_geometric_of_norm_lt_one`, `prod_le_pow_card`, `aroots_X_sub_C`, `log_le_self` | Standart | Lemma 2, 3, 4, 12 |

## İçini açıklayamadığım adımlar

- Lemma 5/9/11'deki `push_cast … ring` eşitlikleri: `defectBound`, `crystallineLoss`, `denominatorError`, `clearingBound` tanımları başka dosyada; açılımın tam formülü yalnız docstring'den yeniden kuruldu.
- Lemma 12'deki `nondeg` ve `trace_conj` alanlarının `simp` ile kapanan hedefleri.
- Lemma 13 son `simpa only` dönüşümü (rankDiff'in açık değeri).
- Lemma 17 `convert`'in ürettiği DecidableEq eşitlik hedefleri.
- Lemma 18 son adım: `HasDenominatorsLe`'nin ikinci alanının (Ξ, Ξ' ile iç çarpım) tam önermesi.

## Galois/Selmer tarafının özeti

Dosya, Hecke özsistemlerinden gelen ℓ-adik Galois temsillerini ("ana toplananlar") toplar: her lift indeksi j ve W_m üzerindeki her iyi özsistem için rank r, her ana L-değer çifti için rank 1 (aşikâr karakterden). Bunlar sonlu çoktur ve bükümden bağımsızdır (Lemma 14). Twisting teoremi (Mazur–Rubin tipi) tek bir m-katlı büküm τ verir: τ'nun ilk m kuvveti ile bükülen her temsilin bölünebilir katsayılı kristal Selmer grubu en çok e = twistError uzunluğundadır ve L-değer oranları ℓ'de en çok e kadar bölünür. Ribet–Wiles–Prasanna–Klosin mantığıyla, liftlere izdüşüm paydaları Selmer sınıfları ürettiğinden kısa Selmer grupları paydaları clearingBound ile sınırlar. Son olarak bütün ℓ üzerinden toplanan yerel kayıplar ve hata terimleri ihmal edilebilir (≤ x^C) ya da payda bütçesi içinde kalır; bu da düzenli büküm ailesini verir.
