---
layout: evidence
title: "Test sonuçları (testler.py)"
lang: tr
---

# Test sonuçları (testler.py)

## T1 · S2 koşulları S7 seçimleriyle tutarlı mı?
- ε = 0.009: dört koşul log x ≥ 1.585e+04 sonrası birlikte sağlanıyor
- ε = 0.005: dört koşul log x ≥ 3.162e+04 sonrası birlikte sağlanıyor
- ε = 0.001: dört koşul log x ≥ 1.585e+05 sonrası birlikte sağlanıyor
- (log x1)^6 ≤ log b koşulu S7 seçimiyle **tam eşitlik** sınırında: (x^(ε/6))^6 = x^ε. x1 üssündeki 1/6 buradan.
- (log b)^100 ≤ x ⇔ x^(100ε) ≤ x ⇔ ε ≤ 1/100: S6–S8'deki ε < 1/100 koşulu buradan.

## T2 · S5 → S8 zinciri: sabit ve üs
- m ≥ √x, log b ≤ 2x^ε ⇒ ilk terim ≤ φ(q₀)·64·x^(6ε − 1/2); 64 = 2^6 (log⁶ b içindeki 2). S8'deki 64 φ(q₀) ile uyuşuyor.
- Kalan "+3": x1 ölçeğindeki iki terim (asal sayı teoremi); bu test onları kontrol etmiyor.

## T3 · Kâğıt mutasyonları
- m ≥ x^0.4: üs -0.40 + 6ε ⇒ β = 1 + üs = 0.60 ⇒ S1 en fazla Re s > 0.60
- m ≥ x^0.5: üs -0.50 + 6ε ⇒ β = 1 + üs = 0.50 ⇒ S1 en fazla Re s > 0.50
- m ≥ x^0,6 olsaydı: β = 0,4 < ½. S1 β > ½ istiyor; ayrıca R(x) ≤ x^(−0,6) bilinen gerçekle çelişirdi (kritik doğruda sıfırlar var). Yani ½ iki yandan sıkışık: m ≈ √x hem yetiyor hem aşılamaz. [Y: ikinci yarı yorum]
- ε = 0.011 (≥ 1/100): (log b)^100 ≤ x → False (log x = 10^6 için)
- ε = 0.02 (≥ 1/100): (log b)^100 ≤ x → False (log x = 10^6 için)
- x1 = exp(x^(ε/5)) olsaydı: (log x1)^6 ≤ log b → False: 1/6 gerçekten sınırda.
- Bölünen kuvvet log^7 b olsaydı: üs 7ε − 1/2; ε küçültülerek yine ½ (yalnız sabit 2^7).
