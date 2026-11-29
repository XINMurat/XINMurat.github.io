---
layout: evidence
title: "Tur 6 — tek yönlü ölçüt, d ile E'nin rolü, theta kaldırımları ve geometri"
lang: tr
---

# Tur 6 — tek yönlü ölçüt, d ile E'nin rolü, theta kaldırımları ve geometri

Kaynak: `lsernau/grh-lean` @ `72fead10`, `grh/`. Yalnız kısa sürüm. Bu notlar ispatın doğruluğunu değerlendirmez.
Bu tur, okuyucu turu v1'de görülen üç boşluk için açıldı; belge yorumları, bildirimler ve bir ispatın yorum satırları okundu.

## 1. Tek yönlü ölçüt: aritmetik sınır sıfırsızlığa nasıl dönüşüyor

**Önerme** (`src/New/Reduction/Zeros/Criterion.lean:31-37`): q₀ 8'in pozitif katı, d₀ ≡ 7 (mod 8) ve q₀'a asal, β > 1/2.
d ≡ d₀ (mod q₀) olan **her** asal d için büyük x'lerde

  R(x) = Σ_{n≤x} λ(n)(1/n − 1/x) − log x / φ(q₀) − c ≤ x^(β−1),   λ(n) = Λ(n)(1 − (n/d)), n ≡ 1 (mod q₀),

ise, mod q₀ her ψ karakteri ve re ρ > β olan her ρ ≠ 1 için L(ρ, ψ) ≠ 0.

**Mekanizma** (ispatın yorumları, `Criterion.lean:43-46`):
1. Kutunun seçimi: re s ≥ β, |im s| ≤ |im ρ| kutusunda hiçbir bükülmüş L(s, χ·(·/d))'nin sıfırı olmayan bir d seçilir
   (`exists_entireL_quadTwist_ne_zero`, sıfır yoğunluğu; tur 1 ve `Lib/Analytic/QuadraticTwist`).
2. Kutup yapısı (`src/New/Reduction/Zeros/PrimeError.lean`, başlık): v ↦ R(e^v)'nin Laplace dönüşümü re s > 0'da en çok
   basit kutuplu; s ≠ 1'de kalıntı (n(s) − n'(s)) / (φ(q) s (1 − s)). n(s): L(s, χ)'lerin s'deki sıfır mertebeleri toplamı,
   n'(s): bükülmüşlerinki. Kutuda bükülmüşlerin sıfırı olmadığından kalıntı n(s)/(φ(q₀) s(1 − s)).
3. İşaret: bu kalıntı gerçek x > β'da ≥ 0; tek yönlü sınır ve **Landau lemması** ile ρ'daki kalıntı 0 çıkar, yani L(ρ, ψ) ≠ 0.
- Ağırlık λ(n) ≥ 0 (`PrimeError.lean` başlığı). Literatür: Landau 1905, Montgomery–Vaughan §15.1–15.2, Suzuki 2024
  (`Criterion.lean:20-26`). Kritik ayrıntı: hipotez yalnız kalanlar üzerine, L'lerin gerçek sıfırları üzerine değil.

## 2. Tek asal d ve E = K(ζ) cismi

`src/New/Reduction/Data/FieldsAndPlaces.lean` (başlık, satır 1-25):
- **Parametreler**: q₀ 18480'in katı, d ≡ q₀/2 − 1 (mod q₀) asal. Sonuçlar: d ≡ 7 (mod 8) ve q₁'i bölen her p için (p/d) = 1,
  yani q₁'in asalları K'de **ayrışıyor** (`chiK_eq_one_of_dvd`).
- K = ℚ(√−d); E = K(ζ), ζ'nin mertebesi q₁ = q₀ · towerDeg s. Siklotomik polinom K üzerinde indirgenemez, Gal(E/K) =
  (ℤ/q₁)ˣ; E abelyen (ℚ(ζ_{q₁d}) içine gömülür).
- E'nin sonsuz yerleri bir grup (≅ Gal(E/K)); bu, E'nin CM tipini veriyor. towerDeg s · φ(q₀) yer var; bunların
  towerDeg s tanesi q₀ modunda 1 sınıfında.
