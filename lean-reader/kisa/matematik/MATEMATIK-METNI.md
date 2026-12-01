---
layout: evidence
title: "Kısa ispatın ana zinciri, matematik notasyonunda (pilot)"
lang: tr
---

# Kısa ispatın ana zinciri, matematik notasyonunda (pilot)

Sürüm 3 · 2026-12-01 (geri kontroldeki üç küçük fark ve öğe kapsamındaki eksikler düzeltildi) · Kaynak: `lsernau/grh-lean` @ `72fead10`; yollar `grh/src/`e göre. Her ifade Lean'deki önermenin
çevirisidir; ispatı değil. Çeviri model yardımıyla yapıldı; ayrı bir okuyucu kaynağa karşı denetledi (`GERI-KONTROL.md`).
Bu metin ispatın doğruluğu hakkında bir şey söylemez.

## Gösterim

- q₀: 18480'in pozitif bir katı; d: d ≡ q₀/2 − 1 (mod q₀) olan bir asal; φ: Euler fonksiyonu.
- λ(n) = Λ(n)·(1 − (n/d)), n ≡ 1 (mod q₀) ise; aksi hâlde 0. (n/d) Legendre sembolü, Λ von Mangoldt fonksiyonu.
- Kalan: $R_{q_0}(y) = \sum_{n \le y} \lambda(n)\left(\frac1n - \frac1y\right) - \frac{\log y}{\varphi(q_0)} - c$, burada c, $R \to 0$ yapan sabit.
- Veri D (`Data P`, P = (q₀, d)): tam sayı ölçekleri x, x₁, b; a = x·b; tam sayı m (bir 2 kuvveti); E = K(ζ_{q₁}) cismi,
  K = ℚ(√−d); f = E'nin sonsuz yer sayısı; q₁ = 3·l₀·m²²·q₀ (E'yi üreten birim kökünün mertebesi).
- rem (`totalRemainder`): asallar üzerindeki ağırlıklı toplamlardan beklenen değerleri çıkarılmış toplam kalan.
- $R_1$: aynı kalan, q₀ yerine 1 ile (bütün n ≡ 1 mod 1).
- $C_P$ (`P.constantBound`): yalnız q₀ ve d'ye bağlı sabitleri sınırlayan sayı; en az 64, q₀, d ve φ(q₀).

**Değişken türleri.**

| Değişken | Tür |
|---|---|
| q₀, d₀, d, N, m, x (S6–S8'de), x₁, b | doğal sayı (ℕ); q₀ ≠ 0, N ≠ 0 |
| x (S1'de), y (S9'da), β, ε | gerçel sayı (ℝ) |
| d (S1'deki her d) | asal sayı |
| ρ, s | karmaşık sayı (ℂ) |
| ψ, χ | Dirichlet karakteri: ψ mod q₀, χ mod N |

## İfadeler

**S1 · Tek yönlü ölçüt** (`New/Reduction/Zeros/Criterion.lean:37`).
8 | q₀, d₀ ≡ 7 (mod 8), (d₀, q₀) = 1, β > ½ olsun. Her d ≡ d₀ (mod q₀) asalı için yeterince büyük x'lerde
$R_{q_0}^{(d)}(x) \le x^{\beta-1}$ ise (x gerçel), her ψ mod q₀ ve Re ρ > β, ρ ≠ 1 için $L(\rho,\psi) \neq 0$.

**S2 · Ölçek koşulları** (`New/Reduction/MainInequality.lean:80-85`, `New/Reduction/Data/Sizes.lean:44-63`).
$(\log b)^{100} \le x,\quad x^{10^6} \le x_1,\quad x_1^{10^6} \le b,\quad (\log x_1)^6 \le \log b,\quad \log\log b \ge 10^{12}\,C_P$.

**S3 · m'nin aralığı** (`New/Reduction/Data/AdmissibleData.lean:113-114`, `Sizes.lean:69`).
$\sqrt{x} \le m \le 2\sqrt{x}$, yani $x \le m^2 \le 4x$.

**S4 · Ana eşitsizlik** (`New/Reduction/MainInequality.lean:87-88`).
S2'deki ölçek koşullarını sağlayan her D için $m \cdot \mathrm{rem} \le f \cdot a \cdot \log^5 b$.

**S5 · Kalanın sınırı** (`New/Reduction/OneSidedBound.lean:33-35`).
$R_{q_0}(x) \le \dfrac{\varphi(q_0)\,\log^6 b}{m} + |R_{q_0}(x_1)| + \log b\cdot|R_1(x_1)|$.

**S6 · Verinin varlığı ve ölçekler** (`New/Reduction/OneSidedBound.lean:68-76`).
Sabit P = (q₀, d) ve 0 < ε < 1/100 için yeterince büyük her **tam sayı** x'te bir D vardır: $D.x = x$, $\log b \le 2x^{\varepsilon}$, $\sqrt{x} \le m$, $x^{\varepsilon/12} \le \log x_1$.

**S7 · m ve b'nin seçimi** (`New/Reduction/Data/Existence.lean:898-906`, docstring 890-897). Sabit P ve 0 < ε < 1/100 için, yeterince büyük her tam sayı x'te D.x = x olan bir D vardır ve:
m, √x'ten büyük ya da eşit en küçük 2 kuvveti; $x_1 = \lfloor \exp(x^{\varepsilon/6}) \rfloor$; b, $\exp(x^{\varepsilon})$'u aşan, $q_1 x_1$'in en küçük katı;
$x^{\varepsilon} \le \log b \le x^{\varepsilon}+1$ ve $x^{\varepsilon/6} - 1 \le \log x_1$.

**S8 · Tam sayılarda tek yönlü sınır** (`New/Reduction/OneSidedBound.lean:123-128`).
0 < ε < 1/100 için yeterince büyük tam sayı x'lerde $R_{q_0}(x) \le (64\,\varphi(q_0) + 3)\, x^{-1/2 + 6\varepsilon}$.

**S9 · Gerçel sayılarda** (`New/Reduction/OneSidedBound.lean:198-203`).
18480 | q₀, d asal ve d ≡ q₀/2 − 1 (mod q₀) ve her ε > 0 için yeterince büyük y'lerde $R_{q_0}(y) \le y^{-1/2+\varepsilon}$.

**S10 · Sonuç** (`New/Reduction/OneSidedBound.lean:239`).
Her N ≥ 1, her χ mod N ve Re s > ½ olan her karmaşık s için $L(s,\chi) \ne 0$ (aşikâr karakterde s = 1 hariç). İspat: q₀ = 18480·q, d₀ = q₀/2 − 1
ve ½ < β < Re ρ ile S1, S9'la uygulanır.

## Zincir

S6/S7 → S2, S3 sağlanır → S4 → S5 → (S7'deki log b ≈ x^ε ve S3'teki m ≥ √x ile) S8 → S9 → S1 → S10.
