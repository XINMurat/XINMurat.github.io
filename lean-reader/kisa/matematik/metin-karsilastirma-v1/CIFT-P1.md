---
layout: evidence
title: "Çift karşılaştırması P1"
lang: tr
---

# Çift karşılaştırması P1

| Görev | Çift | Kazanan | Gerekçe |
|---|---|---|---|
| G1 | K-L | L | L, veri kurulumundan S10'daki q₀=18480·q seçimine kadar zinciri eksiksiz ve sırayla veriyor, boşlukları da adlandırıyor. |
| G1 | K-M | K | K, lemma adı ve satır aralığıyla somut bir geri zincir kuruyor; M ise yüksek düzeyde kalıyor ve bağların "okunmadı" olduğunu söylüyor. |
| G1 | L-M | L | L'nin zinciri adım adım ve sayısal; M'ninki teorem adlarından oluşan bir özet. |
| G2 | K-L | eşit | İkisi de m≥√x, log⁶b/m terimi ve x^0,4 için β≈0,6 sonucunu doğru veriyor, çıkarımı da tahmin olarak ayırıyor. |
| G2 | K-M | K | K, 64φ sabitinin log b≤2x^ε ve m≥√x'ten nasıl çıktığını gösteriyor; M yalnız sonucu aktarıyor. |
| G2 | L-M | L | L, türetmeyi S3/S5/S7 üzerinden açık yapıyor; M'nin oyuncak örneği konuyu destekliyor ama hesap yok. |
| G3 | K-L | eşit | İkisi de doğru bağlantıyı kuruyor ((log b)^100≤x ve x^ε≤log b ⇒ ε≤1/100) ve bunu tahmin olarak işaretliyor; eksik listeleri benzer. |
| G3 | K-M | K | K'nın tahmini kaynaktaki Sizes tablosuyla örtüşüyor; M koşulu belgede bulamayıp genel bir tahminde kalıyor (dürüst ama zayıf). |
| G3 | L-M | L | L doğru mekanizmayı buluyor, doğrulamak için gereken eksikleri de somut sıralıyor. |
| G4 | K-L | K | İkisi de ana eşitsizliği seçiyor; K, Existence'taki ağır nesneleri ve "+3" emilimini ikinci zayıf nokta olarak somutlaştırıyor. |
| G4 | K-M | M | M, en derin matematiksel bağımlılığı (zayıf Galois temsilleri, tek Sha) dosya ve satırla gösteriyor ve denetim eksikliğini gerekçe olarak sunuyor. |
| G4 | L-M | M | L genel bir "analitik içerik burada" gerekçesinde kalıyor; M somut ve kanıtlanması güç bir alt zinciri işaret ediyor. |
| G5 | K-L | K | K, hd₀_cop, ε→6ε gibi uyum halkalarını ve DirichletLNonvanishingRightOfHalf'ın GRH'ye denkliğini sayarak daha özgül. |
| G5 | K-M | K | K'nın maddeleri matematiksel olarak daha keskin; M'ninkiler süreç düzeyinde (okunmadı, denetlenmedi). |
| G5 | L-M | L | L, matematiksel boşlukları (S5→S8, sabitler) çeviri sadakatiyle birlikte veriyor; M daha genel kalıyor. |

## Toplamlar

- K: 7
- L: 6
- M: 2

(Toplam 15 çift puanı.)

## Kaynakta kontrol edilenler

- `New/Reduction/Data/Sizes.lean`: satır 63'te `logB_pow_le_x : D.logB ^ 100 ≤ D.x`, satır 69'da `m_sq_mem_Icc` (x ≤ m² ≤ 4x) var. Başlık tablosu satır 15: "(log b)¹⁰⁰ ≤ x | ≤ 1/100". Bu, K ve L'nin G3 tahminini doğruluyor.
- `New/Reduction/Data/Existence.lean`: `eventually_exists_data` (898) ve ilgili lemmalarda `hε_lt : ε < 1/100` var; x₁ = ⌊exp(x^(ε/6))⌋ (894) L'nin G1 anlatımıyla uyumlu.
- `New/Reduction/OneSidedBound.lean`: 126–128 ve 153'te `(64 * q₀.totient + 3) * x^(-1/2 + 6ε)` sınırı var (K ve L'nin G1/G2 ifadeleri doğru). 210'da `δ < 1/100 ∧ 7δ ≤ ε` seçimi var, yani ε yeniden ölçekleniyor (K ve L'nin "ε → 6ε yeniden ölçekleme" boşluğu gerçek bir adım).
- M'nin G4'te verdiği `AllRanks.lean:465` ve `OddSha.lean:645` satırlarını kontrol etmedim.