- **Roller**: d, tek yönlü ölçütte bükme karakteri (·/d) ve asal kalan ağırlığı Λ_K = Λ(1 − χ_K) (tur 3); K'nin tamsayılarıyla
  kompleks çarpım, CM türevlerinin bölünebilirliği (tur 3 §4); E, formların, kaldırımların ve yerlerin (b-yerleri, a-yerleri)
  yaşadığı cisim. Özgün sürümdeki gibi bir asal **çifti** bu sürümde yok; tek asal d var.

## 3. Theta kaldırımları ne yapıyor

- **Tanım** (`src/Lib/Weil/CompactLift/DefiniteThetaLift.lean`, başlık): kesin üniter uzaylar I_n → I_n' arasında iki
  kaldırım var: analitik theta kaldırımı (bir theta çekirdeğinin [U(n)] üzerinde integrali) ve **cebirsel kaldırım**
  (jet matrisi `thetaKernel` ile bir sınıf toplamı). `exists_lift_ofAlgForm_eq_smul`: ikisi bir sabit katı kadar eşit.
- **Görevi**: hesaplanabilirlik ve bölünebilirlik. Cebirsel kaldırım sonlu bir matris; girdileri CM theta türevleri
  (`New/UpperBound/Kernels/DefiniteKernelSize.lean` başlığı: bir normalleştirme sabitinden sonra p-tam girdili çekirdekler
  p-tam, eşlenikleri sınırlı).
- **Kanıttaki yeri**: m kaldırımlık zincir Y₀ → Y_m (tur 1, `D.Θ`); her kaldırım asal kalan bölünebilirliği bir kez daha
  ekliyor (A teoremi, tur 3), seesaw belirsiz uzaydaki kaldırımı kesin uzaylardaki sonlu toplamlara çeviriyor (tur 3 §4),
  C'de kaldırım determinantları Z(ξ) alt sınırın nesnesi (tur 1). Rubinstein özetindeki "√x kez yinelenen theta kaldırımı
  ve ½ üssü" bu zincir: m ∈ [√x, 2√x] (`src/New/Reduction/OneSidedBound.lean:27-31`).

## 4. Geometri ne yapıyor

Geometri tümüyle `Lib`'de ve **C'nin Galois girdisini üretmek** için var:
- `src/Lib/Shimura/Eigenspace.lean` (başlık): imza (1, n−1) olan üniter benzerlik grubu için Kuga–Sato tipinde tam bir model
  (`exists_model`), güvenli yerlerde kongrüans bağıntısıyla. Hecke özdeğer sisteminin ℓ-adik kohomolojiden kestiği bölüm
  bir Galois temsili veriyor: `Variety.Model.exists_galois_rep` (`:681-689`): güvenli yerlerde dallanmasız ya da kristal,
  Hecke polinomu geometrik Frobenius'u öldürüyor.
- `src/Lib/Cohomology/WoodsHole.lean:205-213`: Atiyah–Bott formülünün yarısı ("Woods Hole"): Hodge sınıflarında λ_h ile
  öldürülen dönüşümler h-null. (Yorum, kaynakta doğrulanmadı: sabit nokta sayımı Hecke–Frobenius ilişkisine bunun üzerinden giriyor olabilir.)
- Zincir (tur 2 ile): geometri (Shimura modeli, ℓ-adik kohomoloji) → özformların Galois temsilleri (`sphericalCompat_std`,
  zayıf biçim) → Selmer koşulları → bükmeler → C.

## Özet tablo: Q5'in üç parçası

| Parça | Görev | Hangi teoremde |
|---|---|---|
| Theta (kaldırım zinciri) | Hesaplanabilir, bölünebilirliği her adımda artan nesne; ½ üssünün kaynağı (m ≈ √x) | A (boyut/bölünebilirlik), C (determinant) |
| Galois temsilleri | Paydaları ve kongrüansları sınırlayan bükmeleri seçmek | C |
| Geometri | Galois temsillerini kohomolojiden üretmek | C (dolaylı, `Lib` üzerinden) |
| Harmonik analiz | Yeterince form | B |
