---
layout: evidence
title: "Round 4 — theorem B: second moment and 'few translates suffice'"
lang: en
translation_of: tur-4-b-teoremi-ikinci-moment.html
---

# Round 4 — theorem B: second moment and "few translates suffice"

Source: `lsernau/grh-lean` @ `72fead10`, `grh/`. Short version only. These notes do not assess the correctness of the proof.
Doc comments, declarations and two short proofs were read; the proof bodies of the `New/Spanning` subfolders were not read.

## What B says

`enough_forms` (`src/New/Reduction/ShortAndEnough.lean:448`): the target dimension is d_T ≥ 1, and there is a translate set t satisfying
#t · dim src ≤ 5·d_T·log(1 + 2b²); for s ∈ t the spaces s𝔭 src span at least (1 − 4/b²)·d_T dimensions of the target.
In the main inequality this means "enough forms": division can be done with n ≥ d_T/2 independent forms (round 1).

## Skeleton of the proof (three layers)

**1. Abstract lemma: if the second moment is small, few translates suffice.**
`src/New/Spanning/SecondMoment/FewTranslates.lean` (header): a finite group acts unitarily on T; pr₀ is the projection onto a stable
T₀, B : S → T linear. If pr₀B is a **near-isometry** in mean square and the second moment of the operators B*sB
is as small as Cauchy–Schwarz allows, a few translates s·pr₀B span almost all of T₀.
- `isSpread_of_second_moment` (`:320`): for every W ⊆ T₀ the preimage of W under a translate is small.
- `IsSpread.exists_few_le_finrank_iSup_range`: log · dim T₀ / dim S translates suffice (greedy covering).
- Literature: Welch 1974 (rank bound from the second moment), Wolsey 1982 (greedy covering with logarithmic loss).

**2. Application: two hypotheses for the Poincaré transform.**
`src/New/Spanning/SecondMoment/SpanningTheorem.lean`:
- Near-isometry: `isNearIsometry_e₀_comp_scaledPoincare` (`:257`); with `bad_types_rare`, e₀ is the product of two central
  idempotents, whose complements have small coefficient at 1.
- **Second moment**: `sum_hilbertSchmidtNorm_scaledPoincare_sq_le` (`:266-274`):
  Σ_s ‖P* s P‖²_HS ≤ (1 + 9/b⁴) · D_X² / (deg · mass_r). The block decomposition comes from `hasAmplitudeBlocks_scaledPoincare`.
- Dimension bound: d_T ≤ #Ḡ · deg · mass_r (`targetDim_le_card_mul_besselDegree_mul_mass`); at `:288-300` the factor deg · mass_r
  cancels the denominator of the second moment.
- Result `isSpread_goodPoincare`.

**3. The last step of B.** `exists_le_finrank_iSup_range_normalizedPoincare` (`src/New/Reduction/ShortAndEnough.lean:405-436`):
with ε = (8b²)⁻¹ the abstract lemma is applied to all source forms; passing to ramified source forms loses, at each translate,
as much as their codimension (a share ≤ f/(N − 1)), and this fits into 2/b².

## Where the heavy work is (not read)

Behind the second moment bound is the rest of `New/Spanning`: `Unfolding` (19 files), `RemainingTerms` (23),
`Frames` (22), `Bessel` (12), `MainTerm` (10), `Multiplicities` (2). Step 13 of the Rubinstein summary ("the Poincaré series is
nearly an isometry, its translates are equidistributed") corresponds to this folder. Literature (the file's statement):
Petersson 1932, Benedetto–Fickus 2003, Muić 2010.

## Input map of the three theorems (rounds 1–4)

| Theorem | What it uses |
|---|---|
| A | size (`jetSize`) − divisibility (`primeSum`); CM jets (`New/Derivatives`); seesaw (`New/UpperBound/Seesaw`) |
| B | abstract second moment lemma (`FewTranslates`) + second moment of the Poincaré transform and mass bound (`New/Spanning`) |
| C | twists → Selmer → Ribet → odd class bound; Galois representations (weak forms) |

In the files read for B, no Galois representation or Selmer group appears; B looks entirely on the side of harmonic analysis and linear
algebra. This is an observation made without checking the full import cone.

## Open questions

1. How are the main term of the second moment (`New/Spanning/MainTerm`) and the remaining terms (`RemainingTerms`) computed?
2. Where does `mass_r` (the mass of the lattice genus) come from: Siegel–Weil (`Lib/SiegelWeil`)?
