---
layout: evidence
title: "Teorem C — `LongForms.lean` ispat metni"
lang: tr
---

# Teorem C — `LongForms.lean` ispat metni

Kaynak: `grh/src/New/Determinant/Twist/LongForms.lean` (250 satır).

## Dosyanın başındaki açıklama (satır 7–29), özet
Teorem C (`integral_forms_long`): hedef uzayın neredeyse tamamını geren bir hedef form ailesi için **kovolüm + 2·indeks** alttan sınırlıdır. Hedef formlar bir *bükülmüş kafes* (twisted lattice) oluşturur ve sınır `TwistedLattice.covolume_add_index_nonneg`'den dört girdiyle çıkar: (i) bir aileyi bazise tamamlayan yardımcı formlar, (ii) bükümler ailesi ξ_ι, (iii) Θ_ξ kaldırmalarının birebirliği, (iv) Z(1)/Z(ξ_ι) yüksekliği.
Gösterim: d = `D.targetDim`, Y₀ = `D.spaceY 0`; x, x₁, b, a, m, k, t, f, `D`'nin sayıları; aralarındaki eşitsizlikler `le_of_hasLogBound`'dan gelir. Z(ξ) = det(Θ_ξ* Θ_ξ) (`chainDeterminant`), Z_j(ξ^j) (`liftDeterminant`); `HeightLe c y`: ι = (l, ℂ ≃ ℚ̄_l) ile indisli ailenin yüksekliği ≤ c; `HasSmallRatios θ`: Nm Q(ξ_ι) l'ye asal ve Hecke oranlarının terslerinin yüksekliği ≤ x₁.

Not: `IsAuxiliaryForm` (43–50) bir yapı tanımıdır, ispatı yoktur: y, γ için yardımcıdır ⇔ (a) l ∤ Nm Q(ϑ) ise γ(ϑ)·Θ_ϑ y ι-tamsal, (b) her σ ∈ Aut(ℂ) için ‖σ(Θ₁ y)‖² ≤ exp(2x₁²b²).

---

## 1. `exists_span_isAuxiliaryForm_eq_top` (satır 59–101)

**Önerme.** ∃ e ∈ ℤ, γ: MFoldTwist → ℂ öyle ki γ(ϑ) ≠ 0, γ(1) = 1, |γ(ϑ)| = Nm Q(ϑ)^{e/2} · ∏_{i,j<m} turnRatio_{ij}(ϑ), ve γ için yardımcı formlar hedef uzayı gerer.

**Fikir.** Y₀ üzerinde kısa kaldırmalı ve tamsal, Y₀'ı geren formlar ile skalerler c(ϑ) hazırdır (`exists_span_short_lifts_eq_top`). γ = c(ϑ)/c(1) olarak normalize edilir; |γ| formülü "norm kuvvetine kadar mutlak değer" özelliğinden gelir. Hedefe örten izdüşüm `goodProjTranslate 1` geren kümeyi geren kümeye taşır; tamsallığı korur ve normu en çok exp(x^99) çarpanıyla büyütür; x^99 + x^202 b² ≤ 2x₁²b² ile sınır tamamlanır.

