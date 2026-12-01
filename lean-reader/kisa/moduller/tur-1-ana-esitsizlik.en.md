---
layout: evidence
title: "Short version — reading round 1: main inequality → A, B, C"
lang: en
translation_of: tur-1-ana-esitsizlik.html
---

# Short version — reading round 1: main inequality → A, B, C

Source: `lsernau/grh-lean` @ `72fead10`, readable edition (`grh/src`). This track belongs **only to the short version**; the notes of the
original version (`riemann-lean/rontgen-out`) were not used here. Comparisons are under
`lean-karsilastirma/`. These notes do not assess the correctness of the proof.

Map: 805 files, 477,151 lines; every file is reachable from `Main.lean`, the farthest at 22 steps (`../yapi.md`).

## Top of the chain

- `Main.lean` derives five theorems from `New.grh`; `riemannHypothesis := New.zeta_zeros_on_line New.grh` (`src/Main.lean:5`).
- `New.grh : DirichletLNonvanishingRightOfHalf` (`New/Reduction/OneSidedBound.lean:239`): for χ mod q, the one-sided criterion is applied
  with q₀ = 18480·q and primes in the class d₀ = 9240·q − 1; the case ρ = 1 is Dirichlet's theorem.
- The one-sided bound is linked to the main inequality by `Data.primeRemainder_le` (`OneSidedBound.lean:30-37`):
  R_{q₀}(x) ≤ φ(q₀) log⁶ b / m + |R_{q₀}(x₁)| + log b · |R₁(x₁)|.

## Main inequality — `star_inequality`

`New/Reduction/MainInequality.lean:87-88`: **m · rem ≤ f · a · log⁵ b.** The file header (`:4-15`) gives the structure in one line:
`mainAmount ≤ (V + 2δ)/dim ≤ mainAmount − (n/dim)·m·rem`; the lower bound from C, the upper bound from A and B; **the main
term cancels.** Steps of the proof:

1. From B, a translate set `t` and images spanning at least (1 − 4/b²)·dim of the target (`:92-95`).
2. A(a): short source forms that are integral everywhere span the source (`:101-104`).
3. From these images a linearly independent family `y`, n ≥ (1 − 4/b²)·dim (`:107-115`).
4. Covolume upper bound: the squared length of each form ≤ exp(logNormSq) → Hadamard (`covolumeLe_of_normSqAt_le`) (`:118-122`).
5. Index upper bound from A(b) (`:124-133`).
6. Comparison with C; the `targetDim · mainAmount` terms cancel each other (`:136-145`).
7. Division using n ≥ dim/2; the errors are of smaller order than f·a·log⁵ b (`:147-157`).

The "what cancels where" list in the header (`:35-51`) and the error table (`:53-62`) are a ready index for the reading route:
dimension error f·a·log⁴ b (A(a)), index 20·log(1+2b²)·f·a·log³ b (A(b), B), covolume 3·f·a·log⁴ b (C).

## The three theorems

| Theorem | Declaration | What it says |
|---|---|---|
| A (a) | `span_short_integralRamified_eq_top` (`New/Reduction/ShortAndEnough.lean:242-257`) | The source is spanned by forms that are integral at every prime and satisfy ‖Θ₁ s𝔭 φ‖² ≤ exp(main − m·rem + f·a·log⁴ b) at every conjugate of the chain of m lifts. `main = m·k·Σ_τ (s_∞ − s_fin)`: derivative size minus divisibility prime sum. |
| A (b) | `indexLe_normalizedPoincare` (`:370-378`) | The logarithmic index of the translate family ≤ #t · dim src · 2·f·a·log³ b. |
| B | `enough_forms` (`:443-452`) | With #t · dim src ≤ 5·dim·log(1+2b²) translates, (1 − 4/b²) of the target is spanned. |
| C | `integral_forms_long` (`New/Determinant/Twist/LongForms.lean:208-214`) | For an independent family that nearly fills the target, c + 2δ ≥ d·(mainAmount − 3·f·a·log⁴ b). |

## Where the Galois side enters (earlier gap)

- Inputs of C (`LongForms.lean:1-23`): complementary forms, a twist ξ_ι for every prime and every ι : ℂ ≃ ℚ̄_l,
  injectivity of the lifts, and the height of the ratio Z(1)/Z(ξ_ι).
- Those twists come from `exists_hasSmallRatios_heightLe_liftDeterminant_div` (`:134-142`); the file
  imports `New.Congruences.FitTwistsExist` (`:1`).
- `New/Congruences/FitTwistsExist.lean:1-43`: "the result of the Selmer group argument". For every prime ℓ and ι there is a twist whose first m powers
  carry few congruences; the denominators of the projections to the lifts and the divisibility of the Hecke value ratios fit into a sum
  that the heights can absorb. Literature: Prasanna 2006, Klosin 2009, Mazur–Rubin 2010.
  Galois representations enter via `New.Selmer.IsMainSummand`.

**So:** the Galois/Euler system side enters only **theorem C**, via the choice of twists. A and B do not use this
side (according to the imports read in this round; the full import cone was not checked).

## Open questions for the next round

1. How are `s_∞` (`jetSize`) and `s_fin` (`primeSum`) inside `mainAmount` defined? Is the forced divisibility of CM derivatives
   here? → `New/UpperBound`, `New/Derivatives`.
2. Where is the seesaw identity? → `D.seesawConst` (header of `ShortAndEnough.lean`).
3. `New/Congruences/Selmer` and `GaloisRepresentations`: which literature theorems entered without proof, which are inside?
   (The same question asked in the original-version reading; the answer must be found here separately.)

## Lines read

`okunan.tsv` (in this folder).
