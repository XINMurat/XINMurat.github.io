---
layout: evidence
title: "Tahmin turu v1 · puanlama"
lang: tr
---

# Tahmin turu v1 · puanlama

Puanlayıcı yalnız GOREVLER.md, ANAHTAR.md, CEVAPLAR-A.md ve CEVAPLAR-B.md dosyalarını okudu. Puanlar anahtara göredir.

| Görev | A | B |
|---|---|---|
| P1 | 2 | 2 |
| P2 | 2 | 2 |
| P3 | 2 | 2 |
| P4 | 2 | 2 |
| P5 | 2 | 2 |
| P6 | 2 | 2 |
| P7 | 2 | 2 |
| P8 | 2 | 2 |
| **Toplam** | **16/16** | **16/16** |

## Gerekçeler

### Okuyucu A
- **P1 (2):** "Hiçbiri bozulmaz" diyor; dört koşulu anahtardaki üs karşılaştırmalarıyla tek tek doğruluyor.
- **P2 (2):** Yalnız (log x₁)^6 ≤ log b koşulunun x^(6ε/5) > x^ε yüzünden bozulduğunu gösteriyor, ötekilerin sağlandığını da belirtiyor.
- **P3 (2):** (a) x^(200ε) ≤ x üzerinden koşul 1'in ε > 1/200 için bozulduğunu, koşul 3 ve 4'ün gevşediğini söylüyor (sınırı ε = 1/200'ü de dahil etmesi küçük bir incelik, anahtarla çelişmiyor). (b) Üs −1/2 + 12ε.
- **P4 (2):** Sabit 128φ(q₀) + 3, üs −1/2 + 7ε; ε keyfi olduğu için S9/S10'un yine çıktığını gerekçelendiriyor.
- **P5 (2):** İlk terim x^(6ε−1/3) ⇒ β = 2/3 + ε′ ⇒ Re s > 2/3.
- **P6 (2):** 64 = 2⁶, S6'daki log b ≤ 2x^ε ve m ≥ √x ile S5'in ilk teriminden doğru çıkarılıyor.
- **P7 (2):** S2'deki (log b)^100 ≤ x ile S7'deki log b ≥ x^ε ⇒ x^(100ε) ≤ x ⇒ ε ≤ 1/100; kesin eşitsizliği de gerekçelendiriyor.
- **P8 (2):** (a) ≈ 3315 (anahtar 3316, ±%5 içinde); (b) ≈ 2,9·10⁴ (anahtar 2,89·10⁴, aynı mertebe ve ±%20 içinde); ikisinin de hesabı gösterilmiş.

### Okuyucu B
- **P1 (2):** "Hiçbiri bozulmaz"; dört koşulu doğru üs karşılaştırmalarıyla tek tek inceliyor.
- **P2 (2):** Yalnız (log x₁)^6 ≤ log b bozuluyor; gerekçe anahtarla aynı.
- **P3 (2):** (a) Koşul 1, 1/200 < ε < 1/100 için bozuluyor; koşul 3 ve 4 gevşiyor. (b) Üs −1/2 + 12ε.
- **P4 (2):** Sabit 128φ(q₀) + 3, üs −1/2 + 7ε; S10'un yine çıktığını ε yerine ε/7 alarak gerekçelendiriyor.
- **P5 (2):** β − 1 > −1/3 ⇒ Re s > 2/3; gerekçe doğru.
- **P6 (2):** 64 = 2⁶, S5 + S6 (log b ≤ 2x^ε, m ≥ √x) ile doğru çıkarılıyor.
- **P7 (2):** Doğru koşulu ve doğru seçimi gösteriyor; ayrıca ters yönü (ε < 1/100 ⇒ koşul sağlanır) da veriyor.
- **P8 (2):** (a) ≈ 3315,7 (±%5 içinde); (b) ≈ 2,9·10⁴ (±%20 içinde); hesap gösterilmiş.

## Anahtarla ilgili notlar
- **P7:** Anahtar sonucu ε ≤ 1/100 olarak veriyor; görev ise ε < 1/100 koşulunu soruyor. İki okuyucu da kesin eşitsizliği, b'nin exp(x^ε)'u aşması (log b > x^ε) üzerinden gerekçelendiriyor. Anahtar bu adımı atlıyor.
- **P3(a):** Anahtar sınır durumunu (ε = 1/200) açık bırakıyor. Aynı log b > x^(2ε) mantığıyla sınırda da bozulma olabilir; A bu durumu dahil ediyor. Fark puanı etkilemedi.
- **P4/P3(b):** Anahtar "+3" teriminin değişmediğini varsayıyor. Metin bunu doğrudan desteklemiyorsa sabit için verilen kesin değer tartışmalıdır. İki okuyucu da bu kısmı "tahmin" olarak işaretlemiş.