**Adımlar.**
1. (69) c: MFoldTwist → ℂˣ alınır; |c| norm-kuvvetine-kadar F = ∏∏ turnRatio; ve S = {ψ ∈ Y₀ : ∀ϑ, l ∤ Nm Q(ϑ) ⇒ (c(ϑ)/c(1))·Θ_ϑ ψ tamsal; ∀σ,g weylNorm²(σ∘Θ₁ψ(g)) ≤ exp(x^202 b²)} kümesi Y₀'ı gerer. **[kaynak]**
2. (70) F := ∏_{i<m}∏_{j<m} turnRatio_{ij} (fonksiyonların çarpımı). **[kaynak]**
3. (71–73) F(ϑ) = ∏∏ turnRatio_{ij}(ϑ) (noktasal çarpım; `simp`). **[kaynak]**
4. (74–77) F(1) = 1: her turnRatio_{ij} ramifiye oran olduğundan 1'de değeri 1. **[kaynak]**
5. (78–81) ∀ϑ, F(ϑ) ≥ 0: ramifiye oranlar negatif değil, çarpımları da. **[kaynak]**
6. (82–84) ∃e ∈ ℤ, |c(ϑ)/c(1)| = Nm Q(ϑ)^{e/2}·F(ϑ) (`exists_norm_div_eq`, c(1) ≠ 0). **[kaynak]**
7. (85–87) Aynı eşitlik F açılmış halde (`rw [he, hF]`). **[kaynak]**
8. (88–90) Tanıklar: e, γ(ϑ) = c(ϑ)/c(1); γ ≠ 0 (sıfırdan farklıların bölümü), γ(1) = c(1)/c(1) = 1, norm formülü; geriye germe kalır. **[kaynak]**
9. (92–93) goodProjTranslate 1'in ⊤ görüntüsü ⊤'dur (izdüşüm sıfırdan farklı skaler × özdeşlik; `simp`). Ara hedef: range(skaler·id) = ⊤. **[tahmin]**
10. (94) h_span ve f(span S) = span(f''S) ile: span(goodProjTranslate 1 '' S) = ⊤. **[kaynak]**
11. (95) Monotonluk: goodProjTranslate 1 '' S ⊆ {yardımcı formlar} göstermek yeter. **[kaynak]**
12. (96) Görüntüdeki eleman goodProjTranslate 1 (ψ), ψ ∈ S (h_int, h_short). **[kaynak]**
13. (97–98) x^99 + x^202 b² ≤ 2x₁² b² (`le_of_hasLogBound`). **[kaynak]**
14. (99) Yardımcılık iki koşula ayrılır. **[kaynak]**
15. (100) Tamsallık: (c(ϑ)/c(1))Θ_ϑ ψ tamsal ⇒ izdüşümün kaldırması da tamsal. **[kaynak]**
16. (101) ‖σ Θ₁(proj ψ)‖² ≤ exp(x^99 + x^202 b²) ≤ exp(2x₁²b²). **[kaynak]**

## 2. `HasSmallRatios.heightLe_inv_rpow_mul_prod_turnRatio` (satır 108–115)

**Önerme.** θ küçük oranlıysa (Nm Q(ξ_ι)^{e/2}·∏_{i,j<m} turnRatio_{ij}(ξ_ι))^{-1} ailesinin yüksekliği ≤ m²·t·x₁.

**Fikir.** Genel lemma `heightLe_inv_rpow_mul_prod` s = range m × range m üzerinde uygulanır: #s = m·m; çift çarpım, çarpım kümesi üzerindeki çarpıma eşittir.

1. (113–114) Genel lemmadan yükseklik ≤ #(range m × range m)·t·x₁, sonra `mono`. **[kaynak]**
2. (114, `by simp`) #(range m × range m)·(t x₁) = m·m·(t x₁). **[tahmin]**
3. (115) ∏_{(i,j)∈s} = ∏_i ∏_j (`prod_product`). **[tahmin]**

## 3. `mul_completion_cost_le` (satır 120–131)

**Önerme.** n ≥ (1 − 4/b²)d ve d = n + n' ise n'(2x₁²b² + b) ≤ d·b.

**Fikir.** n' ≤ 4d/b²; maliyetteki b² sadeleşir ve 4(2x₁² + b^{-1}) ≤ b.

1. (124) b > 0. **[kaynak]**
2. (125) d = n + n' (gerçel sayılarda). **[kaynak]**
3. (126) n' ≤ (4/b²)d (`linarith`). **[kaynak]**
4. (127) 4(2x₁² + b^{-1}) ≤ b. **[kaynak]**
5. (128–129) n'(2x₁²b²+b) ≤ (4/b²)d(2x₁²b²+b) (`gcongr`). **[kaynak]**
6. (130) = d·4(2x₁² + b^{-1}) (`field`). **[kaynak]**
7. (131) ≤ d·b (`gcongr`). **[kaynak]**

## 4. `exists_hasSmallRatios_heightLe_liftDeterminant_div` (satır 139–151)

