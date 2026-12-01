---
layout: evidence
title: "FitTwistsExist.lean — ispat gövdelerinin matematik çevirisi"
lang: tr
---

# FitTwistsExist.lean — ispat gövdelerinin matematik çevirisi

Kaynak: `grh/src/New/Congruences/FitTwistsExist.lean` (535 satır). Tanımların formülleri bağlam paketi `TANIMLAR.md`'den alınmıştır. Dış lemmaların önermeleri depoda grep ile bulunmuştur (gövdeleri okunmadı). Mathlib lemmaları depoda yoktur (`.lake` dizini yok); bunlar tabloda "depoda bulunamadı (Mathlib)" diye işaretlenmiş, yanlarına standart adlarının söylediği önerme yazılmıştır.

Etiketler: **[kaynak]** = ara hedef Lean kaynağında açıkça yazılı (calc satırı, `have` tipi vb.); **[tahmin]** = otomatik taktiğin (`simp`, `omega`, `gcongr`, `positivity`, `grind`, `push_cast`, `ring`, `norm_num`, `simpa`, `convert` …) kapattığı ara hedef kaynakta yazmıyor, benim çıkarımım.

Gösterimler: `D` veri; `f` = `D.E`'nin sonsuz yer sayısı; `r = D.r`; `m = D.m` (lift sayısı); `k = r+1-m`; `t = D.t`; `b = D.natB`; `h = D.halfGap = r^8`; `M = D.M` (iki seviye asalının çarpımı); `G = D.chosenGroupOrder`; `v_l` = l-adik değerleme; `x = D.x`.

Kullanılan tanımlar (TANIMLAR.md):
- `crystallineLoss h b l = v_l((2b)! · Π^{h³})`, `Π = ∏_{max(b−30h³,0) < k ≤ b+30h³} k`.
- `defectBound D l = 10⁶ · (m/k) · (b · v_l(M) + crystallineLoss h b l)`.
- `localDefectBound D l = 4 f · defectBound D l`.
- `twistError l D = (4f+3) r v_l(G) + (1/2)^l`.
- `denominatorError D l = t·v_l(oddClassBound D) + 8 f t v_l(G) + 2 v_l(G) + ((4t+1)h²² + h) v_l(G)`.
- `clearingBound D l = localDefectBound D l + (1+2t)·twistError l D + denominatorError D l + v_l(G)`.
- `oddClassBound D`: pozitif tam sayı, `≤ 2^{4(N+t+3)^27} h_E` (N = siklotomik iletken), değerlemesi tek sınıfların uzunluğunu sınırlar.
- `IsNegligible C e`: her `l` için `e l ≥ 0` ve her sonlu asal kümesi `T` için `Σ_{l∈T} e l · log l ≤ x^C`.
- `HasDenominatorsLe ι ϑ j β`: (i) `ClearsProjection ι ϑ j β`; (ii) her ana çift `p` ve iki test formu `Ξ, Ξ'` için `‖ι⟨pr_{ℂ·trivialLift} Ξ, pr_{ℂ·trivialLift} Ξ'⟩‖ ≤ e^β`.
- `HasSmallRatios θ`: `gcd(ℓ, normQ(θ κ)) = 1` ve her `j`, ramifiye `p`, `s` için `κ ↦ (p.ratio((θκ)^j, s))⁻¹` ailesinin yüksekliği `≤ x₁`.
- `IsRegularFamily θ`: `HasSmallRatios θ` + her `j` için `∃ γ, IsDenominatorBound θ j γ`.

Depodan alınan ek tanımlar (önerme düzeyinde):
- `ClearsProjection ι ϑ j β` (`New/Determinant/Twist/FitTwists.lean:164`): `Z = range(goodLift ϑ j)` üzerinde bir `Λ` var ki `exp(−dim Z · r · β) ≤ ‖ι det Λ‖` ve `ι`'de integral, sahte liftlere dik her `y` için `Λ(pr_Z y)` integral.
- `DenominatorLe ι O e₀ Z β` (`New/OneLift/TestedForms.lean:413`): `Z` üzerinde `Λ` var ki `exp(−dim Z · #r · β) ≤ ‖ι det Λ‖` ve integral, `e₀`'a göre sahte liftlere dik her `y` için (a) `Λ(pr_Z y)` integral, (b) her yerde integral `y'` için `‖ι⟨y', Λ(pr_Z y)⟩‖ ≤ 1`.
- `IsDenominatorBound θ j γ` (`FitTwists.lean:197`): her sonlu asal kümesi için `Σ γ ℓ ≤ denominatorBudget` ve her `κ` için `HasDenominatorsLe κ.2 ((θκ)^j) j (γ κ.1)`.
- `denominatorBudget = errorUnit / (m k)` (`FitTwists.lean:153`).
- `IsLiftGenerator ϑ O E Z sel y` (`New/Congruences/FirstOrder/DenominatorBound.lean:742`): `y ∈ Z`; bir `c` tipi için `y ∈ range(typeProjection O c)`, `IsLiftSetting O c ϑ`, `range(typeProjection O c) ≤ range(E)`; bir `z` sistemi için `O.HasLiftHeckePolynomial y z`, ve `R, V` var: `IsMainSummand V z R`, `O.u1Char = V.u1Char · ϑ.toAutChar`, `∃γ,ζ: HasDivisibleSelmerLengthLe ϑ.invAvatar R ϑ.Q γ ζ sel`.

---

## 1. `New.Selmer.DenominatorLe.clearsProjection` (satır 51–61)

**Fikir.** Lift uzayı `Z = range(goodLift ϑ j)` için `DenominatorLe` (β üssüyle) verilmişse ve `β ≤ β'` ise, `HasDenominatorsLe`'nin ilk bileşeni olan `ClearsProjection` (β' ile) elde edilir. İki tanım arasındaki fark: `DenominatorLe` üsse `#RowIndex` yazar, `ClearsProjection` `r` yazar; ve `DenominatorLe` ayrıca iç çarpım koşulu verir (burada atılır). Zincirdeki rolü: `exists_mFoldTwist_hasDenominatorsLe`'de (s. 508) birinci alanı doldurmak.

Adımlar:
1. (s. 55) `obtain`: `DenominatorLe` açılır: `Λ ∈ End(Z)`, `h_det: exp(−dim Z · #RowIndex · β) ≤ ‖ι det Λ‖`, `h_int`: integral ve sahte liftlere dik `y` için `Λ(pr_Z y)` integral ∧ iç çarpım sınırı. **[kaynak]**
2. (s. 56) `refine`: aynı `Λ` seçilir; integrallik kısmı `h_int`'in sol bileşeninden (iç çarpım kısmı atılır). Kalan hedef determinant eşitsizliği. **[kaynak]**
3. (s. 57–58) calc 1: `exp(−dim Z · (r β')) ≤ exp(−dim Z · (#RowIndex · β))`. **[kaynak]**
4. (s. 59) `rw [D.card_rowIndex]`: `#RowIndex = r`; hedef `exp(−dim Z · r β') ≤ exp(−dim Z · r β)`. **[tahmin]**
5. (s. 60) `gcongr`: `exp` monoton, `−dim Z · r · ·` azalan (dim Z, r ≥ 0) ⇒ `β ≤ β'` (`hββ'`) yeter. **[tahmin]**
6. (s. 61) calc 2: `exp(−dim Z · #RowIndex · β) ≤ ‖ι det Λ‖` = `h_det`. **[kaynak]**

