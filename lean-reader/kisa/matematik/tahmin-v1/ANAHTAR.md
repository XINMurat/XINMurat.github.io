---
layout: evidence
title: "Tahmin turu v1 · cevap anahtarı (okuyucuya gösterilmez)"
lang: tr
---

# Tahmin turu v1 · cevap anahtarı (okuyucuya gösterilmez)

Cevaplardan önce `anahtar.py` ile hesaplandı ve hash'lendi. Puan: her görev 0/1/2 (2 = doğru sonuç ve doğru gerekçe; 1 = sonuç doğru
gerekçe eksik ya da kısmen doğru; 0 = yanlış ya da yok).

- **P1:** Hiçbiri. (log x₁)^6 = x^(6ε/7) ≤ x^ε = log b (pay kalır); x₁^(10⁶) ≤ b: 10⁶·x^(ε/7) ≤ x^ε büyük x'te; x^(10⁶) ≤ x₁ ve
  (log b)^100 ≤ x değişmez.
- **P2:** (log x₁)^6 ≤ log b bozulur: x^(6ε/5) > x^ε. Ötekiler büyük x'te sağlanır.
- **P3:** (a) (log b)^100 ≤ x: x^(200ε) ≤ x ⇒ ε ≤ 1/200; 1/200 < ε < 1/100 için bozulur. (log x₁)^6 ≤ log b ve x₁^(10⁶) ≤ b gevşer,
  bozulmaz. (b) log⁶ b ≈ x^(12ε) ⇒ üs −1/2 + 12ε (sabit de değişebilir; üs esas).
- **P4:** log b ≤ 2x^ε ⇒ log⁷ b ≤ 128·x^(7ε): sabit 128 φ(q₀) + 3, üs −1/2 + 7ε. ε her pozitif değeri alabildiği için S9 ve S10 yine çıkar.
- **P5:** İlk terim ~ x^(6ε − 1/3) ⇒ β = 2/3 (+ küçük) ⇒ en fazla Re s > 2/3.
- **P6:** S5'in ilk terimi φ(q₀)·log⁶ b/m; S6'dan log b ≤ 2x^ε ve √x ≤ m ⇒ ≤ φ(q₀)·(2x^ε)^6/√x = 64·φ(q₀)·x^(6ε−1/2).
- **P7:** S2'deki (log b)^100 ≤ x ve S7'deki log b ≥ x^ε ⇒ x^(100ε) ≤ x ⇒ ε ≤ 1/100.
- **P8:** (a) log x ≥ ln(10⁶)/(5ε/6) ≈ 3316. (b) ≈ 2.89e+04 (10⁶·log x ≤ x^(ε/6) çözülerek). Kabul: (a) ±%5, (b) aynı mertebe ve ±%20.