**Önerme.** ∃θ küçük oranlı, ∀ 1≤j≤m: Z_j(1)/Z_j(ξ_ι^j) ailesinin yüksekliği ≤ d(f a log⁴b / m − k·directionAmount).

**Fikir.** Herhangi bir düzenli aile işe yarar; onun tek-kaldırma sınırı d·k(log b · denominatorBudget − directionAmount)'tır ve k·log b·denominatorBudget = f a log⁴b / m.

1. (144) Düzenli aile θ alınır. **[kaynak]**
2. (145) θ küçük oranlıdır; j ∈ [1,m] için yükseklik kalır. **[kaynak]**
3. (146) k ≠ 0. **[kaynak]**
4. (147–149) k·(log b·denominatorBudget) = f a log⁴b/m (tanımlar açılır, `field_simp`). **[kaynak]**
5. (150) Hedef d·k(log b·denominatorBudget − directionAmount) biçimine yazılır (dağılma). **[tahmin]**
6. (151) `heightLe_liftDeterminant_ratio`. **[kaynak]**

## 5. `exists_chainDeterminant_one_div_eq` (satır 162–172)

**Önerme.** ∃e, ∀ϑ: Z(1)/Z(ϑ) = (Nm Q(ϑ)^{e/2}·∏_{0<i<j≤m} quotientRatio_{ij}(ϑ))^{-d} · ∏_{j=1}^m Z_j(1)/Z_j(ϑ).

**Fikir.** Z(ϑ)/Z(1) için bilinen çarpanlaşma ters çevrilir.

1. (168) e ve ∀ϑ: Z(ϑ)>0, Z_j(ϑ)>0, Z(ϑ)/Z(1) = s(ϑ)^d·∏ Z_j(ϑ)/Z_j(1). **[kaynak]**
2. (169) Tanık e; ϑ sabitlenir. **[kaynak]**
3. (170) Yalnız oran eşitliği alınır. **[kaynak]**
4. (171) Z(1)/Z(ϑ) = (Z(ϑ)/Z(1))^{-1} = (s^{-1})^d·∏(Z_j(ϑ)/Z_j(1))^{-1}. **[tahmin]**
5. (172) (a/b)^{-1} = b/a ile sonuç. **[tahmin]**

## 6. `heightLe_chainDeterminant_one_div` (satır 180–204)

**Önerme.** θ küçük oranlı ve ∀j, Z_j(1)/Z_j(ξ_ι) yüksekliği ≤ d(f a log⁴b/m − k·dirAmt) ise Z(1)/Z(ξ_ι) yüksekliği ≤ d(b + f a log⁴b − mainAmount).

**Fikir.** Lemma 5'teki çarpanlaşmanın faktörlerinin yükseklikleri toplanır: skalerin tersi ≤ b (d. kuvvet ⇒ d·b); tek kaldırmalar toplamı m·d(f a log⁴b/m − k dirAmt) = d(f a log⁴b − mainAmount).

1. (187) Çarpanlaşma (e, h_factor). **[kaynak]**
2. (188–189) scalar(ϑ) := Nm Q(ϑ)^{e/2}·∏ quotientRatio_{ij}(ϑ). **[kaynak]**
3. (193) m·m·(t x₁) ≤ b. **[kaynak]**
4. (192, 194) scalar(ξ_ι)^{-1} yüksekliği ≤ b (`heightLe_inv_rpow_mul_prod_quotientRatio` + mono). **[kaynak]**
5. (199) m ≠ 0. **[kaynak]**
6. (196, 200) ∏_{j=1}^m (Z_j(1)/Z_j(ξ_ι)) yüksekliği ≤ ∑_j d(…) (`HeightLe.prod`), eşitlikle mono. **[kaynak]**
7. (201) ∑_{j∈[1,m]} sabit = m·d(f a log⁴b/m − k dirAmt); mainAmount = m k dirAmt açılır. **[tahmin]**
8. (202) m·d(f a log⁴b/m − k dirAmt) = d(f a log⁴b − m k dirAmt) (`field_simp`). **[tahmin]**
9. (203) (scalar^{-1})^d·∏ yüksekliği ≤ d·b + d(f a log⁴b − mainAmount) = d(b + f a log⁴b − mainAmount) (`pow`, `mul`, `ring`). **[tahmin]**
10. (203) Ailelerin noktasal eşitliği istenir. **[kaynak]**
11. (204) h_factor ile Z(1)/Z(ξ_ι) = (scalar^{-1})^d·∏… noktasal. **[tahmin]**

