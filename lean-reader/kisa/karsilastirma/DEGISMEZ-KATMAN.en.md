---
layout: evidence
title: "Invariant layer: six ideas that stay the same in both formalizations"
lang: en
translation_of: DEGISMEZ-KATMAN.html
---

# Invariant layer: six ideas that stay the same in both formalizations

Date: 2026-11-29. Extracted from the readings of the long (original, `riemann-lean`, reading of 54f24d4) and short (`lsernau/grh-lean` @ `72fead10`) versions.
For each idea: abstract statement, its counterpart and basis in the two versions, what breaks if it is removed.
This document says nothing about the correctness of the proof. Matches are at the concept level; names are not shared between the two versions
(`ESLEME.md`). "Basis" is that track's own reading record; the source lines are in those records.

Framework by its own statement: the main inequality file of the short version points to Bombieri 1973
(curves over finite fields, Stepanov's method) and van Frankenhuijsen 2008 for the "size against divisibility" method
(`grh/src/New/Reduction/MainInequality.lean`, "Relation to the literature").

## Idea 1 · A one-sided bound suffices

**Abstract.** A zero to the right of the critical line makes the prime counting error large in both directions. Therefore putting only an
**upper** bound on the error shows that there is no zero in that region. Tool: the sign of the poles in the transform of a positively weighted
sum, and Landau's lemma.

| | Counterpart | Basis |
|---|---|---|
| Long | Mellin/Landau chain: `MellinRamp`, `LandauDichotomy`, `landauWindow` (`Development/AutomorphicArithmetic/DedekindLFunctions/LandauTheorems/`) | `riemann-lean/…/yol-plani/P06-ANALITIK-ALTYAPI.md` |
| Short | `New.LFunction_ne_zero_of_primeRemainder_le` (`New/Reduction/Zeros/Criterion.lean:37`) | `grh-lean/…/moduller/tur-6-…md` §1 |

**If removed:** the passage from an upper bound to zero-freeness is gone; the same bound would have to be required two-sided.

## Idea 2 · Auxiliary quadratic field and a good choice of d

**Abstract.** The error is turned into a weighted sum over the primes inert in ℚ(√−d). d is chosen so that the twisted L-functions have no
zero in a certain box; a zero density ("most candidates are good") argument shows that such d are the majority.
Since twisted zeros enter with the opposite sign, their absence from the box preserves the sign information of idea 1.

| | Counterpart | Basis |
|---|---|---|
| Long | A **pair** of primes (q, d), `PairGood` (zero-free boxes up to 1 − 1/400), `pairEx`, `pair_share`; `hostLevel`, `hostCond` | `P04-YARDIMCI-ASAL-CISIM.md` |
| Short | A **single** prime d ≡ q₀/2 − 1, q₀ = 18480·q; `exists_entireL_quadTwist_ne_zero` (`Lib/Analytic/QuadraticTwist.lean:796`), O(X^(1−δ/2)) bad primes | round 6 §2, round 1 |

**If removed:** twisted zeros could cancel the contribution of the zero of ζ; the sign argument of idea 1 collapses.

## Idea 3 · Forced divisibility

**Abstract.** High-order derivatives of theta functions with complex multiplication by the integers of K must be divisible by primes
inert in K (at odd exponents). The divisibility is rounded once per prime, not per prime power.

| | Counterpart | Basis |
|---|---|---|
| Long | Formal group quantities `gA`, `gB`, `LowAt`; comparison based on constants with arithmetic candidates `g0`, `gU` (`FormalGroupSystem.lean`) | `P02-GAIN-TAU-GIRDILERI.md` |
| Short | Explicit normal form W·exp(c_ϖ Ξ) for θ(ϖz) (`New/Derivatives/FormalGroup/Exponent.lean:702`); couplings ⇒ integrality | `KARSILASTIRMA-VANDIVER-BOLUNEBILIRLIK.md` §2, round 3 §4 |

**If removed:** there is no "forced large divisibility" to compare with size; the lower side of idea 4 stays empty.

## Idea 4 · The conflict between size and divisibility (Liouville / Arakelov principle)

**Abstract.** The "volume" of a nonzero integral object is bounded from below: a nonzero integer is at least 1;
its multidimensional form is the product formula or lattice slopes. The analytic size of the same object is bounded from above. Divisibility
shrinks the volume; the two bounds holding together bounds the error of the prime sum that counts the divisibility. The huge main term appears on both
sides and cancels; it is never computed.

| | Counterpart | Basis |
|---|---|---|
| Long | Lattice slopes and the slope inequality (`Formalism/LatticeSlopes/Statement.lean:75-81`); `muMaxDual ≤ 0` on an integral Hermitian lattice; `SlopeIneq`, `Ga_bound5` | `KARSILASTIRMA-EGIM-GRAM.md` |
| Short | `star_inequality` (`New/Reduction/MainInequality.lean:87`); lower bound `covolume_add_index_nonneg` (product formula), upper bound Hadamard | round 1, `KARSILASTIRMA-EGIM-GRAM.md` |

**If removed:** no inequality comes out for the prime sum; this is the core of the proof.

## Idea 5 · Iteration and the exponent ½

**Abstract.** The object is lifted m times (theta lifts). Each lift adds the divisibility once more: the gain is linear in m.
The bound on the accumulated costs grows with m². The largest choice that keeps the gain ahead of the cost is m ≈ √x; dividing by m brings the error
down to order x^(−1/2 + ε). The ½ comes from here.

| | Counterpart | Basis |
|---|---|---|
| Long | The number of lifts m and the "lifts" sum in `Count5` were seen; that ½ comes from the m ≈ √x balance was **not read**. Step 7 of the reading route (choice of θ and ε) is on the Landau side | `riemann-lean/…/lean-export/MATEMATIKSEL-GECIS.md` ("Transfer of the counting and slope bounds") |
| Short | m ∈ [√x, 2√x] (`New/Reduction/OneSidedBound.lean:27-31`); R(x) ≤ φ(q₀) log⁶ b / m + … | round 1, round 6 §3 |

**If removed:** a single lift gives a bound, but the exponent does not come down to ½; instead of the Riemann hypothesis a weaker zero-free region remains
(this last sentence rests on Step 10 of the Rubinstein summary; neither source states it directly).

## Idea 6 · Auxiliary guarantees: enough objects and controlled denominators

**Abstract.** For idea 4 to work, two things are needed. (a) There must be enough independent objects to nearly fill the target space
(harmonic analysis: second moment). (b) The denominators needed to make the objects integral must be small; this is controlled by Galois representations and
Selmer/Sha lengths.

| | Counterpart | Basis |
|---|---|---|
| Long | (a) family construction and `fills` (`ExistsLedPart`, `ExistsRefill`); (b) Sha length, all classes up to x^400 (`Formalism/GaloisCohomology/Statement.lean:75-78`, `WinDatum`) | `P01-KAPANIS.md`, `P07-USS-400.md` §2 |
| Short | (a) `enough_forms`, second moment (`New/Spanning/SecondMoment/SpanningTheorem.lean:270`); (b) twists → Selmer → Ribet; odd classes only (`Lib/Cyclotomic/OddSha.lean:645`); Galois representations in weak form (`Lib/GaloisRep/Main/AllRanks.lean:465`) | rounds 2–5 |

**If removed:** without (a) the determinant rests on few vectors and the lower bound is useless; without (b) the price paid for integrality
swallows the gain.

## Limits

- In the long version the mechanism of idea 5 was not read; the table says so explicitly.
- For (a), that `fills` in the long version and the second moment in the short version do the same job is a **guess** (`KARSILASTIRMA-TUR4.md`).
- The two versions are not independent: both were produced from the same origin and with model assistance; the shared skeleton may also come from the shared origin.
- This layer does not explain why the proof closes: the constants and the error budget are in the details.
