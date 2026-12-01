---
layout: evidence
title: "Idea 5 and Q5: audit in the original source"
lang: en
translation_of: rehber-iddia-denetimi.html
---

# Idea 5 and Q5: audit in the original source

Date: 2026-12-01. Long (original) path. The claims to look for for Idea 5 and Q5 were written in advance as a list; each was searched for in the source
and either matched with file:line or marked "not found". This note does not assess the correctness of the proof;
what was read are definitions and statements, not proof bodies.

Source: `lean/src` (54f24d4). Citations are relative to `src/`.

## A. Idea 5: chain length and the ½ exponent (not read before)

| Claim | Source | Result |
|---|---|---|
| Ranks: n ∈ [x^(2+8ε), 2x^(2+8ε)], m ∈ [√(x·δ₁), 2√(x·δ₁)], k ∈ [x^(9/2+10ε), 2x^(9/2+10ε)], r + t = 8fr + 4 + TOv·nWv | `src/Development/AbelianVarietyTheory/Definitions/GlobalTwisting/PairRowIffQdRows.lean:28-32` (`RankVal`) | **Matched** |
| √(x · x^(−ε/8)) = x^(1/2 − ε/16), i.e. m ≈ x^(1/2 − ε/16) | `src/Development/AbelianVarietyTheory/Proofs/DivisorProofs/FiveElementaryInequalitiesEventually.lean:16-21` (`sqrt_mul_rpow_neg_eq`) | **Matched** |
| m ≤ 2·x^(1/2−ε/16) at every power; k ≥ x^(ε/2)·m⁵·f·x^ε (the "k ≳ m⁵ f" condition) | `src/Development/AbelianVarietyTheory/Proofs/FlagMeasures/InhabitedAtLargeScale.lean:142-158` | **Matched** |
| TOv and nWv in r + t, the source of 400 | `RankVal` above; details `okuyucu-simulasyonu/yol-plani/P07-USS-400.md` | **Same as the earlier reading** |
| **Derivation** of (h_m, h_n, h_k) = (½, 2, 9/2) from the error budget | the exponents are in the definitions; a justification of the derivation was not found as a comment in the source | **Only the result matched; the derivation was not audited** |

**Reading:** in the original version too, the chain length m is chosen just below √x (x^(1/2 − ε/16)); m is reduced by a factor of x^ε
to balance the error terms on the two sides. This is the same structure as m ∈ [√x, 2√x] in the short version and idea 5 of the invariant layer.
The counterpart of Idea 5 in the long version has thus **been located** in the source; the derivation of why ½ is exactly this value was not read.

## B. Q5: where the Galois side enters (original version)

| Claim | Source | Result |
|---|---|---|
| Window bound: `VWinAt ψ 401` for every ψ; ε < 1/52; window [Y, Y²]; bound √exp(x^ε) = exp(½x^ε) | `src/Development/AutomorphicArithmetic/CharacterBoxes/ExistsPageN.lean:42-51` (`VAt`, `VWinAt`, `VWin`) | **Matched** |
| Pair conditions: q | d + 1 and every odd prime up to x^(ε/5) divides d + 1 | `ExistsPageN.lean:36-37` (`WinPair`) | **Matched** |
| The Galois/Vandiver bound enters the main chain in the form of a hypothesis (HypV → DIVinN) | `src/Development/AutomorphicArithmetic/CharacterBoxes/DivinNOfHypV.lean:10-11` (`HypV`: Sha lengths with VVle) and `vvRecord` (`:20-…`: sum of Sha lengths ≤ B) | **Matched** |
| Three regions: fixed bad primes and ℓ = 2 (ThmBab, windowed), minus part (ThmBcFree, no window) | `src/Development/AutomorphicArithmetic/AutomorphicVarieties/PrimeSetBoundDataOfPrimitiveChar.lean:40-64` | **Matched** (definitions); where Ferrero–Washington enters was not read, the module exists (`GaloisLibrary/FerreroWashingtonIndex`) |
| The plus part splits into six cases: CaseI/Z/II/III for ℓ ∉ B, CaseII/IV/V for ℓ ∈ B | `src/Development/AutomorphicArithmetic/AutomorphicVarieties/HeightAndVanishing/Cases.lean:8-13` | **Matched** |
| The tool of CaseI: a single nonzero integer NN and a bound on log\|NN\|; for every ℓ ≠ p the lengths are ≤ 2·v_ℓ(NN); with a second prime p', ℓ = p is also closed | `src/Development/AutomorphicArithmetic/AutomorphicVarieties/UnitaryThreeGroups/KatoUse.lean:36-50` (`PropGK`, `CorGK`) | **Matched** |
| GSp₄, Kato, Rallis, seesaw, Behrend in the relevant modules | in the declaration index: GSp₄ (1,165), Rallis (566), seesaw (1,249), Behrend (89), Ferrero–Washington (173) | **Names exist; mechanisms not read** |
| Sign parity: odd powers of the remaining primes give back the full character sum (ASK − MAIN = De) | `src/Development/AutomorphicArithmetic/DedekindLFunctions/LandauTheorems/ChBalance.lean:200-202` (`ch_balance`) | **Statement matched** |

**Reading:** in the original version the place of the Galois side is this chain: the sum of Sha lengths (a quantitative weakening of Vandiver, `VWin`)
→ `HypV` → `DIVinN` → the upper bound on the dividing-and-gluing side (`LinkDIV`). The Sha bound splits into three regions and, in the plus part, into six cases;
in the general case (CaseI) an argument (`PropGK`/`CorGK`) is used that traps all ℓ inside the prime factors of a single integer.
This describes the same role as the table in the short version: **the Galois side controls the denominators**. In the short version this enters only C;
in the original, via the Sha bound into `LinkDIV`. The **location** of Q5 has now been found in the source for the long version too; the inner proofs (U(3), GSp₄,
Kato, Ferrero–Washington) were not read.

## C. A note on a definition

The conclusion of `TheoremFSharp` contains a log-cardinality term: `s − Real.log (Fintype.card I) − …`
(`src/Formalism/HarderNarasimhan/StatementFrameF.lean:61`).

## What it means for Q1–Q8

- **Q5 (long path):** location and role are now in the source: Sha lengths → HypV → DIVinN → LinkDIV; six cases; the NN argument. The inner proofs of the mechanism were not read.
- **Idea 5 (long path):** m ∈ [x^(1/2−ε/16), 2x^(1/2−ε/16)] is in the source; the derivation was not read.
- This note itself was not tested in a reader round; its content was moved into the long guide and tested in the guide-v2 round (Q5: 2).
