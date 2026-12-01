---
layout: evidence
title: "Kısa ispatın ana zinciri, matematik notasyonunda (pilot)"
lang: tr
---

# Kısa ispatın ana zinciri, matematik notasyonunda (pilot)

Sürüm 2 · 2026-12-01 (geri kontroldeki üç küçük fark düzeltildi) · Kaynak: `lsernau/grh-lean` @ `72fead10`; yollar `grh/src/`e göre. Her ifade Lean'deki önermenin
çevirisidir; ispatı değil. Çeviri model yardımıyla yapıldı; ayrı bir okuyucu kaynağa karşı denetledi (`GERI-KONTROL.md`).
Bu metin ispatın doğruluğu hakkında bir şey söylemez.

## Gösterim

- q₀: 18480'in pozitif bir katı; d: d ≡ q₀/2 − 1 (mod q₀) olan bir asal; φ: Euler fonksiyonu.
- λ(n) = Λ(n)·(1 − (n/d)), n ≡ 1 (mod q₀) ise; aksi hâlde 0. (n/d) Legendre sembolü, Λ von Mangoldt fonksiyonu.
- Kalan: $R_{q_0}(y) = \sum_{n \le y} \lambda(n)\left(\frac1n - \frac1y\right) - \frac{\log y}{\varphi(q_0)} - c$, burada c, $R \to 0$ yapan sabit.
- Veri D: tam sayı ölçekleri x, x₁, b; a = x·b; tam sayı m (bir 2 kuvveti); f = E cisminin sonsuz yer sayısı.

## İfadeler

**S1 · Tek yönlü ölçüt** (`New/Reduction/Zeros/Criterion.lean:37`).
8 | q₀, d₀ ≡ 7 (mod 8), (d₀, q₀) = 1, β > ½ olsun. Her d ≡ d₀ (mod q₀) asalı için yeterince büyük x'lerde
$R_{q_0}^{(d)}(x) \le x^{\beta-1}$ ise, her ψ mod q₀ ve Re ρ > β, ρ ≠ 1 için $L(\rho,\psi) \neq 0$.

**S2 · Ölçek koşulları** (`New/Reduction/MainInequality.lean:80-85`, `New/Reduction/Data/Sizes.lean:44-63`).
$(\log b)^{100} \le x,\quad x^{10^6} \le x_1,\quad x_1^{10^6} \le b,\quad (\log x_1)^6 \le \log b,\quad \log\log b \ge 10^{12}\,C_P$.

**S3 · m'nin aralığı** (`New/Reduction/Data/AdmissibleData.lean:113-114`, `Sizes.lean:69`).
$\sqrt{x} \le m \le 2\sqrt{x}$, yani $x \le m^2 \le 4x$.

**S4 · Ana eşitsizlik** (`New/Reduction/MainInequality.lean:87-88`).
$m \cdot \mathrm{rem} \le f \cdot a \cdot \log^5 b$.

**S5 · Kalanın sınırı** (`New/Reduction/OneSidedBound.lean:33-35`).
$R_{q_0}(x) \le \dfrac{\varphi(q_0)\,\log^6 b}{m} + |R_{q_0}(x_1)| + \log b\cdot|R_1(x_1)|$.

**S6 · Verinin varlığı ve ölçekler** (`New/Reduction/OneSidedBound.lean:68-76`).
Sabit P = (q₀, d) ve 0 < ε < 1/100 için yeterince büyük her **tam sayı** x'te bir D vardır: $D.x = x$, $\log b \le 2x^{\varepsilon}$, $\sqrt{x} \le m$, $x^{\varepsilon/12} \le \log x_1$.

**S7 · m ve b'nin seçimi** (`New/Reduction/Data/Existence.lean:898-906`, docstring 890-897). Yeterince büyük her tam sayı x için:
m, √x'ten büyük ya da eşit en küçük 2 kuvveti; $x_1 = \lfloor \exp(x^{\varepsilon/6}) \rfloor$; b, $\exp(x^{\varepsilon})$'u aşan, $q_1 x_1$'in en küçük katı;
$x^{\varepsilon} \le \log b \le x^{\varepsilon}+1$.

**S8 · Tam sayılarda tek yönlü sınır** (`New/Reduction/OneSidedBound.lean:123-128`).
0 < ε < 1/100 için yeterince büyük tam sayı x'lerde $R_{q_0}(x) \le (64\,\varphi(q_0) + 3)\, x^{-1/2 + 6\varepsilon}$.

**S9 · Gerçel sayılarda** (`New/Reduction/OneSidedBound.lean:198-203`).
18480 | q₀, d asal ve d ≡ q₀/2 − 1 (mod q₀) ve her ε > 0 için yeterince büyük y'lerde $R_{q_0}(y) \le y^{-1/2+\varepsilon}$.

**S10 · Sonuç** (`New/Reduction/OneSidedBound.lean:239`).
Her Dirichlet karakteri χ ve Re s > ½ için $L(s,\chi) \ne 0$ (aşikâr karakterde s = 1 hariç). İspat: q₀ = 18480·q, d₀ = q₀/2 − 1
ve ½ < β < Re ρ ile S1, S9'la uygulanır.

## Zincir

S6/S7 → S2, S3 sağlanır → S4 → S5 → (S7'deki log b ≈ x^ε ve S3'teki m ≥ √x ile) S8 → S9 → S1 → S10.
