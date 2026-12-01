---
layout: evidence
title: "Dış rehberin iddialarının kaynak denetimi: fikir 5 ve Q5 (özgün sürüm)"
lang: tr
---

# Dış rehberin iddialarının kaynak denetimi: fikir 5 ve Q5 (özgün sürüm)

Tarih: 2026-12-01. Uzun (özgün) yol. Başka bir modelin özgün sürüm üzerine yazdığı okuma rehberi bir **iddia haritası** olarak kullanıldı:
her iddia kaynakta arandı ve dosya:satır ile ya tutturuldu ya da "bulunamadı" diye işaretlendi. Rehber yayımlanmadı ve burada
alıntılanmaz; aşağıdaki iddialar kendi sözlerimizle yazıldı ve her biri yalnız kaynaktaki karşılığıyla değerlendirildi. Bu not ispatın doğruluğunu değerlendirmez;
okunanlar tanımlar ve önermelerdir, ispat gövdeleri değil.

Kaynak: `lean/src` (54f24d4). Atıflar `src/`e göredir.

## A. Fikir 5: zincir uzunluğu ve ½ üssü (önceden okunmamıştı)

| İddia | Kaynak | Sonuç |
|---|---|---|
| Ranklar: n ∈ [x^(2+8ε), 2x^(2+8ε)], m ∈ [√(x·δ₁), 2√(x·δ₁)], k ∈ [x^(9/2+10ε), 2x^(9/2+10ε)], r + t = 8fr + 4 + TOv·nWv | `src/Development/AbelianVarietyTheory/Definitions/GlobalTwisting/PairRowIffQdRows.lean:28-32` (`RankVal`) | **Tuttu** |
| √(x · x^(−ε/8)) = x^(1/2 − ε/16), yani m ≈ x^(1/2 − ε/16) | `src/Development/AbelianVarietyTheory/Proofs/DivisorProofs/FiveElementaryInequalitiesEventually.lean:16-21` (`sqrt_mul_rpow_neg_eq`) | **Tuttu** |
| m ≤ 2·x^(1/2−ε/16) her kuvvette; k ≥ x^(ε/2)·m⁵·f·x^ε ("k ≳ m⁵ f" koşulu) | `src/Development/AbelianVarietyTheory/Proofs/FlagMeasures/InhabitedAtLargeScale.lean:142-158` | **Tuttu** |
| r + t'deki TOv ve nWv, 400'ün kaynağı | yukarıdaki `RankVal`; ayrıntı `okuyucu-simulasyonu/yol-plani/P07-USS-400.md` | **Önceki okumayla aynı** |
| Hata bütçesinden (h_m, h_n, h_k) = (½, 2, 9/2)'nin **türetilmesi** | tanımlarda üsler var; türetme gerekçesi kaynakta bir yorum olarak bulunmadı | **Yalnız sonuç tuttu; türetme denetlenmedi** |
| Landau penceresinde σ = 336, ν = ⌈420U⌉ | `LandauTheorems/landauWindow.lean`, `ZeroFreeOfRpowWindow.lean`'de yok; 336 başka bir bağlamda geçiyor | **Bulunamadı** |

**Okuma:** özgün sürümde de zincir uzunluğu m, √x'in hemen altında (x^(1/2 − ε/16)) seçiliyor; m'nin x^ε payıyla küçültülmesi
iki tarafın hata terimlerini dengelemek için. Bu, kısa sürümdeki m ∈ [√x, 2√x] ile ve değişmez katmanın 5. fikriyle aynı yapı.
Fikir 5'in uzun sürümdeki karşılığı böylece kaynakta **yerini buldu**; ½'nin neden tam bu kadar olduğunun türetmesi okunmadı.

## B. Q5: Galois tarafı nereye giriyor (özgün sürüm)

