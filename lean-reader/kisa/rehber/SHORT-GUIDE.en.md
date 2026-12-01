---
layout: evidence
title: "A reading guide to the shortened Lean proof"
lang: tr
---

# A reading guide to the shortened Lean proof

Version 4 · 2026-12-01 · Source: `lsernau/grh-lean` @ `72fead10`. Companion: the guide to the original (long) proof. The
Turkish version (`KISA-REHBER.md`) is the reference text; this is its translation.

**What this guide does not say:** whether the proof is correct. For this version no export query, no build and no kernel check
were run. Most proof bodies were not read; what was read are statements and file comments. Exception: the bodies of four files were translated into mathematics and checked blind (OneSidedBound, MainInequality, LongForms, FitTwistsExist; `matematik/ispatlar/`).

**How to read it:** each claim carries one of three tags.

- **[S]** read in source; file:line given (paths relative to `src/`).
- **[I]** interpretation: our explanation, not written in the source.
- **[U]** unread: the name or place is known, the inside was not checked.

Numerical examples only illustrate a mechanism; they are not the proof's actual values.

---

## 0. In one paragraph

The shortened proof proves the same statements as the original with much less code. The theory is the same and the tools are
simpler. [I]

- A Gram determinant and the product formula replace lattice slopes.
- Only the odd part replaces the whole Sha bound.
- An explicit normal form replaces the formal-group estimates.

The route: an **upper** bound on the prime-counting remainder is enough. That bound comes from a "main inequality", which follows
from three theorems (A, B, C). [S] see the steps below

**A note on names:** here A, B and C are the three inputs of the main inequality. Other expositions may use the same letters for
the results of `Main.lean`; do not confuse them. [I]

## 1. What is proved

- `Main.lean` derives five theorems from `New.grh` by the symmetry of the functional equation. The statements are byte for byte those of the original. [S] `src/Main.lean:5`

**The five theorems proved** [S] `src/Main.lean:5-23`; statements in `Statements.lean`:

| Theorem | What it says |
|---|---|
| `riemannHypothesis` | Mathlib's statement of RH |
| `riemannZeta_eq_zero_re` | every nontrivial zero of ζ has real part ½ (except −2, −4, … and s = 1) |
| `LFunction_ne_zero_of_half_lt_re` | for every Dirichlet character χ, L(s, χ) ≠ 0 for Re s > ½ (except s = 1 for the trivial character) |
| `LFunction_eq_zero_re` | every zero of L(s, χ) with 0 < Re s < 1 has real part ½ |
| `…_of_isPrimitive` | the same for primitive characters |

**The step to RH:** what is really proved is the third (`New.grh`, `src/New/Reduction/OneSidedBound.lean:239`), **zero-freeness in the right half-plane**. The rest follows from it. The
functional equation reflects zeros by ρ ↦ 1 − ρ̄; a zero left of ½ would have its reflection on the right. So zeros with
0 < Re s < 1 lie on Re s = ½. ζ is the L-function of the trivial character, so RH is a special case. [I] (the derivation itself was not read [U])

## 2. The main route: eight steps

1. **From a one-sided bound to zero-freeness.** [S] `src/New/Reduction/Zeros/Criterion.lean:37`; inner proofs [U]
   - Suppose the remainder R(x) stays below x^(β−1) for every suitable d. Then L(ρ, ψ) ≠ 0 for Re ρ > β.
   - Choose a d with no twisted zero in the box. The residue of the Laplace transform cannot be negative, and Landau's lemma forces the residue at ρ to zero.
2. **Choosing d.** There are O(X^(1−δ/2)) bad primes. Σ log p/p diverges over the class, so a good d exists. [S] `src/Lib/Analytic/QuadraticTwist.lean:796`; body [U]
3. **The remainder bound.** With m ∈ [√x, 2√x], R(x) ≤ φ(q₀)·log⁶ b / m + … ; since m ≈ √x, the exponent ½ appears. [S] `src/New/Reduction/OneSidedBound.lean:27-33`
4. **The main inequality: m·rem ≤ f·a·log⁵ b.** The covolume of one family of forms is bounded from both sides. The huge main term cancels and is never computed. [S] `src/New/Reduction/MainInequality.lean:87`
5. **Theorem A, short forms.** The main term is the size of a derivative minus the forced divisibility at inert primes. Each theta lift adds that divisibility once more. [S] `src/New/Reduction/ShortAndEnough.lean:254`
6. **Theorem B, enough forms.** A small second moment means few translates span the target. [S] `src/New/Reduction/ShortAndEnough.lean:448`; the second moment is at `src/New/Spanning/SecondMoment/SpanningTheorem.lean:270`, bodies [U]
7. **Theorem C, integral forms are long.** The volume of an integral family is bounded below (product formula). The Galois side enters **only here**. [S] `src/New/Determinant/Twist/LongForms.lean:214`
8. **The five theorems.** `grh` applies the criterion of step 1 with this bound. [S] `src/New/Reduction/OneSidedBound.lean:239`

