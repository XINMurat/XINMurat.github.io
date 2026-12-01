---
layout: evidence
title: "½ üssü nereden geliyor: kısa sürümde kaynaktan hesap"
lang: tr
---

# ½ üssü nereden geliyor: kısa sürümde kaynaktan hesap

Tarih: 2026-12-01. Kısa yol (`lsernau/grh-lean` @ `72fead10`). Yollar `grh/src/`e göredir. Bu not ispatın doğruluğunu değerlendirmez;
okunanlar önermeler, dosya yorumları ve iki kısa hesap gövdesidir.

## Hesap, adım adım [K]

1. **Ana eşitsizlik:** m · rem ≤ f · a · log⁵ b. `New/Reduction/MainInequality.lean:87`
2. **m'ye bölmek:** ana eşitsizlik m'ye bölünüp `f = φ(q₀)·#Φ_a` ve `#Φ_a ≤ #Φ_b · log b` kullanılınca
   R(x) ≤ φ(q₀) · log⁶ b / m + |R(x₁)| + log b · |R₁(x₁)|. `New/Reduction/OneSidedBound.lean:33-67`
3. **m'nin seçimi:** m, √x'ten büyük ya da eşit en küçük 2 kuvveti; bu yüzden √x ≤ m ≤ 2√x.
   `New/Reduction/Data/Existence.lean:378-384`, alan `New/Reduction/Data/AdmissibleData.lean:113-114`
4. **b'nin seçimi:** log b ≈ x^ε (x^ε ≤ log b ≤ x^ε + 1); x₁ = ⌊exp(x^(ε/6))⌋. `New/Reduction/Data/Existence.lean:892-897`
5. **Birleştirme:** log⁶ b ≤ (2x^ε)⁶ ve m ≥ √x ⇒ ilk terim ≤ 64 φ(q₀) · x^(6ε) / √x. x₁ ölçeğindeki iki terim asal sayı teoremiyle
   çok küçük. Sonuç: R(x) ≤ (64 φ(q₀) + 3) · x^(−1/2 + 6ε). `New/Reduction/OneSidedBound.lean:123-152`
6. **ε → 0:** her ε > 0 için R(y) ≤ y^(−1/2+ε) (`:198-222`); ölçüt bunu Re s > ½'de sıfırsızlığa çevirir (`:239`).

**Bir cümlede:** hata 1/m ölçeğinde, m ≈ √x seçildiği için x^(−1/2); x^(6ε) kaybı log⁶ b'den, yani log b ≈ x^ε seçiminden geliyor.

## Neden m daha büyük seçilmiyor? (açık)

Hesap yalnız **alt** sınırı (m ≥ √x) kullanıyor. m ≤ 2√x üst sınırı ise ölçek tablosunu besliyor: m'nin x'teki derecesi ½ ve öteki
büyüklükler buna bağlı (`New/Reduction/Data/Sizes.lean:10-25`):

- n_m = k + m(t + 1), derece 11/2;
- 2^s = m²² ≤ f ≤ q₁ ≤ x¹² (cisim m'yle büyüyor);
- log N ∈ [m log b, 30 m log b] (düzey m'yle üstel büyüyor), `New/Reduction/Data/LevelAndTwists.lean:240-243`.

m daha büyük seçilse hangi eşitsizliğin bozulacağını gösteren bir yorum ya da önerme bulunamadı. Stepanov dengesi (kazanç m ile,
maliyet m² ile; denge m ≈ √x) bir **yorum** olarak kalıyor [Y]. Bunu kaynakta doğrulamak için ölçek karşılaştırmalarının
(`le_of_hasLogBound`, `scale_inequalities`) m'nin üst üssüyle nerede sıkıştığını tek tek izlemek gerekir [O].

## Uzun sürümle

Uzun sürümde m ∈ [x^(1/2−ε/16), 2x^(1/2−ε/16)] (`RankVal`); m √x'in biraz altında. Kısa sürümde m ≥ √x ve kayıp log b üzerinden.
İki sürüm aynı ½'yi farklı ε muhasebesiyle veriyor. Uzun sürümde türetme okunmadı.