## 2. `New.Selmer.sum_padicValNat_mul_log_le` (satır 65–76)

**Fikir.** `T` asal kümesi, `a ≤ b` doğal sayılar için `Σ_{l∈T} v_l(a) log l ≤ log b`. Çünkü `Σ_l v_l(a) log l = log a` (asal çarpanlara ayırma) ve log monoton. Dosyadaki bütün "ağırlıklı değerleme toplamı ≤ log" adımlarının temel aracı.

Adımlar:
1. (s. 67–68) `Σ_{l∈T} v_l(a) log l = Σ_{l∈T} (a.factorization l) log l`, her `l` asal olduğundan `v_l(a) = factorization a l` (`Nat.factorization_def`). **[kaynak]**
2. (s. 69–70) `≤ Σ_{l ∈ T ∪ supp(fact a)} (fact a l) log l`: terimler ≥ 0, küme büyür (`grw` ile `T ⊆ T ∪ …`). **[kaynak]** (ara hedef calc'ta yazılı; nonnegatiflik yan koşulu **[tahmin]** sayılmadı, aynı adım)
3. (s. 71–73) `= log a`: `log a = Σ_{l ∈ supp} fact a l · log l` (`Real.log_nat_eq_sum_factorization`), toplam destek üst kümesine genişletilir (`Finsupp.sum_of_support_subset`); destek dışı terimler sıfır (`by simp`). **[kaynak]**
4. (s. 74–76) `≤ log b`: `log` doğal sayılarda `posLog` ile değiştirilir (`log_of_nat_eq_posLog`), `posLog` monoton ve `a ≤ b`; `0 ≤ a` `linarith` ile. **[kaynak]** (calc hedefi yazılı)

## 3. `New.Selmer.sum_half_pow_mul_log_le` (satır 78–84)

**Fikir.** Her sonlu `T` için `Σ_{l∈T} 2^{−l} log l ≤ 2`. `log l ≤ l` ve `Σ_{l≥0} l 2^{−l} = (1/2)/(1/2)² = 2`. `twistError`'ın `2^{−l}` teriminin ihmal edilebilir olduğunu göstermek için (lemma 7).

Adımlar:
1. (s. 80–81) `Σ 2^{−l} log l ≤ Σ l · 2^{−l}`: terim terim `log l ≤ l` (`Real.log_le_self`) ve çarpım değişimi. **[kaynak]**
2. (s. 82–83) `≤ (1/2)/(1−1/2)²`: negatif olmayan terimli serinin sonlu kısmi toplamı serinin toplamını aşmaz (`sum_le_hasSum`), `Σ n qⁿ = q/(1−q)²` (`hasSum_coe_mul_geometric_of_norm_lt_one`, `‖1/2‖ < 1` `norm_num` ile). **[kaynak]**
3. (s. 84) `= 2`, `norm_num`. **[kaynak]**

## 4. `New.Selmer.prod_Ioc_natB_le_pow` (satır 90–100)

**Fikir.** `Π = ∏_{k ∈ (b−30h³, b+30h³]} k ≤ (b+30h³)^{60h³}`: aralıkta en çok 60h³ tam sayı var, her biri ≤ b+30h³. `crystallineLoss`'taki çarpımı kaba sınırlamak için (lemma 5).

Adımlar:
1. (s. 93) `0 < h`: `k + t + 1 ≤ h` (`D.k_add_t_add_one_le_halfGap`) ⇒ `h > 0`. **[kaynak]**
2. (s. 94) `hCube := h³` kısaltması. **[kaynak]**
3. (s. 95–97) `#(b−30h³, b+30h³] ≤ 60h³`: `Nat.card_Ioc`: kardinal `(b+30h³) − (b−30h³)` (kesik çıkarma); `omega` bunu ≤ 60h³ diye kapatır. **[kaynak]** (hedef `have` tipinde) — `omega`'nın iç adımı **[tahmin]**: kesik çıkarmada `(b+c) − (b ∸ c) ≤ 2c`.
4. (s. 98–99) `Π ≤ (b+30h³)^{#aralık}`: her çarpan ≤ üst uç (`prod_le_pow_card`, `mem_Ioc`). **[kaynak]**
5. (s. 100) `≤ (b+30h³)^{60h³}`: taban ≥ 1 olduğunda üs monotonluğu (`Nat.pow_le_pow_right`), taban pozitifliği `positivity` ile, üs karşılaştırması adım 3. **[kaynak]** (positivity yan hedefi `0 < b+30h³` **[tahmin]**)

## 5. `New.Selmer.sum_defectBound_mul_log_le` (satır 109–130)

**Fikir.** `defectBound D l = 10⁶(m/k)(b v_l(M) + v_l(N))`, `N = (2b)!·Π^{h³}`. Ağırlıklı toplam lineerlikle `10⁶(m/k)(b Σ v_l(M) log l + Σ v_l(N) log l)` olur; lemma 2 ile her toplam `log M` ve `log N' ≥ log N` ile sınırlanır, `N' = (2b)!·((b+30h³)^{60h³})^{h³}` (lemma 4).

Adımlar:
1. (s. 116) `hCube := h³`. **[kaynak]**
2. (s. 117–118) `N := (2b)! · Π^{h³}` tanımı. **[kaynak]**
3. (s. 119–120) `hN: N ≤ (2b)! · ((b+30h³)^{60h³})^{h³}`: lemma 4 ve `x ≤ y ⇒ x^n ≤ y^n`, `(2b)!` ile sol çarpım. **[kaynak]**
4. (s. 121–127) calc 1: `Σ defectBound D l · log l = 10⁶(m/k)(b Σ v_l(M) log l + Σ v_l(N) log l)`. **[kaynak]**
5. (s. 124) `rw [mul_sum, ← sum_add_distrib, mul_sum]`: sağ taraf tek toplama `Σ_l 10⁶(m/k)(b v_l(M) log l + v_l(N) log l)` haline getirilir. **[tahmin]**
6. (s. 125) `sum_congr`: terim terim eşitlik. **[kaynak]**
7. (s. 126) `push_cast [defectBound, crystallineLoss, N, hCube]`: `defectBound` ve `crystallineLoss` açılır, `crystallineLoss h b l = v_l(N)` ve gerçel sayılara döküm. **[tahmin]**
8. (s. 127) `ring`: `10⁶(m/k)(b v_l(M) + v_l(N)) log l = 10⁶(m/k)(b v_l(M) log l + v_l(N) log l)`. **[tahmin]**
9. (s. 128–130) calc 2 + `gcongr`: `Σ v_l(M) log l ≤ log M` (lemma 2, `a=b=M`) ve `Σ v_l(N) log l ≤ log N'` (lemma 2, `hN`); katsayılar `10⁶(m/k) ≥ 0`, `b ≥ 0`. **[tahmin]** (gcongr'un ürettiği iki yan hedefin biçimi kaynakta yok; `exacts` ile doldurulan önermeler lemma 2'den okunuyor)

## 6. `New.Selmer.sum_localDefectBound_mul_log_le` (satır 137–151)

**Fikir.** `localDefectBound = 4f · defectBound`; lemma 5'teki parantez, `HasLogBound` ölçek varsayımlarıyla `e^{180} · D.b · D.logB` ile sınırlanır. Sonuç: `Σ localDefectBound · log l ≤ 4·10⁶ e^{180} f (m/k) b logB`.

Adımlar:
1. (s. 141–145) `h_bracket: b log M + log((2b)!((b+30h³)^{60h³})^{h³}) ≤ e^{180} · D.b · D.logB`. **[kaynak]**
2. (s. 144) `push_cast`: doğal sayı ifadesinin gerçel dökümü (log içindeki çarpım/kuvvet). **[tahmin]**
3. (s. 145) `D.le_of_hasLogBound`: `|F| ≤ e^l`, `e^{l'} ≤ G`, `l < l'` örnekleri (tip sınıfı) ⇒ `F ≤ G`. Burada `F` sol taraf, `G = e^{180} b logB`; hangi `l, l'` örneklerinin kullanıldığı kaynakta yazmıyor. **[tahmin]**
4. (s. 146–148) calc 1: `Σ localDefectBound · log l = 4f Σ defectBound · log l` (`simp` ile `localDefectBound`, `mul_sum`, `mul_assoc`). **[kaynak]**
5. (s. 149–150) calc 2: `≤ 4f(10⁶(m/k)(e^{180} b logB))`: lemma 5 ve adım 1 `grw` ile yerine konur. **[kaynak]**
6. (s. 151) `ring`: `4f·10⁶(m/k)e^{180} b logB = 4·10⁶ e^{180}(f(m/k) b logB)`. **[kaynak]**

## 7. `New.Selmer.isNegligible_padicValNat_oddClassBound` (satır 158–171)

**Fikir.** `l ↦ v_l(oddClassBound D)` üssü 2000 ile ihmal edilebilir. Lemma 2 + `oddClassBound ≤ 2^{4(N+t+3)^{27}} h_E` ⇒ toplam ≤ `4(N+t+3)^{27} log 2 + log h_E`; `log h_E ≤ x^{30}`; geri kalan ölçek varsayımıyla `≤ x^{2000}`.

Adımlar:
1. (s. 160) `refine`: negatif olmama `Nat.cast_nonneg`; kalan: her asal `T` için toplam sınırı. **[kaynak]**
2. (s. 161–163) `Σ v_l(oddClassBound) log l ≤ log(2^{4(N+t+3)^{27}} h_E)` (lemma 2 + `oddClassBound_le`). **[kaynak]**
3. (s. 164–168) `= 4(N+t+3)^{27} log 2 + log h_E`: `log(xy) = log x + log y` (`h_E ≠ 0`, `2^… > 0` `positivity`), `log(2^n) = n log 2`; `push_cast` ve `ring`. **[kaynak]** (push_cast/ring iç hedefleri **[tahmin]** değil, aynı adım)
4. (s. 169–170) `≤ 4(N+t+3)^{27} log 2 + x^{30}` (`D.log_classNumber_le`). **[kaynak]**
5. (s. 171) `≤ x^{2000}` (`D.le_of_hasLogBound`; kullanılan ölçek örnekleri kaynakta yok). **[kaynak]** (eşitsizliğin kendisi yazılı; gerekçesi örnek çözümlemesi)

## 8. `New.Selmer.isNegligible_twistError` (satır 176–185)

**Fikir.** `twistError l D = (4f+3) r v_l(G) + 2^{−l}` üssü 999 ile ihmal edilebilir: toplam ≤ `(4f+3) r log G + 2 ≤ x^{999}`.

Adımlar:
1. (s. 178) `refine`: `twistError ≥ 0` (NNReal); kalan toplam sınırı. **[kaynak]**
2. (s. 179–182) `Σ twistError · log l = (4f+3) r Σ v_l(G) log l + Σ 2^{−l} log l` (`simp` ile tanım açılımı ve lineerlik). **[kaynak]**
3. (s. 183–184) `≤ (4f+3) r log G + 2`: lemma 2 (`a=b=G`) ve lemma 3. **[kaynak]**
4. (s. 185) `≤ x^{999}` (`le_of_hasLogBound`). **[kaynak]**

## 9. `New.Selmer.isNegligible_denominatorError` (satır 192–208)

**Fikir.** `denominatorError D l = t v_l(oddClassBound) + c · v_l(G)`, `c = 8ft + 2 + ((4t+1)h²² + h)`. Lemma 7 ve lemma 2 ile toplam `≤ t x^{2000} + c log G ≤ x^{4000}`.

Adımlar:
1. (s. 194) `refine`: `toReal ≥ 0`; kalan toplam sınırı. **[kaynak]**
2. (s. 196) `c := 8ft + 2 + ((4t+1)h²² + h)`. **[kaynak]**
3. (s. 197–199) calc 1: `Σ denominatorError.toReal · log l = t Σ v_l(oddClassBound) log l + c Σ v_l(G) log l`. **[kaynak]**
4. (s. 200) `rw [mul_sum, mul_sum, ← sum_add_distrib]`: sağ taraf tek toplam `Σ (t v_l(ocb) log l + c v_l(G) log l)`. **[tahmin]**
5. (s. 201) `sum_congr`: terim terim. **[kaynak]**
6. (s. 202) `denominatorError_eq_natCast`, `toReal_natCast`: `denominatorError` sonlu, bir doğal sayının dökümü. Bu lemma önermesi: **bulunamadı** (aşağıda tabloya bakın). **[tahmin]**
7. (s. 203–204) `push_cast [c]`, `ring`: `t v_l(ocb) + 8ft v_l(G) + 2 v_l(G) + ((4t+1)h²²+h) v_l(G) = t v_l(ocb) + c v_l(G)`, log ile çarpılmış. **[tahmin]**
8. (s. 205–207) calc 2: `≤ t x^{2000} + c log G` (lemma 7 `.sum_mul_log_le`, lemma 2). **[kaynak]**
9. (s. 208) `≤ x^{4000}` (`le_of_hasLogBound`). **[kaynak]**

## 10. `New.Selmer.isNegligible_padicValNat_card_stdClasses` (satır 213–223)

**Fikir.** `U(1)`'in `chosenLevel` seviyesindeki sınıf sayısı `#StdClasses ≤ exp(x^{30})`; lemma 2 ile değerleme toplamı ≤ `log #StdClasses ≤ x^{30}`.

Adımlar:
1. (s. 216) `refine`: negatif olmama; kalan toplam. **[kaynak]**
2. (s. 217–219) `h_classes: #StdClasses(chosenLevel) ≤ exp(x^{30})`: `card_stdClasses_le_exp`, varsayımları: `principalLevel(π_M ·π_N) ≤ chosenLevel` (`principalLevel_le_chosenLevel`, `π_M | π_M π_N`) ve `#Unit = 1 ≤ D.n m` (`nat_le_of_hasLogBound`). **[kaynak]**
3. (s. 220–222) `Σ v_l(#StdClasses) log l ≤ log #StdClasses` (lemma 2). **[kaynak]**
4. (s. 223) `≤ x^{30}`: `log y ≤ z ⇔ y ≤ e^z` (`y > 0`, `Nat.card_pos`) ve adım 2. **[kaynak]**

## 11. `New.Selmer.sum_clearingBound_add_padicValNat_le` (satır 232–255)

**Fikir.** Asallar üzerinde `Σ (clearingBound D l + v_l(#StdClasses)) log l ≤ denominatorBudget`. `clearingBound` tanımı dört parçaya ayrılır; her parça lemma 6, 8, 9, 2, 10 ile sınırlanır; toplam ölçek varsayımıyla bütçeye sığar. Zincirdeki rolü: `exists_isRegularFamily`'de `IsDenominatorBound.sum_le` (s. 534).

Adımlar:
1. (s. 239–243) calc 1: toplam `= Σ localDefectBound·log l + (1+2t) Σ twistError·log l + Σ denominatorError·log l + Σ v_l(G) log l + Σ v_l(#StdClasses) log l`. **[kaynak]**
2. (s. 244) `simp only [mul_sum, ← sum_add_distrib]`: sağ taraf tek toplama toplanır. **[tahmin]**
3. (s. 245) `sum_congr`: terim terim. **[kaynak]**
4. (s. 246) `push_cast [clearingBound, ENNReal.coe_toNNReal_eq_toReal]`: `clearingBound` açılır; `(denominatorError).toNNReal` gerçel dökümü `.toReal` olur (sonluluk gerekir — `coe_toNNReal_eq_toReal` her durumda tanımsal; kaynak yazmıyor). **[tahmin]**
5. (s. 247) `ring`: dağılım. **[tahmin]**
6. (s. 248–254) calc 2: `≤ 4·10⁶e^{180}(f(m/k) b logB) + (1+2t)x^{999} + x^{4000} + log G + x^{30}`; `grw` ile lemma 6, lemma 8, lemma 9, lemma 2 (`a=G`), lemma 10. **[kaynak]**
7. (s. 255) `≤ denominatorBudget = errorUnit/(mk)` (`le_of_hasLogBound`; örnekler kaynakta yok). **[kaynak]**

## 12. `New.Selmer.isRepOfType_one` (satır 265–286)

**Fikir.** Rank-bir (`W ≅ Unit`) iniş çifti `O` için, tüm etiketler `X − 1`, seviye `∅`, her gömmede tek sıçrama `0` alınınca, aşikâr `ℓ`-adik temsil `1` `IsRepOfType` koşullarını sağlar. Yerel koşullar, ataleti sonlu görüntülü karakterler için genel lemmadan (`μ = 1`) gelir. Lemma 13'te ana çiftin ana toplananını üretmek için.

Adımlar:
1. (s. 270–275) `h_loc A`: her `A` yerinde: `1` sonlu tiptir, sıçramaları `{0}`'dır, her `s` için `X − 1` `1(s)`'yi öldürür. **[kaynak]**
2. (s. 273–275) `simpa using localConditions_char_of_finite_image_inertia (μ = 1)`: o lemma `X − μ(s)` verir; `μ = 1` ⇒ `X − 1`; `1`'in sürekliliği; atalet görüntüsü `{1}` sonlu (`by simp`). **[tahmin]** (simpa'nın sadeleştirmesi yazmıyor)
3. (s. 276) `choose`: `h_finite, h_jumps, h_kills` fonksiyonlara ayrılır. **[kaynak]**
4. (s. 277–283) `refine { … }`: `IsRepOfType` yapısı alan alan: süreklilik `continuous_one`; **[kaynak]**
5. (s. 279) `nondeg`: iz-tekil olmama, `simp +contextual [IsTraceNondeg, trace, ext_iff]`: 1×1 birim matrisin izi 1 ≠ 0 tipinde bir koşul. **[tahmin]**
6. (s. 280) `trace_conj`: `tr 1(cγc) = tr 1(γ)`-türü eşlenik öz-dualite izi koşulu, `simp`. **[tahmin]**
7. (s. 281–282) `local_conditions`: her yerde `h_finite`, `h_jumps`, ve `IsGoodAt` ⇔ (sonlu tip ∧ ataletteki her `s`'yi `X−1` öldürür) (`isGoodAt_iff`) ile `h_kills`. **[kaynak]**
8. (s. 283–286) `labelled`: seçilmiş yerdeki ataletin etiketin kökü üzerinden etki etmesi; `X − 1 = X − C 1` yazılır, `aroots(X − C 1) = {1}` (`aroots_X_sub_C`), sonra `h_kills A s` ile `simpa`. **[tahmin]** (`labelled` alanının tam hedefi kaynakta yazmıyor)

## 13. `New.Selmer.exists_isMainSummand_mainPair` (satır 297–313)

**Fikir.** Ana çift `p = (ν, z)` için (bükmesiz) `U(1) → U(2z)` liftinin iniş çiftinde, sabit Hecke sistemi `1` için rank-bir bir ana toplanan `T` vardır. `exists_isMainSummand_of_isRepOfType` (çağrılan lemmada) uygulanır: `c ≡ X−1` lift ayarı (`isLiftSetting_mainPair`), `R = 1` tipte (lemma 12), iz koşulu `by simp` (aşikâr temsilin izi 1 = sabit sistemin değeri), ağırlık koşulu `isMainSummandWeights_mainPair`'den kaydırma hesabıyla.

Adımlar:
1. (s. 301) `obtain`: alt tip açılır, `p = ((q, j), hq)`, `hq : q.IsMainPair j`. **[kaynak]**
2. (s. 303–304) `refine exists_isMainSummand_of_isRepOfType ι (isLiftSetting_mainPair 1 hq) 1 (fun _ ↦ {0}) 1 (isRepOfType_one _) (by simp) ?_`: `b = 1`, `J ≡ {0}`, `R = 1`. **[kaynak]**
3. (s. 304, `by simp`) iz koşulu: Frobenius'lar `g`'ye yaklaşırken `ι(1) = 1 → tr 1(g) = 1`. **[tahmin]**
4. (s. 306–307) `obtain`: `hq.hasLiftRank`'tan `#RankOneIndex z = 2z` ve `2 ≤ z`. **[kaynak]**
5. (s. 308–309) `h_weight v: negWeight v − z + (2z)/2 = negWeight v` (`grind`, `q.le_negWeight v` ile). **[kaynak]** (hedef yazılı; grind'ın kullandığı gerekçe: tam sayı bölmesinde `2z/2 = z` **[tahmin]** sayılmadı, aynı adım)
6. (s. 310) `h_shift: (1 − (2z−1))/2 = 1 − z` (tam sayı, `omega`; `z ≥ 2` ile doğal çıkarma kesilmez). **[kaynak]**
7. (s. 311) `h_jump: 0 − (1 − z − s·(−c)) = z − 1 − s c` (`ring`). **[kaynak]**
8. (s. 312–313) `simpa only [...] using isMainSummandWeights_mainPair hq`: istenen hedef `IsMainSummandWeights D 1 (rankDiff) (σ ↦ {0}.map(u ↦ u − ((1 − rankDiff)/2 − ε_σ · weight)))`; `rankDiff = 2z − 1`, `#Unit = 1` ve adım 5–7 ile `{z − 1 − ε_σ c_v}`'ye indirgenir; bu tam olarak `isMainSummandWeights_mainPair`'in önermesi. **[tahmin]** (yeniden yazma sonrası hedef kaynakta yok)

## 14. `New.Selmer.range_goodLift_le_span_hasLiftHeckePolynomial` (satır 326–354)

**Fikir.** Lift uzayı `Z = range(goodLift ϑ j)`, kendi içindeki şu `y`'lerin gerdiği uzaydadır: (i) lift ayarını sağlayan bir etiket tuple'ı `c` tipinde ve `e₀`'ın görüntüsünde; (ii) `W_m` üzerindeki iyi formlarda görülen bir Hecke sistemi `q`'nun liftinin Hecke polinomuna sahip. İspat: `range_goodLift_le` (çağrılan lemmada) iyi özformların liftlerine indirger; özsistemin `W_j`'den `W_m`'ye taşınması `goodForms_inf_eigenPart_eq_bot_of_eq_bot` ile. Rolü: lemma 15 ve 18 için yayılma (span) koşulu — burada `q`, bükmeden bağımsızdır.

Adımlar:
1. (s. 340) `refine D.range_goodLift_le …`: her sistem `q`, her iyi özform `y ∈ goodForms(W_j) ∩ eigenPart(W_j, q)`, her iyi tuple `c` ve `singleLift y ∈ range(tupleIdem c)` için `singleLift y` sağdaki span'dadır göstermek yeter. **[kaynak]** (önerme `range_goodLift_le`'de)
2. (s. 341–342) `y = 0` ise `singleLift 0 = 0 ∈ span` (`simp`). **[tahmin]**
3. (s. 344) `jmax := m` (lift indeksi, `1 ≤ m` `nat_le_of_hasLogBound` ile). **[kaynak]**
4. (s. 345–346) `hq: goodForms(W_m) ∩ eigenPart(W_m, q) ≠ 0`: aksi halde `goodForms_inf_eigenPart_eq_bot_of_eq_bot` ile `W_j`'de de sıfır olur, `y ≠ 0` ile çelişki. **[kaynak]**
5. (s. 347) `obtain`: `y ∈ goodForms(W_j)`, `y ∈ eigenPart(W_j, q)`. **[kaynak]**
6. (s. 348) `h_range: singleLift y ∈ Z` (tanım gereği). **[kaynak]**
7. (s. 349–351) `h_lifts`: `singleLift y` `q`'nun liftinin Hecke polinomuna sahiptir (`hasLiftHeckePolynomial_singleLift`). **[kaynak]**
8. (s. 352–354) `subset_span ⟨…⟩`: `c` tipi, `isLiftSetting_descentPair` (lift ayarı), `range_tupleIdem_le` (`range(tupleIdem c) ≤ range(e₀)`), `q`, `hq`, `h_lifts`. Burada `typeProjection O c`'nin `groupAlgAction(tupleIdem c)` ile aynı olduğu tanımsal eşitlikle kabul ediliyor. **[tahmin]**

## 15. `New.Selmer.exists_mFoldTwist_selmerLengthLe_inv_ratio_le` (satır 377–403)

**Fikir.** Bükme teoreminin (çağrılan lemmada: `exists_mFoldTwist_hasDivisibleSelmerLengthLe`) iki aileye (rank `r` olan `R a` ve rank 1 olan `R₁ b`) uygulanması: aileler `A ⊕ B` üzerinde birleştirilir; çıkan `τ` için her kuvvet `ϑ = τ^j` yardımcı modüllü, her temsilin bükümünün Selmer grubu kısa, ve oranların ℓ-değerlemesi ≤ `e`. Son olarak "değerleme ≤ e" ⇒ "ters normu ≤ ℓ^e".

Adımlar:
1. (s. 393) `r i := SummandCoordIndex …`: sol bileşende `RowIndex`, sağda `Unit` indeks tipi. **[kaynak]**
2. (s. 394–396) `S`: `inl a ↦ R a`, `inr b ↦ R₁ b`. **[kaynak]**
3. (s. 397–398) `hS`: her `i` için `IsMainSummandLike` (`Sum.forall`). **[kaynak]** (tip uyumunun tanımsal olması **[tahmin]** sayılmadı)
4. (s. 399) `obtain ⟨τ, hτ⟩ := exists_mFoldTwist_hasDivisibleSelmerLengthLe D ℓ ι hS`. **[kaynak]**
5. (s. 400) `refine ⟨τ, fun j ↦ ?_⟩`. **[kaynak]**
6. (s. 401) `obtain ⟨h_aux, h_divisible, h_ratio⟩ := hτ j`. **[kaynak]**
7. (s. 402–403) dört bileşen: `h_aux`; `h_divisible (inl a)`, `h_divisible (inr b)`; oran: `v_ℓ(ι(ratio)) ≤ e ⇒ ‖ι(ratio⁻¹)‖ ≤ exp(e log ℓ)` (`norm_inv_le_exp_of_ellVal_le`). Not: sonuç `‖ι.ιℓ (ratio)⁻¹‖`, lemma `ιℓ(x⁻¹)` verir; eşleşme tanımsal. **[kaynak]**

## 16. `New.Selmer.denominatorLe_range_goodLift` (satır 415–434)

**Fikir.** Bükme yardımcı (`IsAuxTwist`, ramifikasyon ≤ e) ve `W_m`'deki her özsistem `q`'nun (bükmesiz iniş çiftinde) Selmer'i kısa bir ana toplananı varsa, `Z = range(goodLift ϑ j)` için `DenominatorLe` üssü `clearingBound·log ℓ` ile sağlanır. Asıl mekanizma çağrılan lemmada (`denominatorLe_clearingBound`); burada yalnız `Z`'nin `IsLiftGenerator`'larca gerildiği gösterilir.

Adımlar:
1. (s. 426–428) `h_char: u1Char(descentPair ϑ j) = u1Char(descentPair 1 j) · ϑ.toAutChar` (`simp [descentPair, liftChar, …]`). **[kaynak]** (simp'in açtığı karakter çarpımı **[tahmin]** sayılmadı)
2. (s. 429–430) `refine denominatorLe_clearingBound ι ϑ h_aux (lemma14.trans (span_mono ?_))`: lemma 14'ün kümesinin `IsLiftGenerator` kümesinin alt kümesi olduğunu göstermek yeter. **[kaynak]**
3. (s. 431) `rintro`: `y`, `y ∈ Z`, etiket koşulu, `q`, `hq`, `h_lifts`. **[kaynak]**
4. (s. 432) `obtain ⟨R, hR, h_selmer⟩ := h_summand q hq`. **[kaynak]**
5. (s. 434) `IsLiftGenerator` alanları: `mem`, `exists_type`, `z = q`, `h_lifts`, `R`, `V = descentPair 1 j`, `hR`, `h_char`, `h_selmer`. **[kaynak]**

## 17. `New.Selmer.denominatorLe_span_trivialLift` (satır 444–464)

**Fikir.** Ana çift `p` için `ℂ·trivialLift` doğrusunda, etiket idempotenti `tupleIdem(X−1)` ile `DenominatorLe` (üs `clearingBound·log ℓ`). Yine `denominatorLe_clearingBound` (çağrılan lemmada); `trivialLift`'in tek başına bir lift üreteci olduğu gösterilir.

Adımlar:
1. (s. 455–457) `h_char: u1Char(lValueData ϑ) = u1Char(lValueData 1) · ϑ.toAutChar` (`simp`). **[kaynak]**
2. (s. 458) `refine denominatorLe_clearingBound ι ϑ h_aux (span_mono (singleton_subset_iff ?_))`: `trivialLift` bir `IsLiftGenerator`. **[kaynak]**
3. (s. 460–462) alanlar: `mem_span_singleton_self`; `c ≡ X−1`; `isLiftSetting_mainPair ϑ hp`; `range ≤ range` (`le_rfl`); sistem `1`; `hasLiftHeckePolynomial_trivialLift`; `R`, `hR`, `h_char`, `h_selmer`. **[kaynak]**
4. (s. 464) kalan `?_`: `trivialLift ∈ range(typeProjection(X−1))`, `convert trivialLift_mem_range_typeProjection ϑ hp` (iki `DecidableEq` örneği yalnız önermesel olarak eşit; kaynak yorumu s. 463). **[tahmin]** (convert'in ürettiği eşitlik yan hedefleri yazmıyor)

## 18. `New.Selmer.exists_mFoldTwist_hasDenominatorsLe` (satır 475–512)

**Fikir.** Bir asal ℓ ve `ι` için: sonlu çoklukta ana toplanan seçilir — her `j` ve `W_m`'deki her özsistem için (rank r), her ana çift için (rank 1). Lemma 15 bunların hepsine aynı anda uyan bir `τ` verir. Sonra: `normQ` ℓ'ye asal; oranlar küçük; ve her `j` için `HasDenominatorsLe` — lift uzayı kısmı lemma 16 + lemma 1, ana çift kısmı lemma 17 + `norm_inner_starProjection_le` (sınıf sayısı ℓ-parçası katkısıyla).

Adımlar:
1. (s. 485–486) `systems := {q | goodForms(W_m) ∩ eigenPart(W_m, q) ≠ 0}`. **[kaynak]**
2. (s. 487) `systems` sonlu (`finite_setOf_inf_eigenPart_ne_bot`). **[kaynak]**
3. (s. 488–490) `h_summands`: her `(j, q)` için rank-r ana toplanan `T` (`exists_isMainSummand_descentPair`). **[kaynak]**
4. (s. 491) `choose R hR`. **[kaynak]**
5. (s. 492) `choose R₁ hR₁` lemma 13'ten (her ana çift için). **[kaynak]**
6. (s. 493–494) lemma 15, `A = LiftIndex × systems`, `B = ana çiftler`; `IsMainSummandLike` = `IsMainSummand`'ın sol bileşeni. **[kaynak]**
7. (s. 496) `choose h_aux h_selmer h_selmer₁ h_ratio`. **[kaynak]**
8. (s. 497–499) `h_coprime: gcd(ℓ, normQ τ) = 1`: `j = 1` için `IsAuxTwist`'in ilk bileşeni `IsAuxiliary(badPlaces, Q)`; `coprime_prod_q_of_isAuxiliary`'nin sol bileşeni. `τ.normQ = ∏_{w∈Q} N(w)` ve `(τ^1).Q = τ.Q` tanımsal kabul edilir. **[tahmin]**
9. (s. 500–503) `h_lifts j`: `DenominatorLe` lift uzayı için, lemma 16 ile, `R(j,q)`, `hR`, `h_selmer`. **[kaynak]**
10. (s. 504–506) `h_free`: `U(1)` üzerinde `chosenLevel`'da tüm sınıf otomorfizm grupları aşikâr (`classAut_eq_bot_of_le_chosenLevel`, `#Unit = 1 ≤ 2 D.n m`). **[kaynak]**
11. (s. 507) `refine ⟨τ, h_coprime, h_ratio, fun j ↦ ⟨?_, …⟩⟩`. **[kaynak]**
12. (s. 508) `ClearsProjection`: lemma 1 ile `β = clearingBound log ℓ ≤ β' = β + v_ℓ(#StdClasses) log ℓ` (`le_add_of_nonneg_right`, `positivity`: `v·log ℓ ≥ 0`). **[kaynak]** (`positivity` yan hedefi **[tahmin]** sayılmadı)
13. (s. 510–511) `h_line`: ana çift doğrusu için `DenominatorLe` (lemma 17). **[kaynak]**
14. (s. 512) `norm_inner_starProjection_le`: `‖ι⟨pr Ξ, pr Ξ'⟩‖ ≤ exp(β + v_ℓ(#StdClasses(Y.chosenLevel)) log ℓ)`; `Y.chosenLevel = D.chosenLevel` eşleşmesi tanımsal olmalı (`h_free` doğrudan veriliyor). **[tahmin]**

## 19. `New.exists_isRegularFamily` (satır 517–535)

**Fikir.** Dosyanın sonucu. Her `κ = (ℓ, ι)` için lemma 18'den bir `τ` seçilir (`choose`); `twistError` ihmal edilebilir ve `x^{999} ≤ x₁` olduğundan oran ailesinin yüksekliği ≤ `x₁` (`HeightLe.of_le`); payda sınırları lemma 11 ile bütçeye sığar.

Adımlar:
1. (s. 519–526) `h_twist κ`: lemma 18'in `κ` için önermesi (`ThePrime κ.1` örneği kurularak, `PadicIso` = `⟨κ.2⟩`). **[kaynak]**
2. (s. 527) `choose θ h_coprime h_ratio h_denominators`. **[kaynak]**
3. (s. 529–530) `h_error T: Σ_{l∈T} twistError l · log l ≤ x₁`: lemma 8 (`≤ x^{999}`), sonra `x^{999} ≤ x₁` (`le_of_hasLogBound`). **[kaynak]**
4. (s. 531–532) `coprime := h_coprime`. **[kaynak]**
5. (s. 533) `height_le`: `HeightLe.of_le` (e l = twistError l · log l; her κ için `‖κ.2(ratio⁻¹)‖ ≤ exp(e κ.1)`). **[kaynak]**
6. (s. 534–535) `exists_denominator_bound j`: `γ ℓ = clearingBound·log ℓ + v_ℓ(#StdClasses) log ℓ`; `sum_le` lemma 11 (ifade `Σ(clearingBound·log l + v·log l)` biçiminde, eşleşme tanımsal); `hasDenominatorsLe κ := h_denominators κ j`. **[kaynak]**

---

## Dış lemmalar tablosu

| Ad | Dosya:satır | Önermenin matematik karşılığı | Kullanım |
|---|---|---|---|
| `Data.card_rowIndex` | New/UpperBound/Objects/LabelsAndIndexTypes.lean:275 | `#RowIndex = r` | L1 adım 4 |
| `Data.k_add_t_add_one_le_halfGap` | New/Reduction/Data/Magnitudes.lean:605 | `k + t + 1 ≤ h` | L4 adım 1 |
| `Data.le_of_hasLogBound` | New/Reduction/Data/Magnitudes.lean:405 | `|F| ≤ e^l`, `e^{l'} ≤ G`, `l < l'` (örnekler) ⇒ `F ≤ G` | L6, L7, L8, L9, L11, L19 |
| `Data.nat_le_of_hasLogBound` | New/Reduction/Data/Magnitudes.lean:411 | doğal sayılar için aynı: `A ≤ B` | L10, L14, L18 |
| `oddClassBound_le` | New/Congruences/FirstOrder/TraceRelations.lean:82 | `oddClassBound D ≤ 2^{4(N+t+3)^{27}} · h_E` | L7 adım 2 |
| `Data.log_classNumber_le` | New/Reduction/Data/Sizes.lean:161 | `log h_E ≤ x^{30}` | L7 adım 4 |
| `denominatorError_eq_natCast` | bulunamadı (depoda `lemma/theorem` olarak grep sonucu yok) | (adından: `denominatorError D l` bir doğal sayının dökümüdür) | L9 adım 6 |
| `Data.card_stdClasses_le_exp` | New/UpperBound/Size/Estimates.lean:303 | `principalLevel(π_M π_N) ≤ K`, `#n ≤ D.n m` ⇒ `#StdClasses(K) ≤ exp(x^{30})` | L10 adım 2 |
| `Data.principalLevel_le_chosenLevel` | New/UpperBound/Objects/LiftChains.lean:510 | `π_M | a` ⇒ `principalLevel(a) ≤ chosenLevel` | L10 adım 2 |
| `localConditions_char_of_finite_image_inertia` | Lib/PadicHodge/Characters.lean:993 | `μ` sürekli, atalet görüntüsü sonlu ⇒ skaler karakter `r = μ`: sonlu tip, tek sıçrama 0, her `s` `X − μ(s)` ile öldürülür | L12 adım 2 |
| `isGoodAt_iff` | Lib/PadicHodge/Characters.lean:255 | `IsGoodAt r A ⇔ sonlu tip ∧ ∀ s ∈ atalet, X−1 s'yi öldürür` | L12 adım 7 |
| `exists_isMainSummand_of_isRepOfType` | New/Congruences/GaloisRepresentations/RowsFromEigensystems.lean:391 | `IsLiftSetting O c 1`, `R` tipte (etiket c, sıçrama J, boş seviye), `tr R(g) = lim ι(b_v(1))` Frobenius'lar boyunca, kaydırılmış sıçramalar `IsMainSummandWeights` ⇒ `∃ T, IsMainSummand O b T` | L13 adım 2 |
| `isLiftSetting_mainPair` | New/Congruences/GaloisRepresentations/AttachedRepresentations.lean:123 | ana çift `p`, bükme `ϑ`: `lValueData ϑ`'nın iniş çifti tüm etiketler `X−1` ile `ϑ` için lift ayarı | L13, L17 |
| `isMainSummandWeights_mainPair` | RowsFromEigensystems.lean:202 | `IsMainSummandWeights D 1 (2z−1) (σ ↦ {z − 1 − ε_σ c_v})` | L13 adım 8 |
| `Data.range_goodLift_le` | New/Determinant/Chain/NormOfChain.lean:499 | `N`, tüple idempotentinin görüntüsüne düşen her iyi özformun liftini içeriyorsa `range(goodLift ϑ j) ≤ N` | L14 adım 1 |
| `Data.goodForms_inf_eigenPart_eq_bot_of_eq_bot` | New/Spanning/Multiplicities/EqualMultiplicities.lean:398 | `q` `V'`'nün iyi formlarında görülmüyorsa `V`'ninkilerde de görülmez | L14 adım 4 |
| `Data.hasLiftHeckePolynomial_singleLift` | New/Determinant/Norms/AdjointThetaLift.lean:1030 | `y ∈ eigenPart(W_j, p)` ⇒ `singleLift y` bölünen yerlerde `p`'nin liftinin Hecke polinomuna sahip (q-Pochhammer × rank r polinomu) | L14 adım 7 |
| `isLiftSetting_descentPair` | AttachedRepresentations.lean:81 | iyi tuple ailesi `c` ⇒ `IsLiftSetting(descentPair ϑ j, c, ϑ)` | L14 adım 8 |
| `Data.range_tupleIdem_le` | NormOfChain.lean:454 | `c` iyi ⇒ `range f(tupleIdem c) ≤ range f(e₀)` | L14 adım 8 |
| `exists_mFoldTwist_hasDivisibleSelmerLengthLe` | New/Congruences/Selmer/TwistingTheorem.lean:370 | Bükme teoremi: sonlu çoklukta `IsMainSummandLike` `R i` için `∃ τ` m-katlı bükme, her `ξ = τ^j`: `IsAuxTwist(badPlaces, Q, ψ, e)`, her `i` için Selmer uzunluğu ≤ e, her ramifiye `p`, `s` için `v_ℓ(ι ratio) ≤ e` | L15 adım 4 |
| `norm_inv_le_exp_of_ellVal_le` | TwistingTheorem.lean:55 | `v_ℓ(ιx) ≤ c` ⇒ `‖ι(x⁻¹)‖ ≤ exp(c log ℓ)` | L15 adım 7 |
| `denominatorLe_clearingBound` | New/Congruences/FirstOrder/DenominatorBound.lean:1321 | `IsAuxTwist` ve `Z ≤ span{IsLiftGenerator}` ⇒ `DenominatorLe ι O E Z (clearingBound·log ℓ)` | L16, L17 |
| `toAutChar_one_and_toTwist_one_and_Q_one` | New/Determinant/Twist/FitTwists.lean:69 | aşikâr bükmenin karakteri 1, m-katlı 1'in bükmesi 1, modülü ∅ | L16, L17 adım 1 |
| `LValueData.hasLiftHeckePolynomial_trivialLift` | New/OneLift/HeckeValues/CharacterLiftNorm.lean:215 | `trivialLift` aşikâr sistemin liftinin Hecke polinomuna sahip | L17 adım 3 |
| `trivialLift_mem_range_typeProjection` | AttachedRepresentations.lean:151 | `trivialLift ∈ range(typeProjection(X−1))` | L17 adım 4 |
| `Data.finite_setOf_inf_eigenPart_ne_bot` | New/Spanning/Multiplicities/HeckeEigensystems.lean:438 | sonlu boyutta yalnız sonlu çok özsistem görülür | L18 adım 2 |
| `exists_isMainSummand_descentPair` | RowsFromEigensystems.lean:480 | `p` `W_m` iyi formlarında görülüyorsa her `j` için `∃ T` rank r, `IsMainSummand(descentPair 1 j, p, T)` | L18 adım 3 |
| `coprime_prod_q_of_isAuxiliary` | New/Congruences/Selmer/ClassSums.lean:390 | `IsAuxiliary(badPlaces, I)` ⇒ `gcd(ℓ, ∏N(w)) = 1` ∧ `gcd(MN, ∏N(w)) = 1` | L18 adım 8 |
| `Data.classAut_eq_bot_of_le_chosenLevel` | LiftChains.lean:535 | `K ≤ chosenLevel`, `#n ≤ 2 D.n m` ⇒ tüm `classAut(K, g) = 1` | L18 adım 10 |
| `Selmer.DenominatorLe.norm_inner_starProjection_le` | New/OneLift/HeckeValues/CentralAction.lean:324 | doğru için `DenominatorLe β`, stabilizatörler aşikâr, `Ξ, Ξ'` test formu ⇒ `‖ι⟨prΞ, prΞ'⟩‖ ≤ exp(β + v_ℓ(#StdClasses) log ℓ)` | L18 adım 14 |
| `HeightLe.of_le` | New/Reduction/Lattices/Heights.lean:125 | `Σ_T e l ≤ c` ve `‖ι(y ι)‖ ≤ exp(e ι.prime)` ⇒ `HeightLe c y` | L19 adım 5 |
| `Nat.factorization_def`, `Real.log_nat_eq_sum_factorization`, `Finsupp.sum_of_support_subset`, `Real.log_of_nat_eq_posLog`, `posLog_le_posLog`, `Real.log_le_self`, `sum_le_hasSum`, `hasSum_coe_mul_geometric_of_norm_lt_one`, `prod_le_pow_card`, `Nat.pow_le_pow_right/left`, `Nat.card_Ioc`, `Real.log_mul`, `Real.log_pow`, `Real.log_le_iff_le_exp`, `Polynomial.aroots_X_sub_C`, `subset_span`, `span_mono` | bulunamadı (Mathlib; depoda yok) | standart: `v_p(n) = fact n p`; `log n = Σ fact n p · log p`; destek üst kümesine toplam; `log = posLog` doğallarda; monotonluk; `log x ≤ x`; kısmi toplam ≤ toplam; `Σ n qⁿ = q/(1−q)²`; çarpım ≤ max^kardinal; kuvvet monotonluğu; `#(a,b] = b − a`; log kuralları; `aroots(X − C a) = {a}`; span özellikleri | L2, L3, L4, L7, L10, L12, L14, L17 |

## Açıklayamadığım adımlar

- L9 adım 6 / L11 adım 4: `denominatorError_eq_natCast` lemmasının önermesi depoda grep ile bulunamadı (muhtemelen `TraceRelations.lean` içinde farklı bir bildirimle). `denominatorError`'ın sonlu (≠ ∞) olduğu bu lemmaya dayanıyor; L11'deki `toNNReal → toReal` geçişi bunun dolaylı sonucu.
- `le_of_hasLogBound` çağrılarının (L6, L7, L8, L9, L11, L19) her birinde hangi `HasLogUpper`/`HasLogLower` örneklerinin ve hangi `l < l'` ölçeğinin kullanıldığı kaynakta yazmıyor; ölçek eşitsizliklerinin içeriği açıklanamadı.
- L12 adım 5–6 (`nondeg`, `trace_conj`) ve adım 8 (`labelled`): `IsRepOfType` alanlarının tam önermeleri okunmadı (gövde/ tanım dışı); yalnız tahmin.
- L18 adım 14: `Y.chosenLevel` ile `D.chosenLevel`'ın eşleşmesi kaynakta görünmüyor.

## Galois/Selmer tarafının bu dosyadaki işi (özet)

1. **Ana toplananların varlığı.** Lift uzayının her özsistemi için rank-r ana toplanan `exists_isMainSummand_descentPair`'den (çağrılan lemmada; L18 s. 488–490), ana çiftler için rank-1 ana toplanan aşikâr temsilden kurulur (L12 `isRepOfType_one`, s. 265–286; L13 `exists_isMainSummand_mainPair`, s. 297–313). Rank-1 durumunda asıl iş, tip ve ağırlık koşullarının denetimi; ana toplananın inşası `exists_isMainSummand_of_isRepOfType`'ta (çağrılan lemmada).
2. **Sonluluk.** Özsistemler sonlu (`finite_setOf_inf_eigenPart_ne_bot`, L18 s. 487) ve bükmeden bağımsız (L14 s. 326–354: özsistem `W_m` iyi formlarında yaşar). Bu, tek bir bükmenin hepsine birden seçilebilmesini sağlar.
3. **Bükme (Selmer düşürme).** Bütün ana toplananlar için aynı anda Selmer uzunluğu ≤ `twistError`, yardımcı ramifikasyon ve küçük L-oran değerlemesi veren `τ`: `exists_mFoldTwist_hasDivisibleSelmerLengthLe` (çağrılan lemmada; L15 s. 399). Bu dosya yalnız aileleri `A ⊕ B`'de birleştirir ve değerleme sınırını norm sınırına çevirir (L15 s. 393–403).
4. **Selmer → payda.** Kısa Selmer grupları ve lift üreteçlerinin yayılması ⇒ izdüşüm paydası `ℓ^{clearingBound}` per boyut/rank: `denominatorLe_clearingBound` (çağrılan lemmada; L16 s. 429, L17 s. 458). Bu dosya yalnız `IsLiftGenerator` alanlarını doldurur (L16 s. 431–434, L17 s. 460–464).
5. **Asal başına toplu sonuç.** `HasDenominatorsLe` (L18 s. 507–512): lift uzayı kısmı L1 ile, ana çift doğrusu kısmı `norm_inner_starProjection_le` (çağrılan lemmada) ile ve `#StdClasses`'ın ℓ-parçası kadar kayıpla.
6. **Asallar üzerinden toplama (bu dosyada yapılan analitik iş).** `twistError`, `denominatorError`, `oddClassBound` ve `#StdClasses` değerlemeleri ihmal edilebilir (L7–L10, s. 158–223); yerel kayıp `4·10⁶e^{180} f (m/k) b logB` (L5–L6, s. 109–151); toplam `≤ denominatorBudget` (L11, s. 232–255). Hepsi tek araç L2'ye (`Σ v_l(a) log l ≤ log b`) ve ölçek varsayımlarına (`le_of_hasLogBound`) dayanır.
7. **Sonuç.** `exists_isRegularFamily` (L19, s. 517–535): her `(ℓ, ι)` için seçilen bükme ailesi düzenli — modül ℓ'ye asal, oranların yüksekliği ≤ `x₁`, paydalar bütçede.

Sayım: 19 lemma/teorem, 122 adım, 33 [tahmin] etiketli adım.