## 3. The six ideas in the shortened proof

| Idea | In the shortened proof | Tag |
|---|---|---|
| 1 · A one-sided bound is enough | `LFunction_ne_zero_of_primeRemainder_le`, `Criterion.lean:37` | [S] |
| 2 · Auxiliary field, good d | one prime d, q₀ = 18480·q; `QuadraticTwist.lean:796` | [S] |
| 3 · Forced divisibility | explicit normal form W·exp(c_ϖ Ξ) for θ(ϖz), `src/New/Derivatives/FormalGroup/Exponent.lean:702` | [S]; the four-step proof [U] |
| 4 · Size versus divisibility | `star_inequality`; Gram determinant, `src/New/Reduction/Lattices/TwistedLattice.lean:477` | [S] |
| 5 · Iteration and ½ | m ∈ [√x, 2√x], `OneSidedBound.lean:27-31` | [S] |
| 6 · Enough objects, small denominators | second moment (B); twists → Selmer → odd Sha (C) | [S] |

**Idea 5, computed from source** [S] (details in `moduller/yarim-uss-turetimi.md`, Turkish):
- m is the least power of 2 with m ≥ √x (`src/New/Reduction/Data/Existence.lean:378`); log b ≈ x^ε (`:892-897`).
- R(x) ≤ φ(q₀)·log⁶ b / m + … ≤ (64 φ(q₀) + 3)·x^(−1/2 + 6ε) (`src/New/Reduction/OneSidedBound.lean:123-152`).
- ½ comes from choosing m ≥ √x; the loss 6ε comes from log⁶ b.
- Why m is not chosen larger is not stated in the source as a comment; the upper bound only feeds the table of sizes. [U]

**Toy example for idea 5** (not an actual value). [I] (tested in sieve-to-spectrum)
- With gain linear in m and cost m²/x, the best m is √x and the error is of order x^(−1/2).
- With cost m³ instead, the exponent would be −⅓.

## 4. What the Galois side does (Q5)

- **Its job:** to make sure the twists that Theorem C needs exist, with few congruences. [S] `src/New/Determinant/Twist/LongForms.lean:139`
- **The chain:** twists → a Selmer count → a Ribet-type argument. It covers **only the odd classes**, not all of Sha. [S] `src/Lib/Cyclotomic/OddSha.lean:645`
- **Galois representations in a weak form:** they agree with Hecke polynomials only at most Frobenius elements. The Shimura model and ℓ-adic cohomology are there to produce them. [S] `src/Lib/GaloisRep/Main/AllRanks.lean:465`
- **In short:** the Galois side controls the denominators. It is not the main idea; it is the guarantee that keeps the price small. [I]
- **Not checked:** whether the weak forms agree with the published theorems has been checked by no one. [U]

## 5. What changed from the original

| Original | Shortened | What stayed |
|---|---|---|
| lattice slopes, slope inequality | Gram determinant + product formula | size versus divisibility (idea 4) |
| all Sha lengths, up to x^400 | the odd part only | control of denominators (idea 6) |
| formal-group estimates, gam(p) | explicit normal form | forced divisibility (idea 3) |
| prime pair (q, d) | one prime d | auxiliary field (idea 2) |

The matches are by concept; equivalence is not proved. The two versions are not independent: one was made from the other, with
model help. [I]

## 6. What remains open

| Topic | Status |
|---|---|
| Correctness of the proof | not the subject of this guide; no build |
| Proof bodies | mostly unread; four translated and checked (`matematik/ispatlar/`) |
| Agreement of the weak forms with the literature | not checked |
| Choice of scales (`Data/Sizes`) | not read in detail |
| A human reader | nobody has tried this guide yet |

## 7. How this guide was made

It summarizes:
- six rounds of source reading on the shortened proof's own path (about 1,500 lines);
- two reader rounds;
- the eight-step route.

Q5 reached 2 with model readers. This guide was tested in two reader rounds (okuyucu-rehber-v1, -v2) and in a round with harder tasks (rehber-v3).
