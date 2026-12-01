---
layout: evidence
title: "Round 5 — computing the second moment (`New/Spanning`)"
lang: en
translation_of: tur-5-ikinci-momentin-hesabi.html
---

# Round 5 — computing the second moment (`New/Spanning`)

Source: `lsernau/grh-lean` @ `72fead10`, `grh/`. Short version only. These notes do not assess the correctness of the proof.
Only file headers and two definitions were read; the proof bodies of 86 files were not read. Folder layout from `CONTENTS.md`.

## Question

In round 4, theorem B came down to this bound: Σ_s ‖P* s P‖²_HS ≤ (1 + 9/b⁴) · 𝒟_main, 𝒟_main = D_X² / (deg · mass_r).
How is this bound obtained?

## Overall structure: the "filling theorem"

`src/New/Spanning/Unfolding/Moments.lean` (header, lines 1-35) gives three results; all from the assumption `HasAmplitudeBlocks`
(the blocks of P_s, conjugates of amplitude sums divided by the covolume):

| Result | Bound |
|---|---|
| Near the Bessel subgroup | Σ ‖P_s − r_ψ(s)‖² ≤ b⁻¹² 𝒟_id |
| Closeness to an isometry | ‖P*P − 1‖² ≤ b⁻¹² D_X |
| Over the whole group (used by B) | Σ ‖P_s‖² ≤ (1 + 9b⁻⁴) 𝒟_main |
| Projection to the target | e₀P is a near-isometry in mean square, error 5b⁻⁴ |

𝒟_id = #R̄₀ · D_X, 𝒟_main = D_X²/(deg · mass). Mass `mass l` (`src/Lib/Adelic/Unitary/Defs.lean:555-557`):
the mass of the genus of O_E^l, the sum of 1/#(Γ ∩ gK₀g⁻¹) over classes. (The question "where does mass_r come from" in round 4: the definition is here;
the Siegel formula enters separately in the main term, below.)

## Three parts

**1. Unfolding (Unfolding, 19 files).** The Poincaré transform is written as a Poincaré series of the Bessel function
(`SeriesPeriod`), the squares are expanded (`src/New/Spanning/Unfolding/SquareExpansion.lean`, header): the terms in the Bessel subgroup
give the operator r_ψ(s), those outside give the difference P_s − r_ψ(s). Terms with cell rank 0 and cosets corresponding to roots of unity
are handled separately (Kronecker's theorem).

**2. Main term (MainTerm, 10 files).**
- `src/New/Spanning/MainTerm/EnergyEstimate.lean` (header): main term estimate over explicit reductions.
  The "Siegel step" bounds the squared norms of class sums by densities at the finite places; result
  (1 + b⁻⁴) · b^(−6k|Sg|) · 𝒟_main · covolume².
- `src/New/Spanning/MainTerm/SiegelTopBound.lean` (header): **the Siegel formula as an upper bound** — the sum over rational points
  is bounded by a constant multiple of the integral over the sphere.
- `src/New/Spanning/MainTerm/GlobalSieve.lean` (header): **one-sided Poisson summation** and a sieve over the infinite places and a finite set T;
  the density sums are extracted entry by entry. The orbital integral at the finite places is a Kloosterman
  sum (`KloostermanSum`).

**3. Remaining terms (RemainingTerms, 23 files).** `src/New/Spanning/RemainingTerms/Sum.lean` (header): size, gain and
count are combined. Pairs of terms in different tie classes contribute at most b^(−kf) 𝒟_id; those in the same tie class
gain as much as the norm of the places where the block meets: (b^(2f)/z)^k 𝒟_main. Tools: Siegel's lemma,
discriminants of sublattices, the Schur test.

The remaining two folders: `Bessel` (12 files; Bessel systems at real places, Schur bound, truncation) and `Frames` (22 files;
frames, volume and Plancherel on quadrics, measures at finite and complex places).

## Link with the Rubinstein summary

The summary's "background" paragraph says that in the short version "Poisson summation provides the sieve estimate"; `GlobalSieve`
is where that happens. Step 13 ("the Poincaré series is nearly an isometry, its translates are equidistributed") corresponds to the four results of
Moments.lean.

## For the reading route

The B side can now be read as a three-layer map: abstract lemma (round 4) → four moment bounds (Moments) →
unfolding + main term (Siegel, Poisson) + remaining terms (lattice counting). The Galois side does not appear in this folder; all of it is
analytic and geometric counting.

## Open questions

1. Where is the assumption `HasAmplitudeBlocks` met (`hasAmplitudeBlocks_scaledPoincare`, round 4)?
2. Is the form of the Siegel formula used the same as the theorem in `Lib/SiegelWeil`, or only an upper bound? (The header
   says "as an upper bound"; consistent with the weak-form pattern of round 2.)
