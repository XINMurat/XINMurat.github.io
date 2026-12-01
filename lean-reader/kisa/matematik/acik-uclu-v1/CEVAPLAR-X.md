---
layout: evidence
title: "Cevaplar (X)"
lang: tr
---

# Cevaplar (X)

## O1 · En zayıf halka

**Birinci aday: S4 (ana eşitsizlik).** Metin onu yalnız bildiriyor. S2 ve S3'ten nasıl çıktığı, "rem"in tam tanımı ve C_P sabitinin rolü metinde yok. Zincirin çevresi daha şeffaf: S4→S5 adımı Parça A'da cebirsel olarak görünüyor (m·a·#Φ_b'ye bölme, f = φ(q₀)#Φ_a, #Φ_a ≤ #Φ_b·log b). S3'ün üst sınırı da Parça C'de görünüyor (m ≤ 2·exp(y/2)). S4'ün asıl analitik içeriği ise metinde ve eklerde yok: doğrulanamaz. Parça A'daki `star_inequality` S4'ün Lean adı olabilir, ama bu bir tahmindir (ad verilmedi).

**İkinci aday: S5→S8 adımındaki x₁ terimleri.** 64·φ(q₀) türetilebiliyor: log b ≤ 2x^ε (S6), 2⁶ = 64, m ≥ √x (S3). Ama |R(x₁)| + log b·|R₁(x₁)| ifadesinin neden "3·x^{-1/2+6ε}" ile sınırlandığı metinden çıkmıyor. Tahmin: x₁ çok büyük (log x₁ ≥ x^{ε/12}, S6) olduğu için bir asal sayı teoremi türü hata terimi bunları x'in her kuvvetinden küçük yapıyor. Doğrulanamaz.

## O2 · Keyfi mi, zorunlu mu?

- **64**: türetilmiş. 2⁶, çünkü log b ≤ 2x^ε (S6) ve S5'te log⁶ b var; m ≥ √x ile x^{-1/2+6ε} çıkar (S3, S5, S8).
- **2** (m ≤ 2√x): türetilmiş. m, √x'i aşan en küçük 2 kuvveti (S7); Parça C aynı sınırı veriyor.
- **1/6** (x₁ = exp(x^{ε/6})): türetilmiş sayılır. S2'deki (log x₁)⁶ ≤ log b ile x^ε ≤ log b (S7) birlikte en büyük kuvveti ε/6 yapar. 1/12 (S6) bir boşluk payı gibi görünüyor, tahmin.
- **100 ve 1/100**: birbirine bağlı. (log b)^100 ≈ x^{100ε} ≤ x için 100ε < 1 gerekir, yani 1/100 zorunlu. Fakat 100'ün kendisi keyfi ama yeterince büyük görünüyor. Neden 100 olduğu metinden anlaşılamıyor; muhtemelen S4'ün ispatından geliyor.
- **10⁶**: keyfi ama yeterince büyük olmalı. x₁ = exp(x^{ε/6}) için x^{10⁶} ≤ x₁ yeterince büyük x'lerde sağlanır. Tam değerin gerekçesi metinden anlaşılamıyor.
- **18480**: metinden anlaşılamıyor. 2⁴·3·5·7·11 ile bölünebilirlik gerekçesi verilmiyor. S1'in 8 | q₀ koşulu bunun 8'e bölünmesinden sağlanır.
- **10¹²·C_P**: metinden anlaşılamıyor.

## O3 · Eleştiri

**Kısmen haklı.** Metin yalnız "S8 → S9" okunu veriyor; tam sayıdan gerçele geçişin kendisi, ε'nin 6ε'dan ε'ya yeniden ölçeklenmesi ve sabitin yutulması metinde gösterilmiyor. Ayrıca S8 için P'ye ilişkin hipotezler yazılmamış (S9'da 18480 | q₀, d asal, d ≡ q₀/2−1 var). Bu yüzden metinden doğrulanabilen kısım yalnız zincirdeki okun varlığı.

**Geçiş nasıl yapılabilir (tahmin, metinde yok).** y gerçel olsun, x = ⌊y⌋ alınsın. λ yalnız tam sayılarda desteklendiği için R(y) − R(x) = Σ_{n≤x} λ(n)(1/x − 1/y) − (log y − log x)/φ(q₀) olur. Chebyshev tipi Σ_{n≤x} λ(n) = O(x) sınırıyla bu fark O(1/x) kalır; O(1/x) ise y^{-1/2}'den çok küçüktür. Sonra ε' > 6ε seçilir, sabit 64φ(q₀)+3 yeterince büyük y'de y^{ε'−6ε} içine yutulur. Bu hesap benim; metin ya da ekler onu doğrulamıyor.

## O4 · Gizli bağımlılık

S5'in φ(q₀) katsayısı, f = φ(q₀)·#Φ_a özdeşliğine dayanıyor. Parça A bunu `f_eq_card_aPlaces_mul` olarak kullanıyor, ama S4–S5'te açık bir varsayım olarak yazmıyor. Ona ek olarak #Φ_a ≤ #Φ_b·log b eşitsizliği de aynı biçimde yazılmamış (Parça A, `towerDeg_le_card_bPlaces_mul`). Bu iki olgu olmadan S4'ten S5'e geçilemez: bölmeyle log⁶ b ve log b·|R₁| katsayısı çıkıyor. Yer sayılarının pozitifliği de gerekiyor (Parça A'da ayrıca kanıtlanıyor).

İkinci gizli şey: R'nin tanımındaki c sabitinin varlığı (R → 0). Bu, metinde yalnız gösterimde "R → 0 yapan sabit" olarak geçen, ayrıca kanıtı gösterilmeyen bir önkoşul.

(Doğrulanan küçük şeyler, S10 için: q₀ = 18480·q ise q₀/2 ≡ 0 mod 8, dolayısıyla d₀ = q₀/2 − 1 ≡ 7 mod 8 ve (d₀, q₀) = 1. Bunlar S1'in koşulları.)

## O5 · Sonraki okuma

1. **MainInequality.lean, :87 çevresi (S4) ve `star_inequality`.** Beklenti: S2'deki 100, 10⁶, 10¹²·C_P sabitlerinin nerede kullanıldığı ve "rem"in tanımı. Güçlenen önerme: S4 (ve dolayısıyla S2'nin gerekliliği).
2. **OneSidedBound.lean, :123–:203 (S8'in ispatı ve S8→S9 geçişi).** Beklenti: "+3"ün kaynağı, R(x₁) ve R₁(x₁) terimlerinin nasıl sınırlandığı, tam sayı→gerçel geçişi ve P'ye ilişkin hipotezler. Güçlenen önermeler: S8, S9; O3 ve O1'in ikinci adayı.
3. **Data/Existence.lean :890–906 ve Data/Sizes.lean :44–69 (S6/S7).** Beklenti: b, x₁, q₁'in seçiminin S2'nin dört eşitsizliğini nasıl sağladığı, ε < 1/100'ün nerede girdiği. Güçlenen önermeler: S6, S7, S2, S3.

Okunan dosyalar:
- grh-lean/rontgen-out/matematik/MATEMATIK-METNI.md
- grh-lean/rontgen-out/matematik/acik-uclu-v1/EK-KAYNAK.md
- grh-lean/rontgen-out/matematik/acik-uclu-v1/GOREVLER.md