| İddia | Kaynak | Sonuç |
|---|---|---|
| Pencere sınırı: her ψ için `VWinAt ψ 401`; ε < 1/52; [Y, Y²] penceresi; sınır √exp(x^ε) = exp(½x^ε) | `src/Development/AutomorphicArithmetic/CharacterBoxes/ExistsPageN.lean:42-51` (`VAt`, `VWinAt`, `VWin`) | **Tuttu** |
| Çift koşulları: q | d + 1 ve x^(ε/5)'e kadar her tek asal d + 1'i böler | `ExistsPageN.lean:36-37` (`WinPair`) | **Tuttu** |
| Galois/Vandiver sınırı ana zincire bir varsayım biçiminde giriyor (HypV → DIVinN) | `src/Development/AutomorphicArithmetic/CharacterBoxes/DivinNOfHypV.lean:10-11` (`HypV`: VVle ile Sha uzunlukları) ve `vvRecord` (`:20-…`: Sha uzunlukları toplamı ≤ B) | **Tuttu** |
| Üç bölge: sabit kötü asallar ve ℓ = 2 (ThmBab, pencereli), eksi parça (ThmBcFree, pencere yok) | `src/Development/AutomorphicArithmetic/AutomorphicVarieties/PrimeSetBoundDataOfPrimitiveChar.lean:40-64` | **Tuttu** (tanımlar); Ferrero–Washington'un nereye girdiği okunmadı, modülü var (`GaloisLibrary/FerreroWashingtonIndex`) |
| Artı parça altı vakaya ayrılıyor: ℓ ∉ B için CaseI/Z/II/III, ℓ ∈ B için CaseII/IV/V | `src/Development/AutomorphicArithmetic/AutomorphicVarieties/HeightAndVanishing/Cases.lean:8-13` | **Tuttu** |
| CaseI'in aracı: sıfırdan farklı tek bir tamsayı NN ve log\|NN\| sınırı; her ℓ ≠ p için uzunluklar ≤ 2·v_ℓ(NN); ikinci asal p' ile ℓ = p da kapanıyor | `src/Development/AutomorphicArithmetic/AutomorphicVarieties/UnitaryThreeGroups/KatoUse.lean:36-50` (`PropGK`, `CorGK`) | **Tuttu** |
| GSp₄, Kato, Rallis, seesaw, Behrend, lacunary ağırlıklar ilgili modüllerde | bildirim dizininde: GSp₄ (1.165), Rallis (566), seesaw (1.249), Behrend (89), lacunary (12), Ferrero–Washington (173) | **Adlar var; mekanizmalar okunmadı** |
| İşaret paritesi: asal kalan asalların tek kuvvetleri tam karakter toplamını geri veriyor (ASK − MAIN = De) | `src/Development/AutomorphicArithmetic/DedekindLFunctions/LandauTheorems/ChBalance.lean:200-202` (`ch_balance`) | **Önerme tuttu** |

**Okuma:** özgün sürümde Galois tarafının yeri şu zincir: Sha uzunluklarının toplamı (Vandiver'in nicel zayıflatması, `VWin`)
→ `HypV` → `DIVinN` → bölme ve yapıştırma tarafındaki üst sınır (`LinkDIV`). Sha sınırı üç bölgeye ve artı parçada altı vakaya ayrılıyor;
genel vakada (CaseI) bütün ℓ'leri tek bir tamsayının asal çarpanlarına hapseden bir argüman (`PropGK`/`CorGK`) kullanılıyor.
Bu, kısa sürümdeki tabloyla aynı görevi tarif ediyor: **Galois tarafı paydaları denetliyor**. Kısa sürümde bu yalnız C'ye girer;
özgünde Sha sınırı üzerinden `LinkDIV`'e. Q5'in **yeri** uzun sürümde de artık kaynakta bulundu; içerideki ispatlar (U(3), GSp₄,
Kato, Ferrero–Washington) okunmadı.

## C. Rehberle ilgili bir düzeltme

Rehber, `TheoremFSharp`'ın log-kardinalite kaybı içermediğini söylüyor. Kaynakta tanımın sonucu `s − Real.log (Fintype.card I) − …`
biçiminde (`src/Formalism/HarderNarasimhan/StatementFrameF.lean:61`): **terim var**. Rehberin başka iddiaları için bu, onları denetlemeden
kabul etmemek gerektiğinin somut bir örneği.

## Q1–Q8 için anlamı

- **Q5 (uzun yol):** yer ve görev artık kaynakta: Sha uzunlukları → HypV → DIVinN → LinkDIV; altı vaka; NN argümanı. Mekanizmanın iç ispatları okunmadı.
- **Fikir 5 (uzun yol):** m ∈ [x^(1/2−ε/16), 2x^(1/2−ε/16)] kaynakta; türetme okunmadı.
- Bu not bir okuyucu turunda sınanmadı.
