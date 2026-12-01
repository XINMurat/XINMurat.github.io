---
layout: evidence
title: "Short version — reading round 2: the Galois/Selmer side and 'what is taken from the literature'"
lang: en
translation_of: tur-2-galois-ve-literatur.html
---

# Short version — reading round 2: the Galois/Selmer side and "what is taken from the literature"

Source: `lsernau/grh-lean` @ `72fead10`, `grh/`. Short version only; the original-version notes were not used.
These notes do not assess the correctness of the proof.

## Question

Round 1 showed that the Galois side enters only theorem C, via the choice of twists. The question of round 2:
are the deep results on this side (Galois representations, Selmer groups, p-adic Hodge theory) **taken as hypotheses in the proof,
or proved inside**, and if proved, are they the same thing as the theorem in the literature?

## 1. Nothing is taken as a hypothesis

- The five theorems have no hypotheses (`Statements.lean`, `Main.lean`); according to MIT, `#print axioms` gives only `propext`,
  `Classical.choice`, `Quot.sound`. There is no `axiom` declaration in the source (scan: the only match is the word
  "axioms" in a comment, `New/Spanning/MainTerm/GlobalSieve.lean:1135`).
- The guide's rule (`GUIDE.md:133`): `Lib` holds "results known in the literature and not in Mathlib, with proof steps";
  it imports nothing from `New`.

So the "literature theorem" label is a **classification**, not an assumption: each carries a proof that passes the kernel.

## 2. But most are not the literature theorem itself, rather a weaker form

`GUIDE.md:30`: `Lib` proves **parts of standard theories, often in a weaker form that suffices here and with its own
definitions**. The guide's own examples:

- Galois representations agree with Hecke polynomials **only at most Frobenii and up to every η > 0**.
  Definition: `GaloisRep.Attached` (`Lib/GaloisRep/Main/AttachedRepresentations.lean:62-74`); condition
  `eventually_norm_coeff_le`, coefficient difference ≤ η on the "most Frobenius data" filter.
- Local polynomials only "kill"; they need not be characteristic polynomials.
- No Weil–Deligne representation is constructed.

The main theorem `GaloisRep.sphericalCompat_std` (`Lib/GaloisRep/Main/AllRanks.lean:465`) describes itself in its own doc comment
(`:455-467`) as a **weak analogue** of the Galois representations of Shin, Chenevier–Harris and Barnet-Lamb–Gee–Geraghty–Taylor:
for forms on definite U(n), given Weil data, local compatibility
only at spherical places.

## 3. The big stones of the Galois side inside

The main theorems listed by the guide (`GUIDE.md:30`); all were found in the source:

| Theory | Theorem | Location |
|---|---|---|
| Class field theory and duality | `artin_reciprocity` | `Lib/ClassField/Global/ArtinReciprocity.lean:453` |
| ℓ-adic and Hodge cohomology | `Variety.ellAdicCohom.woods_hole` | `Lib/Cohomology/WoodsHole.lean:214` |
| Odd classes in cyclotomic fields (Euler system side) | `exists_length_shaOdd_le` | `Lib/Cyclotomic/OddSha.lean:645` |
| Galois representations of eigenforms | `GaloisRep.sphericalCompat_std` | `Lib/GaloisRep/Main/AllRanks.lean:465` |
| p-adic comparison | `isCrystalline_and_linearFrob_rel` | `Lib/PadicComparison/CrystallineFrobenius.lean:713` |
| p-adic Hodge theory | `GaloisRep.local_clauses_of_trace_limit` | `Lib/PadicHodge/Limit/TraceLimit.lean:894` |
| Kisin modules | `frame_theorem` | `Lib/PadicHodge/Kisin/FrameTheorem.lean:735` |
| Shimura varieties | `Variety.Model.exists_galois_rep` | `Lib/Shimura/Eigenspace.lean:689` |

Other inputs (same line): Siegel–Weil and Rallis formulas (`Lib/SiegelWeil`), a simple trace formula
(`Lib/Adelic/TraceFormula`), Chowla–Selberg (`Lib/CM/ChowlaSelberg`), primes in arithmetic progressions
(`Lib/Analytic/PrimeNumberTheorem`), the choice of d (`Lib/Analytic/QuadraticTwist`).

## 4. How the Selmer "hypotheses" are met

- `New/Congruences/GaloisRepresentations/SelmerHypotheses.lean` (header, lines 1-43): sets the conditions under which Selmer groups
  are bounded as **definitions**: `IsConjSelfDual`, `IsConjSelfDualOfLevel`, `IsMainSummandLike`.
  The "hypotheses" in the file name are these conditions; not assumptions.
- The conditions are met in `New/Congruences/GaloisRepresentations/AttachedRepresentations.lean` (header):
  a representation attached to a Hecke eigenform is `IsConjSelfDual` (`isConjSelfDual_of_attached`); the Hecke
  operators at w and w̄ are dual (`heckeSplit_dual`), which gives this relation for most Frobenii and carries it to every g along the filter.
- `New` files that use `sphericalCompat_std`: `AttachedRepresentations`, `RowsFromEigensystems`,
  `FirstOrder/HeckeStrings`.
- Chain (round 1 + round 2): theorem C → twist family (`FitTwistsExist`, result of the Selmer argument) → Selmer conditions
  → Galois representations of Hecke eigenforms (`Lib/GaloisRep`, weak form).

## 5. How much of the bibliography was checked

`REFERENCES.md:1-12` (the repository's own statement): of the 228 citations entering the comparison, 66 were compared with their source and the location
verified, 35 verified second-hand, for 119 the work was found but no location given, 8 not compared;
citations in 122 files are outside this check.

## What it says, what it does not say

- **It says:** the Galois side does not enter the proof as an assumption; it is proved inside, in forms weakened as needed.
  The "literature" labels only orient the reader.
- **It does not say:** that the weak forms are consistent with, or follow from, the theorems in the literature. The validity of the proof
  rests on the kernel, not on this match; nobody checked the match itself (the bibliography table only checks the location
  of citations).
- This round read doc comments, declarations and the guide; proof bodies were not read.

## Open questions for the next round

1. How is the twist's carrying "few congruences" measured (`New/Congruences/Selmer/Count`, `TwistingTheorem`)?
2. What bound does `exists_length_shaOdd_le` (Stickelberger, Kolyvagin) give, and where does it enter C's error budget?
3. `mainAmount` in theorem A: divisibility of CM derivatives (`New/Derivatives`), seesaw (`New/UpperBound/Seesaw`).
