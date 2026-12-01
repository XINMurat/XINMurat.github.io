---
layout: evidence
title: "Where the exponent ½ comes from: a computation from the source in the short version"
lang: en
translation_of: yarim-uss-turetimi.html
---

# Where the exponent ½ comes from: a computation from the source in the short version

Date: 2026-12-01. Short track (`lsernau/grh-lean` @ `72fead10`). Paths are relative to `grh/src/`. This note does not assess the correctness of the proof;
what was read are statements, file comments and two short computation bodies.

## The computation, step by step [K]

1. **Main inequality:** m · rem ≤ f · a · log⁵ b. `New/Reduction/MainInequality.lean:87`
2. **Dividing by m:** dividing the main inequality by m and using `f = φ(q₀)·#Φ_a` and `#Φ_a ≤ #Φ_b · log b` gives
   R(x) ≤ φ(q₀) · log⁶ b / m + |R(x₁)| + log b · |R₁(x₁)|. `New/Reduction/OneSidedBound.lean:33-67`
3. **Choice of m:** m is the smallest power of 2 greater than or equal to √x; hence √x ≤ m ≤ 2√x.
   `New/Reduction/Data/Existence.lean:378-384`, field `New/Reduction/Data/AdmissibleData.lean:113-114`
4. **Choice of b:** log b ≈ x^ε (x^ε ≤ log b ≤ x^ε + 1); x₁ = ⌊exp(x^(ε/6))⌋. `New/Reduction/Data/Existence.lean:892-897`
5. **Combining:** log⁶ b ≤ (2x^ε)⁶ and m ≥ √x ⇒ first term ≤ 64 φ(q₀) · x^(6ε) / √x. The two terms at scale x₁ are very small by the prime
   number theorem. Result: R(x) ≤ (64 φ(q₀) + 3) · x^(−1/2 + 6ε). `New/Reduction/OneSidedBound.lean:123-152`
6. **ε → 0:** for every ε > 0, R(y) ≤ y^(−1/2+ε) (`:198-222`); the criterion turns this into zero-freeness in Re s > ½ (`:239`).

**In one sentence:** the error is at scale 1/m, and since m ≈ √x is chosen it is x^(−1/2); the x^(6ε) loss comes from log⁶ b, i.e. from the choice log b ≈ x^ε.

## Why is m not chosen larger? (open)

The computation uses only the **lower** bound (m ≥ √x). The upper bound m ≤ 2√x feeds the scale table: the degree of m in x is ½ and the other
quantities depend on it (`New/Reduction/Data/Sizes.lean:10-25`):

- n_m = k + m(t + 1), degree 11/2;
- 2^s = m²² ≤ f ≤ q₁ ≤ x¹² (the field grows with m);
- log N ∈ [m log b, 30 m log b] (the level grows exponentially with m), `New/Reduction/Data/LevelAndTwists.lean:240-243`.

No comment or statement was found showing which inequality would break if m were chosen larger. The Stepanov balance (gain with m,
cost with m²; balance at m ≈ √x) remains an **interpretation** [Y]. To verify this in the source one would have to trace, one by one, where the scale
comparisons (`le_of_hasLogBound`, `scale_inequalities`) become tight with the upper exponent of m [O].

## With the long version

In the long version m ∈ [x^(1/2−ε/16), 2x^(1/2−ε/16)] (`RankVal`); m is slightly below √x. In the short version m ≥ √x and the loss goes through log b.
The two versions give the same ½ with different ε bookkeeping. In the long version the derivation was not read.
