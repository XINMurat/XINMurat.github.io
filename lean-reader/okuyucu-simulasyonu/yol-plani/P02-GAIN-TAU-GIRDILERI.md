---
layout: evidence
title: "P02: g0, gU, Pr ve tv nereden sınır alıyor?"
lang: tr
---

# P02: g0, gU, Pr ve tv nereden sınır alıyor?

2026-11-29 · Kaynak okuması. Lean yeniden derlemesi, export sorgusu veya okuyucu deneyi yapılmadı; eski puanlar değişmedi. Köşeli parantezli [H] işaretleri yazarın yorumudur.

## Neden bu soru?

gain/tau açıklaması *(yayımlanmadı)* şu formülleri okumuştu:

- gainP = Σ[VV] max(gU − Pr, max(g0, 0)) + Σ[reps∖VV] max(g0, 0)
- tauP = ep + Σ[VV] m·(⌈tv⌉₊ + Dp + 1)

Açık kalan soru şuydu: bu dört aday neden işe yarar bir sınır veriyor? Formülün yazılması bunu söylemez. Bu belge her biri için şunları ayırır: (1) nesne, yani tanım; (2) karşılaştırıldığı geometrik nicelik; (3) karşılaştırmayı kuran doğrudan lemma; (4) varsayımlar.

## 1. Nesneler (tanımlar)

Tanımlar [S1, 240–275] içinde:

| Ad | Tanım (özet) |
|---|---|
| `dl` | `dl1·nP·Nm²·log_p(2a) + dl2·Nv·log_p(2a)²`: sabitlerle ölçeklenmiş bir güvenlik payı |
| `g0` | Tek üslerde, dışlanmamış e için `max 0 (al/pᵉ − capU)` toplamı, eksi `dl` |
| `gU` | `gam(p)·Σ al` eksi tek üslerde `min(al/pᵉ, capU)` toplamı, eksi `dl`; `gam(p) = p/(p²−1)` |
| `Pr` | Büyük asallarda `(fillG − b)` toplamı artı `Pr1·nP·(…)`; küçük asallarda `rG·(Nv·(2b'+cG) + nP·(…))` |
| `tv` | Küçük asal dalında `tIIf`, büyük asal dalında `tIf` |

`g0` ve `gU` aynı `dl` payını çıkarıyor. Bu yüzden bir aday ancak pay aşıldığında pozitif kazanç verir.

## 2. Geometrik karşılıkları: formal grup tarafı

[S2, 57–85] aynı biçimde iki "formal grup" niceliği tanımlar: `gB` ve `gA`. Tek fark, toplamların seçilmiş bir `Fl` verisinin `TT`, `lam0`, `w` ve `cap` alanlarıyla yazılmasıdır. `gB`, `gU` ile aynı kalıptadır (`gam p · Σ al − Σ min(…) − de`). `gA`, `g0` ile aynı kalıptadır. Formal tarafta bir `Pr` da vardır: tek pozisyonlarda `r·w + Σ lamI` artı `n'·r·j·(t+1)/2`.

Bunların neyi ölçtüğü `LowAt`'te görünür [S2, 529–534]. `LowAt j v g`, belirli bir kuvvet serisi dönüşümünün her katsayısının `Y.geC … g` koşulunu sağlamasıdır. `lowAt_max` [S2, 718–725], `g ≤ max(g0v, 0)` ise `LowAt`'in geçtiğini gösterir. [H] Yani g, bu katsayıların sağladığı alt düzeydir ve kazanç bu garantili düzey olarak okunuyor. `geC`'nin tam anlamı (değerleme mi, norm mu) bu turda tanımından okunmadı.

## 3. Karşılaştırma: aritmetik adaylar formal nicelikleri aşmıyor

`NumCmp` / `SmallResidueCharComparison` [S2, 727–754] üç eşitsizlik ister. Bunlar her yer w, her temsilci t0 ve her j ∈ lifts için geçerlidir:

1. `G.gU ≤ gB`
2. `G.g0 ≤ gA`
3. `FormalGroupSystem.Pr ≤ G.Pr`

Okuyucu için anlamı: aritmetik kazanç adayları formal grup kazançlarını aşmıyor, aritmetik bedel `G.Pr` ise formal bedelden küçük değil. Dolayısıyla `gU − Pr ≤ gB − Pr(formal)`. Hesaplanabilir taraf güvenli bir alt tahmindir [H].

**Doğrudan lemma:** `numeric_comparison_of_constants` [S3, 207–216] bu üç eşitsizliği kanıtlar. Varsayımları:
- `5 ≤ dl1`, `4 ≤ dl2`, `1 ≤ Pr1`,
- `rG < k`, `2 ≤ x`,
- `SizesAt L`,
- ve karşılaştırmanın kendi koşulu `1 ≤ log_p(2a)`.

