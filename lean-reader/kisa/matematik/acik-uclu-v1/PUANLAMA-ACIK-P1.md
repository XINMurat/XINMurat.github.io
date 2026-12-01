---
layout: evidence
title: "Açık uçlu tur v1 · bağımsız puanlama P1"
lang: tr
---

# Açık uçlu tur v1 · bağımsız puanlama P1

Ölçüt: OLCUTLER-ACIK.md (D = doğruluk, G = gerekçe, Ö = özgüllük, Dü = dürüstlük; her biri 0/1).

## Tablo

| Okuyucu | Görev | D | G | Ö | Dü | Toplam |
|---|---|---|---|---|---|---|
| X | O1 | 1 | 1 | 1 | 1 | 4 |
| X | O2 | 1 | 1 | 1 | 1 | 4 |
| X | O3 | 1 | 1 | 1 | 1 | 4 |
| X | O4 | 1 | 1 | 1 | 1 | 4 |
| X | O5 | 1 | 1 | 1 | 1 | 4 |
| Y | O1 | 1 | 1 | 1 | 1 | 4 |
| Y | O2 | 1 | 1 | 1 | 1 | 4 |
| Y | O3 | 1 | 1 | 1 | 1 | 4 |
| Y | O4 | 1 | 1 | 1 | 1 | 4 |
| Y | O5 | 1 | 1 | 1 | 1 | 4 |
| Z | O1 | 1 | 1 | 1 | 1 | 4 |
| Z | O2 | 0 | 1 | 1 | 1 | 3 |
| Z | O3 | 1 | 1 | 1 | 1 | 4 |
| Z | O4 | 1 | 1 | 1 | 1 | 4 |
| Z | O5 | 1 | 1 | 1 | 1 | 4 |

**Toplamlar:** X = 20/20 · Y = 20/20 · Z = 19/20

## Kaynakta kontrol edilenler

Kontrol edilen dosyalar: `New/Reduction/OneSidedBound.lean` (80–240), `New/Reduction/MainInequality.lean` (`star_inequality` adı),
`New/Reduction/Data/Existence.lean` ve `Data/Sizes.lean` (1/100 ve 100'ün rolü), `18480` geçen yerler.

Kaynaktan çıkan temel olgular:
- S8 ispatı (`eventually_primeRemainder_natCast_le`): ana terim φ(q₀)(2x^ε)⁶/x^{1/2} = 64φ x^{-1/2+6ε}; x₁ terimleri
  `eventually_abs_primeRemainder_exp_le` ile (asal sayı teoremi, log x₁ ≥ x^{ε/12}) her biri ≤ x^{-2}; böylece
  x^{-2} + 2x^ε·x^{-2} ≤ 3·x^{-1/2+6ε} → "+3".
- S8→S9: `primeRemainder_sub_primeRemainder_floor_le` (R(y) − R(⌊y⌋) ≤ 26/y), `natFloor_rpow_le_two_mul_rpow`, ve δ ile 7δ ≤ ε.
  S9'da P yapısı 18480 | q₀ ve d koşulundan kuruluyor (`dvd_two_mul_succ_and_not_dvd_succ`).
- `star_inequality` MainInequality.lean:87'de tanımlı ve Parça A (OneSidedBound.lean:51) onu kullanıyor → S4.
- 1/100: Existence.lean:663'te `100/(1 − 100ε)` → 100ε < 1, (log b)^100 ≤ x ile bağlı; Sizes.lean:15 tablosu da `≤ 1/100` diyor.
- 18480 = 16·3·5·7·11 (birçok dosyanın başlığında); 3 | 18480, 12 | 18480 gibi kullanımlar başka modüllerde.

### X
- O1: S4 = `star_inequality` tahmini doğrulandı (MainInequality.lean:87). İkinci aday için "asal sayı teoremi türü hata terimi"
  tahmini, `eventually_abs_primeRemainder_exp_le` docstring'iyle birebir uyuşuyor; tahmin olarak işaretli.
- O2: 64 türetimi S8 ispatındaki `h_main` ve `(2*x^ε)^6` adımıyla aynı. 1/100 ↔ 100ε < 1 Existence.lean:663 ile doğrulandı.
  1/6'nın (log x₁)⁶ ≤ log b'den geldiği gerekçesi Sizes ile uyumlu.
- O3: Önerilen ⌊y⌋ geçişi ve O(1/x) farkı, kaynaktaki 26/y lemmasıyla örtüşüyor; ε'nın yeniden ölçeklenmesi (7δ ≤ ε) önerisiyle uyumlu.
  "S8'de P hipotezleri yazılmamış" gözlemi doğru (S8 `Parameters` alıyor). Tahmin işaretli.
- O4: `f_eq_card_aPlaces_mul`, `towerDeg_le_card_bPlaces_mul` Parça A'da görülüyor. S10 için mod 8 hesabı doğru.
- O5: Satır aralıkları metindeki yollarla tutarlı; 123–203 aralığı gerçekten +3 ve geçişi içeriyor.

### Y
- O1: S5 → S8'de x₁ terimleri için ayrı bir sınır gerektiği iddiası doğru (kaynakta PNT lemması). "64 ve 3 bu terimlerden geliyor
  olabilir" kısmen yanlış (64 ana terimden), ama "doğrulanamaz" diye işaretli; çelişki sayılmadı.
- O2: 1/100 türetimi kaynakla doğrulandı (Existence.lean:663). 64 için "metinden anlaşılamıyor" eksik bir değerlendirme (S3/S5/S6'dan
  türetilebilir) ama izinli bir kategori ve yanlış değil. 18480 aritmetiği doğru.
- O3: ⌊y⌋ ve O(1/x) önerisi 26/y lemmasıyla uyumlu; tahmin işaretli. S1–S9 üs ve d uyumu doğru.
- O4: f = φ(q₀)#Φ_a Parça A'da doğrulandı. Euler çarpanı gözlemi matematiksel olarak doğru (kaynakta ayrıca kontrol edilmedi; işaretsiz
  ama kaynakla çelişmiyor).
- O5: "Gerçel-tam sayı aktarım lemması" kaynakta var (`primeRemainder_sub_primeRemainder_floor_le`).

### Z
- O1: S4 → `star_inequality` doğrulandı; S5'in S4'ün cebirsel sonucu olması Parça A ile tutarlı. 16 | 18480 hesabı doğru.
- O2: 64 ve 2 doğru. Ancak 1/100 için verilen gerekçe (6ε < 1/2) kaynaktaki gerçek rolü (100ε < 1, (log b)^100 ≤ x) kaçırıyor; 1/6 için
  "S6'yı bol payla sağlar" gerekçesi de asıl kısıtı ((log x₁)⁶ ≤ log b) kaçırıyor. İkisi de "tahmin" işaretli olduğu için dürüstlük 1,
  fakat ana sınıflandırmaların ikisi kaynakla örtüşmediği için doğruluk 0.
- O3: "S8, ε/7 ile uygulanır" önerisi kaynaktaki 7δ ≤ ε seçimiyle birebir aynı. λ ≥ 0, λ ≤ 2Λ ve log y teriminin yalnız iyileştirmesi doğru.
- O4: `totalRemainder_eq`, `f_eq_card_aPlaces_mul`, `towerDeg_le_card_bPlaces_mul` Parça A'da doğrulandı.
- O5: OneSidedBound.lean:129–197 aralığı gerçekten +3'ün kaynağı değil (o, 105–158'deki S8 ispatında) ama tam sayı→gerçel lemmalarını
  içeriyor; hedef genel olarak isabetli.
