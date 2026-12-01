---
layout: evidence
title: "The main chain of the short proof, in mathematical notation (pilot)"
lang: en
translation_of: MATEMATIK-METNI.html
---

# The main chain of the short proof, in mathematical notation (pilot)

Version 3 · 2026-12-01 (the three minor differences from the back-check and the gaps from item coverage were fixed) · Source: `lsernau/grh-lean` @ `72fead10`; paths relative to `grh/src/`. Each statement is a
translation of the statement in Lean, not of its proof. The translation was made with model assistance; a separate reader checked it against the source (`GERI-KONTROL.md`).
This text says nothing about the correctness of the proof.

## Notation

- q₀: a positive multiple of 18480; d: a prime with d ≡ q₀/2 − 1 (mod q₀); φ: Euler's function.
- λ(n) = Λ(n)·(1 − (n/d)) if n ≡ 1 (mod q₀); otherwise 0. (n/d) is the Legendre symbol, Λ the von Mangoldt function.
- Remainder: $R_{q_0}(y) = \sum_{n \le y} \lambda(n)\left(\frac1n - \frac1y\right) - \frac{\log y}{\varphi(q_0)} - c$, where c is the constant that makes $R \to 0$.
- Data D (`Data P`, P = (q₀, d)): integer scales x, x₁, b; a = x·b; integer m (a power of 2); the field E = K(ζ_{q₁}),
  K = ℚ(√−d); f = number of infinite places of E; q₁ = 3·l₀·m²²·q₀ (the order of the root of unity generating E).
- rem (`totalRemainder`): the total remainder of weighted sums over primes with their expected values subtracted.
- $R_1$: the same remainder, with 1 instead of q₀ (every n ≡ 1 mod 1).
- $C_P$ (`P.constantBound`): a number bounding the constants that depend only on q₀ and d; at least 64, q₀, d and φ(q₀).

**Variable types.**

| Variable | Type |
|---|---|
| q₀, d₀, d, N, m, x (in S6–S8), x₁, b | natural number (ℕ); q₀ ≠ 0, N ≠ 0 |
| x (in S1), y (in S9), β, ε | real number (ℝ) |
| d (every d in S1) | prime number |
| ρ, s | complex number (ℂ) |
| ψ, χ | Dirichlet character: ψ mod q₀, χ mod N |

## Statements

**S1 · One-sided criterion** (`New/Reduction/Zeros/Criterion.lean:37`).
Let 8 | q₀, d₀ ≡ 7 (mod 8), (d₀, q₀) = 1, β > ½. If for every prime d ≡ d₀ (mod q₀), for sufficiently large x,
$R_{q_0}^{(d)}(x) \le x^{\beta-1}$ (x real), then for every ψ mod q₀ and Re ρ > β, ρ ≠ 1: $L(\rho,\psi) \neq 0$.

**S2 · Scale conditions** (`New/Reduction/MainInequality.lean:80-85`, `New/Reduction/Data/Sizes.lean:44-63`).
$(\log b)^{100} \le x,\quad x^{10^6} \le x_1,\quad x_1^{10^6} \le b,\quad (\log x_1)^6 \le \log b,\quad \log\log b \ge 10^{12}\,C_P$.

**S3 · Range of m** (`New/Reduction/Data/AdmissibleData.lean:113-114`, `Sizes.lean:69`).
$\sqrt{x} \le m \le 2\sqrt{x}$, i.e. $x \le m^2 \le 4x$.

**S4 · Main inequality** (`New/Reduction/MainInequality.lean:87-88`).
For every D satisfying the scale conditions in S2, $m \cdot \mathrm{rem} \le f \cdot a \cdot \log^5 b$.

**S5 · Bound on the remainder** (`New/Reduction/OneSidedBound.lean:33-35`).
$R_{q_0}(x) \le \dfrac{\varphi(q_0)\,\log^6 b}{m} + |R_{q_0}(x_1)| + \log b\cdot|R_1(x_1)|$.

**S6 · Existence of data and scales** (`New/Reduction/OneSidedBound.lean:68-76`).
For fixed P = (q₀, d) and 0 < ε < 1/100, for every sufficiently large **integer** x there is a D: $D.x = x$, $\log b \le 2x^{\varepsilon}$, $\sqrt{x} \le m$, $x^{\varepsilon/12} \le \log x_1$.

**S7 · Choice of m and b** (`New/Reduction/Data/Existence.lean:898-906`, docstring 890-897). For fixed P and 0 < ε < 1/100, for every sufficiently large integer x there is a D with D.x = x, and:
m is the smallest power of 2 greater than or equal to √x; $x_1 = \lfloor \exp(x^{\varepsilon/6}) \rfloor$; b is the smallest multiple of $q_1 x_1$ exceeding $\exp(x^{\varepsilon})$;
$x^{\varepsilon} \le \log b \le x^{\varepsilon}+1$ and $x^{\varepsilon/6} - 1 \le \log x_1$.

**S8 · One-sided bound on integers** (`New/Reduction/OneSidedBound.lean:123-128`).
For 0 < ε < 1/100, for sufficiently large integers x, $R_{q_0}(x) \le (64\,\varphi(q_0) + 3)\, x^{-1/2 + 6\varepsilon}$.

**S9 · On real numbers** (`New/Reduction/OneSidedBound.lean:198-203`).
For 18480 | q₀, d prime with d ≡ q₀/2 − 1 (mod q₀), and every ε > 0, for sufficiently large y, $R_{q_0}(y) \le y^{-1/2+\varepsilon}$.

**S10 · Conclusion** (`New/Reduction/OneSidedBound.lean:239`).
For every N ≥ 1, every χ mod N and every complex s with Re s > ½, $L(s,\chi) \ne 0$ (except s = 1 for the trivial character). Proof: S1 is applied with S9, with q₀ = 18480·q, d₀ = q₀/2 − 1
and ½ < β < Re ρ.

## Chain

S6/S7 → S2, S3 hold → S4 → S5 → (with log b ≈ x^ε from S7 and m ≥ √x from S3) S8 → S9 → S1 → S10.
