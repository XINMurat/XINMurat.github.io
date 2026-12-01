---
layout: evidence
title: "Tahmin turu v1 · cevaplar (okuyucu A)"
lang: tr
---

# Tahmin turu v1 · cevaplar (okuyucu A)

Ortak ölçekler (S7): log b ∈ [x^ε, x^ε+1], log x₁ ≈ x^(ε/6) (taban nedeniyle log x₁ ≤ x^(ε/6)), m ∈ [√x, 2√x) (S3).
S2'nin ilk dört koşulu bu ölçeklerle:
1. (log b)^100 ≤ x  ⇔ yaklaşık x^(100ε) ≤ x
2. x^(10⁶) ≤ x₁  ⇔ 10⁶·log x ≤ x^(ε/6)
3. x₁^(10⁶) ≤ b  ⇔ 10⁶·x^(ε/6) ≤ x^ε
4. (log x₁)^6 ≤ log b  ⇔ x^(6·ε/6) = x^ε ≤ log b (S7'de tam sınırda; log b ≥ x^ε ve log x₁ ≤ x^(ε/6) ile sağlanır)

## P1 (ε/7)
log x₁ ≈ x^(ε/7). Koşul 2: 10⁶ log x ≤ x^(ε/7), büyük x'te doğru (polinom > log). Koşul 3: 10⁶ x^(ε/7) ≤ x^ε, doğru (ε/7 < ε). Koşul 4: x^(6ε/7) ≤ x^ε, doğru, hatta pay açılır. Koşul 1 x₁'e bağlı değil. **Hiçbiri bozulmaz.** (S6'daki x^(ε/12) ≤ log x₁ de korunur.) Kullanılan: S2, S7, S6.

## P2 (ε/5)
Koşul 4: (log x₁)^6 ≈ x^(6ε/5) > x^ε + 1 ≥ log b büyük x'te → **bozulur**. Koşul 2: 10⁶ log x ≤ x^(ε/5), doğru. Koşul 3: 10⁶ x^(ε/5) ≤ x^ε, doğru. Koşul 1 etkilenmez. **Yalnız koşul 4 bozulur.** Kullanılan: S2, S7.

## P3 (log b ≈ x^(2ε))
(a) Koşul 1: (log b)^100 ≈ x^(200ε) ≤ x için 200ε < 1 gerekir; **1/200 ≤ ε < 1/100 için koşul 1 bozulur** (ε = 1/200'de (x^(1/100)+1)^100 > x olduğundan sınır da bozulur). Koşul 3: 10⁶x^(ε/6) ≤ x^(2ε) doğru; koşul 4: x^ε ≤ x^(2ε) doğru; koşul 2 etkilenmez.
(b) S5'in ilk terimi φ(q₀)·log⁶b/m ≤ φ(q₀)·(2x^(2ε))^6/√x = 64 φ(q₀) x^(−1/2+12ε). **Üs −1/2 + 12ε** olur (log b ≤ 2x^(2ε) varsayımıyla sabit yine 64). Kullanılan: S2, S3, S5, S6 (benzeri), S8.

## P4 (log⁷ b)
log b ≤ 2x^ε (S6), m ≥ √x (S3/S6): φ(q₀)·(2x^ε)^7/√x = 128 φ(q₀) x^(−1/2+7ε). S8: **R ≤ (128 φ(q₀) + 3)·x^(−1/2+7ε)** (+3'ün değişmediği varsayımıyla; diğer iki terimin sınırı metinde yok — bu kısım tahmin). **Sonuç yine çıkar:** ε keyfi küçük seçilebildiğinden, S9'daki y^(−1/2+ε') için ε = ε'/8 gibi alınıp sabit yutulur (ve tam sayı→gerçel geçişi aynen); S1 ve S10 değişmez. Kullanılan: S3, S5, S6, S8, S9, S1, S10.

## P5 (m ∈ [x^(1/3), 2x^(1/3)])
İlk terim φ·64 x^(6ε)/x^(1/3) = 64φ x^(−1/3+6ε). S8 → x^(−1/3+6ε), S9 → R(y) ≤ y^(−1/3+ε'). S1'de x^(β−1) = x^(−1/3+ε') ⇒ β = 2/3 + ε', ε' keyfi küçük. **En fazla Re s > 2/3 bölgesinde sıfırsızlık** (S1 β > ½ istediğinden β = 2/3+ε' uygundur). Kullanılan: S1, S3, S5, S6, S8, S9.

## P6 (64 sabiti)
S5'in ilk terimi φ(q₀)·log⁶b/m. S6: log b ≤ 2x^ε ⇒ log⁶b ≤ 2⁶ x^(6ε) = 64 x^(6ε). S6/S3: m ≥ √x ⇒ 1/m ≤ x^(−1/2). Çarpınca 64 φ(q₀) x^(−1/2+6ε). Yani **64 = 2⁶**, S6'daki "2" çarpanının S5'teki 6. kuvvetinden gelir. (+3'ün kalan iki terimden — |R(x₁)| ve log b·|R₁(x₁)| — geldiği tahmin; metinde gösterilmiyor.)

## P7 (ε < 1/100)
S2'nin **koşul 1'i** (log b)^100 ≤ x ve S7'nin **log b ≥ x^ε** seçimi: (log b)^100 ≥ x^(100ε). Bu ≤ x olmalı ⇒ 100ε ≤ 1. ε = 1/100'de log b ≥ x^(1/100) ve yuvarlama (b'nin x^ε'u **aşan** kat olması, log b > x^ε) ile (log b)^100 > x olur; dolayısıyla **ε < 1/100** zorunlu. Diğer koşullar (2–4) her ε > 0 için büyük x'te sağlanır, ε'a üst sınır koymaz.

## P8 (ε = 0,005)
(a) x₁^(10⁶) ≤ b ⇔ 10⁶ x^(ε/6) ≤ x^ε ⇔ 10⁶ ≤ x^(5ε/6) = x^(0,0041667) ⇔ log x ≥ ln(10⁶)/0,0041667 = 13,8155 × 240 ≈ 3315.
**log x ≥ ≈ 3,3·10³.**
(b) x^(10⁶) ≤ x₁ ⇔ 10⁶·L ≤ exp(L/1200) (L = log x, ε/6 = 1/1200) ⇔ L/1200 ≥ 13,8155 + ln L.
- L = 28 800: 24,00 vs 13,8155 + 10,268 = 24,08 → sağlanmaz
- L = 28 900: 24,083 vs 13,8155 + 10,272 = 24,087 → sınırda
- L = 29 000: 24,167 vs 13,8155 + 10,275 = 24,09 → sağlanır
**log x ≥ ≈ 2,9·10⁴.**

Okunan dosyalar:
- grh-lean/rontgen-out/matematik/MATEMATIK-METNI.md
- grh-lean/rontgen-out/matematik/tahmin-v1/GOREVLER.md
