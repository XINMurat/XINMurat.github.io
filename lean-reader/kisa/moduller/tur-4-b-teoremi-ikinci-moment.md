---
layout: evidence
title: "Tur 4 — B teoremi: ikinci moment ve 'az öteleme yeter'"
lang: tr
---

# Tur 4 — B teoremi: ikinci moment ve "az öteleme yeter"

Kaynak: `lsernau/grh-lean` @ `72fead10`, `grh/`. Yalnız kısa sürüm. Bu notlar ispatın doğruluğunu değerlendirmez.
Belge yorumları, bildirimler ve iki kısa ispat okundu; `New/Spanning` alt klasörlerinin ispat gövdeleri okunmadı.

## B ne söylüyor

`enough_forms` (`src/New/Reduction/ShortAndEnough.lean:448`): hedefin boyutu d_T ≥ 1 ve #t · dim src ≤ 5·d_T·log(1 + 2b²)
koşulunu sağlayan bir öteleme kümesi t var; s ∈ t için s𝔭 src uzayları hedefin en az (1 − 4/b²)·d_T boyutunu geriyor.
Ana eşitsizlikte bu, "yeterince form" demek: n ≥ d_T/2 bağımsız formla bölme yapılabiliyor (tur 1).

## İspatın iskeleti (üç katman)

**1. Soyut lemma: ikinci moment küçükse az öteleme yeter.**
`src/New/Spanning/SecondMoment/FewTranslates.lean` (başlık): sonlu bir grup T üzerinde üniter etki ediyor; pr₀ kararlı
bir T₀'a izdüşüm, B : S → T doğrusal. pr₀B ortalama karede **neredeyse izometri** ise ve B*sB operatörlerinin
ikinci momenti Cauchy–Schwarz'ın izin verdiği kadar küçükse, birkaç s·pr₀B ötelemesi T₀'ın neredeyse tamamını gerer.
- `isSpread_of_second_moment` (`:320`): her W ⊆ T₀ için bir ötelemenin W'ye ters görüntüsü küçük.
- `IsSpread.exists_few_le_finrank_iSup_range`: log · dim T₀ / dim S kadar öteleme yeter (açgözlü örtme).
- Literatür: Welch 1974 (ikinci momentten rank sınırı), Wolsey 1982 (logaritmik kayıplı açgözlü örtme).

**2. Uygulama: Poincaré dönüşümü için iki hipotez.**
`src/New/Spanning/SecondMoment/SpanningTheorem.lean`:
- Neredeyse izometri: `isNearIsometry_e₀_comp_scaledPoincare` (`:257`); `bad_types_rare` ile e₀ iki merkezi
  idempotentin çarpımı, tümleyenleri 1'de küçük katsayılı.
- **İkinci moment**: `sum_hilbertSchmidtNorm_scaledPoincare_sq_le` (`:266-274`):
  Σ_s ‖P* s P‖²_HS ≤ (1 + 9/b⁴) · D_X² / (deg · mass_r). Bloklara ayırma `hasAmplitudeBlocks_scaledPoincare`'den.
- Boyut sınırı: d_T ≤ #Ḡ · deg · mass_r (`targetDim_le_card_mul_besselDegree_mul_mass`); `:288-300`'de deg · mass_r
  çarpanı ikinci momentin paydasını götürüyor.
- Sonuç `isSpread_goodPoincare`.

**3. B'nin son adımı.** `exists_le_finrank_iSup_range_normalizedPoincare` (`src/New/Reduction/ShortAndEnough.lean:405-436`):
ε = (8b²)⁻¹ ile soyut lemma tüm kaynak formlar için uygulanıyor; dallanmış kaynak formlara geçiş her ötelemede
eş boyutları kadar kaybettiriyor (≤ f/(N − 1) pay), bu da 2/b²'ye sığıyor.

## Ağır iş nerede (okunmadı)

İkinci moment sınırının arkasında `New/Spanning`'in geri kalanı var: `Unfolding` (19 dosya), `RemainingTerms` (23),
`Frames` (22), `Bessel` (12), `MainTerm` (10), `Multiplicities` (2). Rubinstein özetinin Adım 13'ü ("Poincaré serisi
neredeyse bir izometri, ötelemeleri eşit dağılıyor") bu klasöre karşılık geliyor. Literatür (dosyanın beyanı):
Petersson 1932, Benedetto–Fickus 2003, Muić 2010.

## Üç teoremin girdi haritası (tur 1–4)

| Teorem | Ne kullanıyor |
|---|---|
| A | boyut (`jetSize`) − bölünebilirlik (`primeSum`); CM jetleri (`New/Derivatives`); seesaw (`New/UpperBound/Seesaw`) |
| B | soyut ikinci moment lemması (`FewTranslates`) + Poincaré dönüşümünün ikinci momenti ve kütle sınırı (`New/Spanning`) |
| C | bükmeler → Selmer → Ribet → tek sınıf sınırı; Galois temsilleri (zayıf biçimler) |

B'de okunan dosyalarda Galois temsili ya da Selmer grubu geçmiyor; B tümüyle harmonik analiz ve doğrusal cebir
tarafında görünüyor. Bu, tam import konisi kontrol edilmeden söylenmiş bir gözlem.

## Açık sorular

1. İkinci momentin ana terimi (`New/Spanning/MainTerm`) ve kalan terimler (`RemainingTerms`) nasıl hesaplanıyor?
2. `mass_r` (kafes cinsinin kütlesi) nereden geliyor: Siegel–Weil mi (`Lib/SiegelWeil`)?
