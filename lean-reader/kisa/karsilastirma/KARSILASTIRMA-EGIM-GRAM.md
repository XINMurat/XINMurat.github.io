---
layout: evidence
title: "Karşılaştırma: kafes eğimleri (uzun) ↔ Gram determinantı ve çarpım formülü (kısa)"
lang: tr
---

# Karşılaştırma: kafes eğimleri (uzun) ↔ Gram determinantı ve çarpım formülü (kısa)

Tarih: 2026-11-29. Rubinstein özetinin "değiştirildi" dediği bir parçanın iki kaynakta birden okunması.
Özetin cümlesi (anlamca): kısa ispatta "Gram determinantı için çarpım formülü, önceki kafes eğimleri karşılaştırmasının
yerini alıyor". Bu belge ispatın doğruluğu hakkında bir şey söylemez; iki tarafta da yalnız tanımlar, önermeler ve
belge yorumları okundu, ispat gövdeleri okunmadı.

## Uzun sürüm: eğimler

Kaynak: `riemann-lean/lean/src` (54f24d4 okuması).

- **Tanımlar** (`Formalism/LatticeSlopes/Statement.lean:15-30`): bir ℤ-kafes L için kovolüm (Gram determinantının
  karekökü), `deg L = −log covol L`, **eğim** `slope L = deg L / rk L`, alt kafeslerin eğimlerinin üst sınırı `muMax`.
  Arakelov geometrisinin "Hermitsel vektör demeti" dili.
- **Eğim eşitsizliği** (`Formalism/LatticeSlopes/Statement.lean:75-81`): normu ≤ C olan injektif φ : L → M için
  `slope L ≤ muMax M + log C`. Harder–Narasimhan genellemesi (`Formalism/HarderNarasimhan/Statement.lean:91-100`):
  muMin ve muMax için aynı türden iki yönlü sınırlar.
- **Tam kafeslerin eğimi** (`Development/AbelianVarietyTheory/Proofs/DecoratedLatticeProofs/HermitianSelfDualMaxSlopeStatement.lean:11`):
  dualı kendisinin içinde olan Hermitsel bir kafeste `muMaxDual ≤ 0`. "Sıfırdan farklı bir tamsayı en az 1'dir"in
  kafes karşılığı.
- **Ana zincirdeki yeri**: export okumasındaki `Ga_bound5` adımı (`riemann-lean/rontgen-out/lean-export/MATEMATIKSEL-GECIS.md`,
  "Birim tahmini nasıl birleşiyor" ve "Yedinci tur"): `s_lower5` + `SlopeIneq` + `HHBound` birleşerek yerel Ga üst sınırını
  veriyor; sonra `ch_top`'a taşınıyor. `SlopeIneq` alanı (`Formalism/RankGapBounds/MeanBoundSecondForm.lean:151-158`)
  bir s − log|W| − (1 − δ)⁻¹[…] ≤ muCC eşitsizliği; `HHBound` (`:160-161`) s − muMinCC ≤ HH ≤ x^cHH·b.
- **Boyut**: eğim kütüphanelerini 420 dosya import ediyor (285'i `Development/AbelianVarietyTheory`).

## Kısa sürüm: tek determinant ve yükseklikler

Kaynak: `lsernau/grh-lean` @ `72fead10`, `grh/src`.

- **Bükülmüş kafes** (`New/Reduction/Lattices/TwistedLattice.lean`, başlık): her bükme ξ için bir Θ_ξ dönüşümü,
  her ι ∣ l için tam vektörler; kovolüm yalnız trivyal bükmeye göre; **Z(ξ) = det(Θ_ξ* Θ_ξ)**.
- **Alt sınır** `covolume_add_index_nonneg` (`TwistedLattice.lean:467-477`): her asal için izinli bir ξ_ι seçilirse,
  c + 2δ + n'(b_short + b_denom) + b_volume ≥ 0. C teoreminin çekirdeği (tur 1).
- **Neden ≥ 0** (`New/Reduction/Lattices/Heights.lean`, başlık): sabit 1 ailesinin yüksekliği ≥ 0, **çarpım formülüyle**
  (`HeightLe.nonneg_of_one`, `log_product_formula`). Çarpan H ι'ya bağlı değil, y_ι bağlı olabilir: **her asal kendi
  bükmesini kullanabiliyor**.
- Literatür (dosyaların beyanı): Bost 2001, Laurent 1994 (interpolasyon determinantları), Gaudron 2006 (adelik
  demetlerin eğimleri), Bombieri–Gubler 2006.

## Karşılaştırma

| | Uzun | Kısa |
|---|---|---|
| Nesne | Alt kafeslerin eğimleri, muMax/muMin, Harder–Narasimhan | Tek bir Gram determinantı Z(ξ), kovolüm ve indeks |
| "Tamsayı ≥ 1" adımı | Tam Hermitsel kafeste muMaxDual ≤ 0 | Sabit 1'in yüksekliği ≥ 0 (çarpım formülü) |
| Boyut ile karşılaştırma | Eğim eşitsizliği: norm ≤ C ⇒ slope ≤ muMax + log C | Hadamard ile kovolüm üst sınırı (tur 1) |
| Asallar | — (okunmadı) | Her asal için ayrı bükme ξ_ι |
| Kaynakça | — | Bost 2001, Gaudron 2006 (eğim yöntemi), Laurent 1994 |

## Ne söylüyor

- **Kavramsal süreklilik, teknik sadeleşme.** İki taraf da aynı Arakelov tipi ilkeyi kullanıyor: tam (integral) bir
  nesnenin "hacmi" aşağıdan sınırlı, analitik boyutu yukarıdan; ikisi çatışınca eşitsizlik çıkıyor. Uzun sürüm bunu
  bütün alt kafeslerin eğim yapısıyla (muMax, Harder–Narasimhan) yapıyor; kısa sürüm tek bir determinantla ve
  yüksekliklerin çarpım formülüyle. Kısa sürüm eğim yönteminin literatürüne (Bost, Gaudron) kendisi atıf yapıyor.
- Bu, Rubinstein özetinin "değiştirildi" cümlesiyle uyumlu ve onu somutlaştırıyor: değişen **araç**, teori değil.

## Ne söylemiyor

- İki adımın matematiksel olarak denk olduğunu ya da birinin ötekinden çıktığını. İspat gövdeleri okunmadı; adlar
  eşleşmediği için bu eşleme kavram düzeyinde.
- Uzun sürümde eğim yönteminin tam olarak hangi nesneye uygulandığını (Ga, muCC, HH'nin matematiksel anlamı). Export
  okuması bunların yalnız eşitsizlik zincirindeki rolünü açıklıyor.

## Okunan satırlar (bu karşılaştırma için)

Uzun: `Formalism/LatticeSlopes/Statement.lean` 1-95; `Formalism/HarderNarasimhan/Statement.lean` 91-100;
`Development/AbelianVarietyTheory/Proofs/DecoratedLatticeProofs/HermitianSelfDualMaxSlopeStatement.lean` 1-11;
`Formalism/RankGapBounds/MeanBoundSecondForm.lean` 135-161; `Formalism/SizeWindowBrackets/ChainSlopeWindows/LevelOfCongruence.lean`
(grep, satır 1-115); `SlopeHypothesesRounded.lean` 375-400; `Chain2aCoreNoAnalytic.lean` 300-325.
Kısa: `New/Reduction/Lattices/TwistedLattice.lean` başlık ve 463-477; `New/Reduction/Lattices/Heights.lean` başlık.