## 7. `integral_forms_long` — Teorem C (satır 214–248)

**Önerme.** y_1,…,y_n bağımsız, n ≥ (1 − 4/b²)d, indeks ≤ δ, kovolüm ≤ c ise d(mainAmount − 3 f a log⁴b) ≤ c + 2δ.

**Fikir.** Bükümler θ ve yardımcı formlar (γ) seçilir; y yardımcı formlarla (z) bazise tamamlanır. Bükülmüş kafes eşitsizliği 0 ≤ c + 2δ + n'(2x₁²b² + b) + d(b + f a log⁴b − mainAmount) verir. Tamamlama maliyeti ≤ d·b ve b ≤ f a log⁴b; iki d·b terimi hataya katılır, `linarith` bitirir.

1. (219) θ küçük oranlı, tek kaldırma sınırlarıyla (Lemma 4). **[kaynak]**
2. (220) e, γ: γ ≠ 0, |γ| formülü, yardımcılar gerer (Lemma 1). **[kaynak]**
3. (221) z: Fin n' → yardımcı formlar, (y,z) bağımsız, d = n + n'. **[kaynak]**
4. (222) Her z_i yardımcıdır. **[kaynak]**
5. (223–225) l ∤ Nm Q(ϑ) ⇒ γ(ϑ)Θ_ϑ z_i ι-tamsal. **[kaynak]**
6. (226–228) kafes normu ‖σ z_i‖² = ‖σΘ₁ z_i‖² ≤ exp(2x₁²b²). **[kaynak]**
7. (231) 2·m·m·t·x₁ ≤ b. **[kaynak]**
8. (230, 232–233) |γ(ξ_ι)|^{-2} yüksekliği ≤ b: Lemma 2'nin karesi (≤ 2m²t x₁), mono. **[kaynak]**
9. (234) |γ(ξ_ι)|^{-2} = ((Nm Q^{e/2}·∏ turnRatio)^{-1})² (hγ_norm, inv_pow). **[tahmin]**
10. (235–237) vol(1)/vol(ξ_ι) = Z(1)/Z(ξ_ι) (`volume_targetLattice`). **[tahmin]**
11. (238) Yükseklik ≤ d(b + f a log⁴b − mainAmount) (Lemma 6). **[kaynak]**
12. (241) `injective_lift_targetLattice`: her Θ_ϑ birebir; `hθ.coprime`: θ ι, ι'nin asalı için izinli. **[kaynak]**
13. (239–242) 0 ≤ c + 2δ + n'(2x₁²b² + b) + d(b + f a log⁴b − mainAmount) (`covolume_add_index_nonneg`, b_short = 2x₁²b², b_denom = b). **[kaynak]**
14. (243–244) n'(2x₁²b² + b) ≤ d·b (Lemma 3). **[kaynak]**
15. (246–247) d·b ≤ d·f a log⁴b. **[kaynak]**
16. (248) Doğrusal birleşim: c + 2δ ≥ d·mainAmount − d f a log⁴b − 2d·b ≥ d(mainAmount − 3 f a log⁴b) (`linarith`; hedef teoremin önermesi). **[kaynak]**

---

## Çağrılan dış lemmalar

