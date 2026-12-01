---
layout: evidence
title: "Özgün sürüm ↔ kısa sürüm eşleme tablosu"
lang: tr
---

# Özgün sürüm ↔ kısa sürüm eşleme tablosu

Tarih: 2026-11-29. Özgün: `lean/src` (54f24d4 okuması, 175.187 dosya). Kısa: `lsernau/grh-lean` @ `72fead10`
(MIT'nin denetlediği commit), okunabilir baskı `grh/` 805 dosya / 477.151 satır, kompakt `grh-compact/` 796 / 112.854.
Bu tablo ispatın doğruluğu hakkında bir şey söylemez.

## 1. Sonuç aynı mı? — Evet (kesin, kaynak düzeyinde)

`Statements.lean` üç yerde bayt bayt aynı (SHA-256 `79ef7ca7…`, 16 satır). Mathlib sürümleri farklı
(`0df444a3` ↔ `56a00585`); tanımların terim düzeyinde aynı olduğu MIT'nin beyanı, burada tekrarlanmadı.

## 2. Ad düzeyinde eşleşme — yok

Kaynaktan regex ile çıkarılan bildirimler (ad alanı takibi yaklaşık; yerel bir betik, yayımlanmadı):

| | bildirim | özgünle ortak ad | imzası aynı |
|---|---:|---:|---:|
| özgün | 1.051.139 | — | — |
| kısa, okunabilir | 23.229 | 9 | 9 |
| kısa, kompakt | 10.374 | 28 | 9 |
| okunabilir ↔ kompakt | | 94 | 18 |

Ortak 9 ad yalnızca `Main.lean` (5 teorem) ve `Statements.lean` (4 tanım). Kısa sürümün `Lib/` ve `New/` altındaki
23.220 bildiriminin hiçbiri özgünde aynı adla yok. Bizim okumanın anahtar adları (`EveryCharacter`, `hostLevel`,
`hostCond`, `PairGood`, `pairEx`, `pair_share`, `classSel`, `exists_ledPart`, `thmBab_of_lemmaK`, `rhOfAll`, `allChi`,
`lw`) kısa sürümde hiç geçmiyor. Kompakt baskı da okunabilir baskıdan ayrı adlandırılmış.

MIT'nin "50.232 ortak ad" sayısı export düzeyinde ve büyük ölçüde iki sürümün paylaştığı Mathlib bildirimlerinden
geliyor; kaynak düzeyindeki bu sonuçla çelişmiyor.

**Sonuç:** kısa sürüm yeniden adlandırılmış bir kopya değil, sıfırdan yeniden yazım. Eşleme ancak **kavram
düzeyinde** yapılabilir: aşağıdaki tablo, kısa sürümün kendi belge yorumlarına (`/-! … -/`) ve Rubinstein özetine dayanır.

## 3. Kavram düzeyinde eşleme

| Bizim bulgu (özgün) | Kısa sürümde | Durum |
|---|---|---|
| Beş teorem tek ara ifadeye dayanıyor (`EveryCharacter`) | `New.grh : DirichletLNonvanishingRightOfHalf` (`New/Reduction/OneSidedBound.lean:239`); beş teorem ondan çıkıyor (`Main.lean`, `New/Main.lean`) | Aynı mimari, farklı ara ifade |
| Asal çifti (q, d), kalan koşullarıyla yardımcı cisim (`hostLevel`, `hostCond`) | Tek asal d ≡ q₀/2 − 1 (mod q₀), q₀ = 18480·q, K = ℚ(√−d) (`OneSidedBound.lean`, `Data/Existence.lean`) | Değişmiş: iki asal → tek asal (özet de böyle diyor) |
| `PairGood`: 1 − 1/400'e kadar sıfırsız kutu, "adayların çoğu iyi" (`pairEx`, `pair_share`) | `Lib/Analytic/QuadraticTwist.lean`: kutu re s ≥ ½ + 9δ, \|im s\| ≤ H; kötü asal sayısı O(X^(1−δ/2)); theta serileri + Pólya–Vinogradov; `exists_entireL_quadTwist_ne_zero` | Aynı fikir, kutu artık her sabit σ > ½ için; ispat yöntemi farklı |
| Landau tipi tek yönlü ölçüt | `New/Reduction/Zeros/Criterion.lean` (`LFunction_ne_zero_of_primeRemainder_le`), Landau 1905 ve Suzuki 2024'e atıf | Örtüşüyor |
| 400 = 377 + 22,67 rank sınırı, 401 = 400 + 1 | 400 yalnız `New/Spanning/Bessel/*` içinde `b^(400 r²)` üssü olarak ve `Appendix` sayısal bir eşitsizlikte geçiyor; 401 kaynakta yalnız bir kaynakça sayfası | Karşılığı yok; özgüne özgü iç sabit |
| gain/tau adayları | `D.gain l`, `gainExponent` (`New/Reduction/ShortAndEnough.lean`) — zincirden istenen bölünebilirlik | Ad benzer, içerik doğrulanmadı |
| `lw` yer ağırlıkları | `D.weight σ`: b-yerlerinde b, ötekilerde a/x₁ (`Data/LevelAndTwists.lean`) | Muhtemel karşılık, doğrulanmadı |
| Galois/theta tarafı (Q5, tek büyük boşluk) | `New/Reduction/MainInequality.lean` (A, B, C girdileri adıyla listeli), `ShortAndEnough.lean` (A, B), `IntegralTargetForms.lean`, `New/Spanning`, `New/Congruences`, `Lib/GaloisRep`, `Lib/PadicHodge`, `Lib/SiegelWeil`, `Lib/Weil` | Kısa sürümde adlandırılmış ve belgelenmiş; okunabilir boyutta |

## 4. Açık için anlamı

- Kısa sürümün her dosyası "Notions from other files" ve "Relation to the literature" başlıklı açıklamalar taşıyor.
  Özgünde bunu bizim notlarımız üretmek zorundaydı.
- Ana eşitsizlik dosyası A, B, C teoremlerinin girdilerini adıyla veriyor (`span_short_integralRamified_eq_top`,
  `indexLe_normalizedPoincare`, `enough_forms`). Okuma rotası buradan aşağı inebilir.
- Özgün sürüme özgü bulgularımız (400/401, iki asal, `PairGood`'un 1 − 1/400 kutusu) kısa sürümle doğrulanamaz;
  "özgün sürüme özgü" etiketiyle kalmalı.

## Sınırlar

- Bildirim çıkarımı regex tabanlı; ad alanı takibi yaklaşık, `variable`/`open` ve makro üretimleri sayılmadı.
  Sayılar mertebe olarak güvenilir, tek tek değil.
- "Aynı fikir" eşleşmeleri belge yorumlarına ve özete dayanır; ispat terimi düzeyinde karşılaştırma yapılmadı
  (bunun için MIT'nin 574 MB'lık export'u gerekir).