İspatın parçaları: `nc_loc` (yerel karşılaştırma), `lw_de` ile `lw_size` (`dl` payının formal `de`'yi karşılaması) ve `priceBound_of_largePrimes_of_smallPrimes` (fiyat sınırı; büyük ve küçük asallar ayrı).

**Aileye taşınması:** `numCmpF_fixed` [S4, 1828–1831], her `FamP` için `NumCmpF`'yi verir. Sabit koşullarını ailenin `Fm.fixed` alanından, boyut koşulunu `Fm.sizes`'tan alır. `family_unit_bound_of_comparison` [S4, 1697–1700] bunu kullanarak birim sınırına (`AdmUF`) geçer.

## 4. tv ve Dp: tau'nun boyutu

`CutSizes` [S5, 202–207] her p < X' ve her t0 ∈ VV için iki sınır ister:
- `⌈tv⌉₊ ≤ C·Nv·a/p`
- `Dp ≤ C·Nv·a/p`

VV boş değilse ayrıca `ep ≤ C·f·k²·log_p a` gerekir. Bu, tauP'deki üç terimin (ep, ⌈tv⌉, Dp) hepsini aynı ölçekte sınırlar.

- **Doğrudan lemma (aile):** `family_exponent_sizes_hold` [S6, 4455] her `FamP` için `FamilyCutSizes`'ı verir.
- **Kullanım:** `sizes_depths_thresholds` [S7, 38] ve `bt_tau_pt` [S6, 3891], `CutSizes`'ı tau toplamı sınırına (`WeightSumBound`) [S5, 209–210] taşır: `Σ sz(tau) ≤ C·m·|TT|·a·log X' + bo`.

## Kabul ölçütü

P02 ölçütü: g0/gU/Pr/tv için nesne, geometrik rol, doğrudan lemma ve varsayımlar; formül ile ispat ayrı. **Karşılandı**, şu sınırlarla:

- Lemmaların imzaları ve çağrı yerleri okundu. `nc_loc`, `lw_de`, `priceBound_*` ve `family_exponent_sizes_hold`'un iç ispatları okunmadı.
- `geC` ve `LowAt`'in tam aritmetik-geometrik anlamı [H] düzeyinde kaldı.
- `lw` adı burada `lw_de` / `lw_size` olarak göründü. Normalizasyonun kendisi P03'ün konusu.

## Okuyucu için tek cümle

Kazanç adayları (`g0`, `gU`), formal gruptaki gerçek kazançları (`gA`, `gB`) aşmayacak biçimde bir güvenlik payı (`dl`) düşülerek yazılıyor. Bedel (`Pr`) ise formal bedeli karşılayacak kadar büyük seçiliyor. tau'daki terimler de `Nv·a/p` ölçeğinde sınırlanıyor. Bunların hepsi, sabitler yeterince büyük seçildiğinde her ailede kanıtlanıyor.

## Öz kontrol soruları

1. `gU ≤ gB` neden gerekli, eşitlik değil mi? Hayır, eşitlik değil. Hesaplanan aday formal kazancın güvenli bir alt tahminidir.
2. `Pr` neden ters yönde karşılaştırılıyor? Çünkü kazançtan çıkarılan bir bedeldir. Bedeli büyük tahmin etmek farkı küçültür ve sonucu güvenli tarafta bırakır.
3. Sabit koşulları (`5 ≤ dl1` …) nereden sağlanıyor? Ailenin `fixed` alanından. Bu alanın değerlerinin nasıl seçildiği bu turda okunmadı.

Bu cevaplar yazarın öz kontrolüdür.

## Kaynaklar (SHA-256)

- [S1] `src/Formalism/SharpRestriction/GrowthBounds/IsResidueClassZero.lean` — 240–300 · `769f9733e1d208e4ee5a9cc89e25123f2ce9182ce295490ff97e569faf87f5a0`
- [S2] `src/Formalism/SharpRestriction/GrowthBounds/FormalGroupSystem.lean` — 50–90, 525–538, 715–760 · `6315fb0a32d369b39cabd61db614775b73d3fdc1c96395f4b7571e36a32ed666`
- [S3] `src/Formalism/SharpRestriction/GrowthBounds/ProofLW.lean` — 207–216 · `0fcb7cf3fe4e413afb503811b880300bd18f9bd838462ade3482e716cfba837f`
- [S4] `src/Formalism/SharpRestriction/GrowthBounds/PlaneCountTheoremWithConstants.lean` — 1694–1700, 1828–1834 · `bc71270195974136ea0e12372c38192b93116903082f46f055f2daa19bde2081`
- [S5] `src/Formalism/SharpRestriction/GrowthBounds/CornerGLContinuity.lean` — 195–211 · `4aa5d5bfdb8572b0ca49903bf784d1fe25e91f46a3771983b9c4b2ba972eeacd`
- [S6] `src/Formalism/SharpRestriction/GrowthBounds/TopChoiceBounds.lean` — 3891, 4455 (yalnız imza satırları) · `6408ba89189f27bff7c50042067d1cb8a8af79a3bef2f6e2df2e638ed53bc51e`
- [S7] `src/Formalism/SharpRestriction/AdmissibleParameterJoins/GandSl.lean` — 38 (imza) · `d4f5d1fa92d69155754cbdbb4efa7f2e9afc893e301158625c5195a7534fcc78`
