---
layout: evidence
title: "Önerme öğeleri (S1–S10)"
lang: tr
---

# Önerme öğeleri (S1–S10)

Kök: `grh-lean/grh/src/`. Kısaltmalar: CR = New/Reduction/Zeros/Criterion.lean, MI = New/Reduction/MainInequality.lean, SZ = New/Reduction/Data/Sizes.lean, AD = New/Reduction/Data/AdmissibleData.lean, OSB = New/Reduction/OneSidedBound.lean, EX = New/Reduction/Data/Existence.lean, ST = Statements.lean.
Atlanan teknik öğeler: evren seviyeleri, `open`/`namespace`, `Primes` alt tipinden ℕ'ye dönüşüm (coercion), ℕ→ℝ dönüşümleri (`(x : ℝ)`), adlandırılmış örnek etiketleri (`hd_prime`) ve `ε` aralığının iki hipoteze bölünmesi gibi biçimsel ayrıntılar.

## S1 `New.LFunction_ne_zero_of_primeRemainder_le`
1. S1.1 [B] q₀ : ℕ — CR:37
2. S1.2 [V] [NeZero q₀] — CR:37
3. S1.3 [V] hq₀ : 8 ∣ q₀ — CR:37
4. S1.4 [C] 8 (q₀'ın böleni) — CR:37
5. S1.5 [B] d₀ : ℕ — CR:37
6. S1.6 [V] hd₀_mod : d₀ % 8 = 7 — CR:38
7. S1.7 [C] 8 (modül) — CR:38
8. S1.8 [C] 7 (kalıntı) — CR:38
9. S1.9 [V] hd₀_cop : d₀ ile q₀ aralarında asal — CR:38
10. S1.10 [B] β : ℝ — CR:38
11. S1.11 [V] hβ : 1/2 < β — CR:38
12. S1.12 [C] 1/2 — CR:38
13. S1.13 [V] h_bound (tek-yanlı kalan sınırı hipotezi) — CR:39-40
14. S1.14 [N] ∀ d : Primes — CR:39
15. S1.15 [V] (iç) d ≡ d₀ [MOD q₀] — CR:39
16. S1.16 [N] ∀ᶠ x : ℝ in atTop — CR:40
17. S1.17 [S] (hipotez içi eşitsizlik) primeRemainder d q₀ x ≤ x^(β−1) — CR:40
18. S1.18 [C] üs β − 1 (sabit 1) — CR:40
19. S1.19 [B] ψ : DirichletCharacter ℂ q₀ — CR:41
20. S1.20 [B] ρ : ℂ — CR:41
21. S1.21 [V] hρ_ne : ρ ≠ 1 — CR:41
22. S1.22 [V] hρ_re : β < Re ρ — CR:41
23. S1.23 [S] L(ρ, ψ) ≠ 0 — CR:42

## S2 Ölçek koşulları (docstring + dört lemma)
1. S2.1 [B] P : Parameters (örtük) — MI:84 / SZ:40
2. S2.2 [B] D : Data P — SZ:40
3. S2.3 [V] P: q₀, 18480'in katı (docstring) — MI:83
4. S2.4 [C] 18480 — MI:83
5. S2.5 [V] P: d asal, d ≡ q₀/2 − 1 mod q₀ (docstring) — MI:83
6. S2.6 [C] 2 ve 1 (q₀/2 − 1) — MI:83
7. S2.7 [V] x, x₁, b tamsayı ölçekler (docstring) — MI:84
8. S2.8 [S] (log b)^100 ≤ x (docstring) — MI:84
9. S2.9 [S] x^10⁶ ≤ x₁ (docstring) — MI:84
10. S2.10 [S] x₁^10⁶ ≤ b (docstring) — MI:84
11. S2.11 [S] log log b ≥ 10¹² · P.constantBound (docstring) — MI:85
12. S2.12 [C] 10¹² — MI:85
13. S2.13 [S] x_pow_le_x₁: D.x^1000000 ≤ D.x₁ — SZ:46
14. S2.14 [C] 1000000 (x üssü) — SZ:46
15. S2.15 [S] x₁_pow_le_b: D.x₁^1000000 ≤ D.b — SZ:52
16. S2.16 [C] 1000000 (x₁ üssü) — SZ:52
17. S2.17 [S] logX₁_pow_le_logB: (log x₁)^6 ≤ log b — SZ:58
18. S2.18 [C] 6 — SZ:58
19. S2.19 [S] logB_pow_le_x: (log b)^100 ≤ D.x — SZ:63
20. S2.20 [C] 100 — SZ:63

## S3 `m_mem` ve `m_sq_mem_Icc`
1. S3.1 [B] P : Parameters (örtük) — SZ:40
2. S3.2 [B] D : Data P (AD'de yapı alanı) — SZ:40
3. S3.3 [B] m : ℕ (alan) — AD:108
4. S3.4 [B] logX (x = exp logX) — AD:113
5. S3.5 [S] m_mem alt sınır: exp(logX/2) ≤ m — AD:113-114
6. S3.6 [S] m_mem üst sınır: m ≤ 2·exp(logX/2) — AD:114
7. S3.7 [C] 1/2 (üs, logX/2) — AD:114
8. S3.8 [C] 2 (üst sınır çarpanı) — AD:114
9. S3.9 [S] m_sq_mem_Icc alt: x ≤ m² — SZ:69
10. S3.10 [S] m_sq_mem_Icc üst: m² ≤ 4x — SZ:69
11. S3.11 [C] 2 (kare üssü) — SZ:69
12. S3.12 [C] 4 — SZ:69

## S4 `star_inequality`
1. S4.1 [B] P : Parameters (örtük) — MI:87
2. S4.2 [B] D : Data P — MI:87
3. S4.3 [V] D'nin ölçek koşulları (S2'deki kısıtlar Data yapısına gömülü) — MI:82-85
4. S4.4 [S] m · totalRemainder ≤ f · a · (log b)^5 — MI:88
5. S4.5 [C] 5 — MI:88

## S5 `Data.primeRemainder_le`
1. S5.1 [B] P : Parameters (örtük) — OSB:33
2. S5.2 [B] D : Data P — OSB:33
3. S5.3 [S] R_{q₀}(x) ≤ φ(q₀)(log b)^6/m + |R_{q₀}(x₁)| + log b·|R₁(x₁)| (tek eşitsizlik, üç terimli sağ taraf) — OSB:34-35
4. S5.4 [C] 6 (log b üssü) — OSB:34
5. S5.5 [C] 1 (ikinci kalanın modülü q = 1) — OSB:35

## S6 `eventually_exists_data_scales`
1. S6.1 [B] P : Parameters (açık) — OSB:74
2. S6.2 [B] ε : ℝ — OSB:74
3. S6.3 [V] hε : 0 < ε — OSB:74
4. S6.4 [V] hε_lt : ε < 1/100 — OSB:74
5. S6.5 [C] 1/100 — OSB:74
6. S6.6 [N] ∀ᶠ x : ℕ in atTop — OSB:75
7. S6.7 [N] ∃ D : Data P — OSB:75
8. S6.8 [S] D.x = x — OSB:75
9. S6.9 [S] log b ≤ 2·x^ε — OSB:75
10. S6.10 [C] 2 — OSB:75
11. S6.11 [S] x^(1/2) ≤ m — OSB:76
12. S6.12 [C] 1/2 — OSB:76
13. S6.13 [S] x^(ε/12) ≤ log x₁ — OSB:76
14. S6.14 [C] 12 — OSB:76

## S7 `eventually_exists_data` (yalnız m, x₁, b, log b)
1. S7.1 [B] P : Parameters — EX:898
2. S7.2 [B] ε : ℝ — EX:898
3. S7.3 [V] hε : 0 < ε — EX:898
4. S7.4 [V] hε_lt : ε < 1/100 — EX:898
5. S7.5 [C] 1/100 — EX:898
6. S7.6 [N] ∀ᶠ x : ℕ in atTop — EX:899
7. S7.7 [N] ∃ D : Data P — EX:899
8. S7.8 [S] D.natX = x — EX:900
9. S7.9 [S] x₁ = ⌊exp(x^(ε/6))⌋ — EX:901
10. S7.10 [C] 6 (ε/6) — EX:901
11. S7.11 [S] b = en küçük b ∈ ℕ: q₁·x₁ ∣ b ve exp(x^ε) < b — EX:902
12. S7.12 [S] m = en küçük 2-kuvveti n ile √x ≤ n — EX:903
13. S7.13 [C] 2 (taban) — EX:903
14. S7.14 [S] x^(ε/6) − 1 ≤ log x₁ — EX:905
15. S7.15 [C] 1 (çıkarılan) — EX:905
16. S7.16 [S] x^ε ≤ log b — EX:906
17. S7.17 [S] log b ≤ x^ε + 1 — EX:906
18. S7.18 [C] 1 (eklenen) — EX:906
(Atlandı, kapsam dışı: r ile ilgili EX:904.)

## S8 `eventually_primeRemainder_natCast_le`
1. S8.1 [B] P : Parameters — OSB:125
2. S8.2 [B] ε : ℝ — OSB:125
3. S8.3 [V] hε : 0 < ε — OSB:125
4. S8.4 [V] hε_lt : ε < 1/100 — OSB:126
5. S8.5 [C] 1/100 — OSB:126
6. S8.6 [N] ∀ᶠ x : ℕ in atTop — OSB:127
7. S8.7 [S] R_{q₀}(x) ≤ (64 φ(q₀) + 3) · x^(−1/2 + 6ε) — OSB:128
8. S8.8 [C] 64 — OSB:128
9. S8.9 [C] 3 — OSB:128
10. S8.10 [C] −1/2 (üs) — OSB:128
11. S8.11 [C] 6 (ε katsayısı) — OSB:128

## S9 `eventually_primeRemainder_le_rpow`
1. S9.1 [B] q₀ : ℕ — OSB:200
2. S9.2 [V] [NeZero q₀] — OSB:200
3. S9.3 [V] hq₀ : 18480 ∣ q₀ — OSB:200
4. S9.4 [C] 18480 — OSB:200
5. S9.5 [B] d : ℕ — OSB:200
6. S9.6 [V] [Fact d.Prime] — OSB:201
7. S9.7 [V] hd : d ≡ q₀/2 − 1 [MOD q₀] — OSB:201
8. S9.8 [C] 2 ve 1 (q₀/2 − 1) — OSB:201
9. S9.9 [B] ε : ℝ — OSB:201
10. S9.10 [V] hε : 0 < ε — OSB:201
11. S9.11 [N] ∀ᶠ y : ℝ in atTop — OSB:202
12. S9.12 [S] primeRemainder d q₀ y ≤ y^(−1/2 + ε) — OSB:202
13. S9.13 [C] −1/2 (üs) — OSB:202

## S10 `grh` / `DirichletLNonvanishingRightOfHalf`
1. S10.1 [S] grh : DirichletLNonvanishingRightOfHalf (hipotezsiz teorem) — OSB:239
2. S10.2 [N] ∀ N : ℕ — ST:7
3. S10.3 [V] [NeZero N] — ST:7
4. S10.4 [N] ∀ χ : DirichletCharacter ℂ N — ST:7
5. S10.5 [N] ∀ s : ℂ — ST:7
6. S10.6 [V] 1/2 < Re s — ST:8
7. S10.7 [C] 1/2 — ST:8
8. S10.8 [V] χ ≠ 1 ∨ s ≠ 1 — ST:8
9. S10.9 [S] L(s, χ) ≠ 0 — ST:8

## Öğe sayıları

| Önerme | [B] | [V] | [N] | [S] | [C] | Toplam |
|---|---|---|---|---|---|---|
| S1 | 5 | 9 | 2 | 2 | 5 | 23 |
| S2 | 2 | 3 | 0 | 8 | 7 | 20 |
| S3 | 4 | 0 | 0 | 4 | 4 | 12 |
| S4 | 2 | 1 | 0 | 1 | 1 | 5 |
| S5 | 2 | 0 | 0 | 1 | 2 | 5 |
| S6 | 2 | 2 | 2 | 4 | 4 | 14 |
| S7 | 2 | 2 | 2 | 7 | 5 | 18 |
| S8 | 2 | 2 | 1 | 1 | 5 | 11 |
| S9 | 3 | 5 | 1 | 1 | 3 | 13 |
| S10 | 0 | 3 | 3 | 2 | 1 | 9 |
| **Toplam** | 24 | 27 | 11 | 31 | 37 | **130** |