| Ad | Önerme (matematik) | Kullanım |
|---|---|---|
| `exists_span_short_lifts_eq_top` | ∃c: büküm→ℂˣ, |c| norm-kuvvetine-kadar ∏∏turnRatio; (c(ϑ)/c(1))Θ_ϑψ tamsal ve weylNorm² ≤ exp(x^202 b²) olan ψ'ler Y₀'ı gerer | L1 adım 1 |
| `HasAbsUpToNormPower.exists_norm_div_eq` | f(1)=1, f≥0, c(1)≠0 ⇒ ∃e, |c(ϑ)/c(1)| = Nm Q(ϑ)^{e/2} f(ϑ) | L1 adım 6 |
| `isRamifiedRatio_turnRatio` (+`.apply_one`, `.nonneg`) | i,j<m ⇒ turnRatio_{ij} ramifiye oran | L1 adım 4–5 |
| `goodProjTranslate_mem_integralForms` | c·Θ_ϑ z tamsal ⇒ c·Θ_ϑ(goodProjTranslate s z) tamsal | L1 adım 15 |
| `normSqAt_goodProjTranslate_le` | ∀g weylNorm²(σ∘Θ₁z(g)) ≤ e^B ⇒ ‖σΘ₁(proj z)‖² ≤ e^{x^99+B} | L1 adım 16 |
| `HasSmallRatios.heightLe_inv_rpow_mul_prod` | a∈s için F_a ramifiye ⇒ (Nm Q^{e/2}∏F_a)^{-1} yüksekliği ≤ #s·t·x₁ | L2 |
| `isRamifiedRatio_turnRatio_of_mem` | s ∈ çarpım kümesi ⇒ turnRatio ramifiye | L2 |
| `exists_isRegularFamily` | düzenli büküm ailesi θ vardır | L4 |
| `IsRegularFamily.toHasSmallRatios` (önerme grep'te bulunamadı; addan) | düzenli ⇒ küçük oranlı | L4 |
| `heightLe_liftDeterminant_ratio` | düzenli θ: Z_j(1)/Z_j(ξ_ι) yüksekliği ≤ d·k(log b·denomBudget − dirAmt) | L4 |
| `exists_chainDeterminant_pos_and_div_chainDeterminant_one_eq` | ∃e: Z>0, Z_j>0, Z(ϑ)/Z(1) = s(ϑ)^d ∏ Z_j(ϑ)/Z_j(1) | L5 |
| `HasSmallRatios.heightLe_inv_rpow_mul_prod_quotientRatio` | (Nm Q^{e/2}∏quotientRatio)^{-1} yüksekliği ≤ m²t x₁ | L6 |
| `HeightLe.mono/.mul/.pow/.prod` (önerme grep'le bulunamadı; kullanımdan) | sınır büyütme; çarpımda yükseklikler toplanır; k. kuvvette k ile çarpılır | L2, L6, L7 |
| `exists_extend_basis_of_span_eq_top` | y bağımsız, span S = V ⇒ ∃z ⊆ S, (y,z) bağımsız, dim V = n+n' | L7 adım 3 |
| `normSqAt_targetLattice` | kafes normu = ‖σΘ₁y‖² | L7 adım 6 |
| `volume_targetLattice` | vol(ϑ) = Z(ϑ) (tanımsal) | L7 adım 10 |
| `injective_lift_targetLattice` | Θ_ϑ birebir | L7 adım 12 |
| `TwistedLattice.covolume_add_index_nonneg` | birebirlik, bağımsızlık, izinli θ, kovolüm ≤ c, indeks ≤ δ, γ≠0, γΘz tamsal, ‖z‖² ≤ e^{b_short}, |γ|^{-2} yüks. ≤ b_denom, hacim oranı yüks. ≤ b_vol ⇒ 0 ≤ c+2δ+n'(b_short+b_denom)+b_vol | L7 adım 13 |
| `le_of_hasLogBound`, `HasLogBound.pos` | parametreler arası eşitsizlikler / pozitiflik | birçok yerde |

## İçini açıklayamadığım adımlar
- L1 adım 9 (92–93): `simp [range_smul, NeZero.ne, End.one_eq_id]`'in goodProjTranslate 1'i hangi skaler katla özdeşleştirdiği dosyadan görünmüyor (tanım okunmadı).
- `HeightLe.*` yardımcılarının ve `toHasSmallRatios`'un tam önermeleri grep ile bulunamadı; kullanımdan çıkarıldı.
- L6 adım 7–8: `Nat.card_Icc`, `add_tsub_cancel_right` sonrası `field_simp`'in kapattığı tam ara hedef.
