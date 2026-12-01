---
layout: evidence
title: "Tahmin turu v1 · cevaplar (okuyucu B)"
lang: tr
---

# Tahmin turu v1 · cevaplar (okuyucu B)

Ortak temel (S7): log b ≈ x^ε (x^ε ≤ log b ≤ x^ε+1), log x₁ ≈ x^(ε/6), m ≈ √x (S3). S2'nin ilk dört koşulu logaritmayla:
1. (log b)^100 ≤ x ⇔ 100·log log b ≤ log x ⇔ ≈ 100ε·log x ≤ log x
2. x^(10⁶) ≤ x₁ ⇔ 10⁶·log x ≤ log x₁ ≈ x^(ε/6)
3. x₁^(10⁶) ≤ b ⇔ 10⁶·log x₁ ≤ log b ⇔ 10⁶·x^(ε/6) ≤ x^ε
4. (log x₁)^6 ≤ log b ⇔ x^(6·ε/6) = x^ε ≤ log b (S7'de tam sınırda; taban sayesinde log x₁ ≤ x^(ε/6) olduğundan sağlanıyor)

## P1 (x₁ = ⌊exp(x^(ε/7))⌋)
- Koşul 2: 10⁶ log x ≤ x^(ε/7): polinom üs logaritmayı yener, sağlanır.
- Koşul 3: 10⁶ x^(ε/7) ≤ x^ε ⇔ x^(6ε/7) ≥ 10⁶: sağlanır.
- Koşul 4: (log x₁)^6 ≤ x^(6ε/7) ≤ x^ε ≤ log b: sağlanır (artık pay da var).
- Koşul 1: x₁'e bağlı değil, değişmez.
**Cevap: hiçbiri bozulmaz.**

## P2 (x₁ = ⌊exp(x^(ε/5))⌋)
- Koşul 4: (log x₁)^6 ≈ x^(6ε/5) > x^ε + 1 ≥ log b (büyük x'te) → **bozulur**.
- Koşul 2: 10⁶ log x ≤ x^(ε/5) sağlanır; koşul 3: 10⁶ x^(ε/5) ≤ x^ε sağlanır (ε/5 < ε); koşul 1 değişmez.
**Cevap: yalnız (log x₁)^6 ≤ log b koşulu bozulur.**

## P3 (log b ≈ x^(2ε))
(a) Koşul 1: (log b)^100 ≈ x^(200ε) ≤ x ⇔ ε ≤ 1/200. Dolayısıyla **1/200 < ε < 1/100 için koşul 1 bozulur**; ε = 1/200'de de log b > x^(2ε) (log b ≥ x^(2ε), tipik olarak kesin büyük) olduğundan sınırda bozulur. Koşul 3: 10⁶x^(ε/6) ≤ x^(2ε) ve koşul 4: x^ε ≤ x^(2ε) daha da rahat sağlanır; koşul 2 değişmez.
(b) S5'in ilk terimi φ(q₀)·log⁶b/m ≈ φ(q₀)·x^(12ε)/√x → S8'deki üs **−1/2 + 12ε** olurdu (sabit, log b ≤ 2x^(2ε) varsayımıyla yine 64φ(q₀)+3 biçiminde).

## P4 (ilk terim φ(q₀)·log⁷b/m)
S6: log b ≤ 2x^ε → log⁷b ≤ 2⁷·x^(7ε) = 128·x^(7ε); S3/S6: 1/m ≤ x^(−1/2).
İlk terim ≤ 128·φ(q₀)·x^(−1/2+7ε). Diğer iki terimin +3 katkısı (bkz. P6) aynı kalırsa: **R ≤ (128·φ(q₀) + 3)·x^(−1/2+7ε)**, sabit 128φ(q₀)+3, üs −1/2+7ε.
S10 **yine çıkar**: S9 her ε > 0 için istendiğinden, 7ε'yi istenen kadar küçük yapmak için ε yerine ε/7 seçilir; S1 ve S10 için β > ½ yeterli olduğundan değişen bir şey olmaz.

## P5 (m ∈ [x^(1/3), 2x^(1/3)])
İlk terim φ(q₀)·log⁶b/m ≈ φ(q₀)·x^(6ε)/x^(1/3) = φ(q₀)·x^(−1/3+6ε). Böylece S8/S9'un karşılığı R(y) ≤ y^(−1/3+ε) olur. S1'de R ≤ x^(β−1) gerektiğinden β − 1 > −1/3 ⇔ β > 2/3. **En fazla Re s > 2/3 bölgesinde sıfırsızlık** elde edilir (½ < Re s ≤ 2/3 kapsanmaz).

## P6 (64 sabiti)
S5'in ilk terimi φ(q₀)·log⁶b/m. S6: log b ≤ 2x^ε ⇒ log⁶b ≤ 2⁶·x^(6ε) = **64**·x^(6ε). S6/S3: m ≥ √x ⇒ 1/m ≤ x^(−1/2). Çarpınca ilk terim ≤ 64·φ(q₀)·x^(−1/2+6ε). Yani 64 = 2⁶: S6'daki 2 çarpanının S5'teki 6. kuvveti. (+3'ün S5'in diğer iki teriminden — |R(x₁)| ve log b·|R₁(x₁)| — her biri/topluca x^(−1/2+6ε) ile sınırlanarak geldiği metinden kesin çıkarılamıyor; **tahmin**.)

## P7 (ε < 1/100 neden)
S2'nin koşulu **(log b)^100 ≤ x** ile S7'nin **log b ≥ x^ε** seçimi (b, exp(x^ε)'u aşan kat): x^(100ε) ≤ (log b)^100 ≤ x gerekir ⇒ 100ε·log x ≤ log x ⇒ ε ≤ 1/100. ε = 1/100'de log b > x^ε (b kesinlikle exp(x^ε)'u aşıyor) olduğundan (log b)^100 > x^(100ε) = x ve koşul bozulur; bu yüzden kesin eşitsizlik ε < 1/100. Ters yönde, ε < 1/100 iken log b ≤ x^ε+1 ≤ 2x^ε ⇒ (log b)^100 ≤ 2^100·x^(100ε) ≤ x büyük x'te sağlanır.

## P8 (ε = 0,005)
(a) x₁^(10⁶) ≤ b ⇔ 10⁶·x^(ε/6) ≤ x^ε ⇔ x^(5ε/6) ≥ 10⁶ ⇔ (5ε/6)·log x ≥ 6·ln 10 = 13,8155.
5ε/6 = 0,0041667 → log x ≥ 13,8155 / 0,0041667 ≈ 3315,7. **log x ≳ 3,3·10³.**

(b) x^(10⁶) ≤ x₁ ⇔ 10⁶·L ≤ exp(L/1200) (L = log x, ε/6 = 1/1200) ⇔ 13,8155 + ln L ≤ L/1200.
- L = 28 000: sağ 23,33; sol 13,8155+10,240 = 24,06 → sağlanmaz
- L = 28 900: sağ 24,083; sol 13,8155+10,272 = 24,087 → sağlanmaz (kıl payı)
- L = 28 920: sağ 24,100; sol 24,088 → sağlanır
- L = 30 000: sağ 25,0; sol 24,12 → sağlanır
**log x ≳ 2,9·10⁴.**

Okunan dosyalar:
- grh-lean/rontgen-out/matematik/MATEMATIK-METNI.md
- grh-lean/rontgen-out/matematik/tahmin-v1/GOREVLER.md
