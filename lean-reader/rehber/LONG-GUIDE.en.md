---
layout: evidence
title: "A reading guide to the original Lean proof (long version)"
lang: en
---

# A reading guide to the original Lean proof (long version)

Version 4 · 2026-12-01 · Source: the original release, `lean/src` (54f24d4). Companion: the guide to the shortened proof
(`lsernau/grh-lean` @ `72fead10`). The Turkish version (`UZUN-REHBER.md`) is the reference text; this is its translation.

**What this guide does not say:** whether the proof is correct. No kernel re-check was run. Most proof bodies were not read; what
was read are definitions, statements and file comments.

**How to read it:** each claim carries one of three tags.

- **[S]** read in source; file:line given (paths relative to `src/`).
- **[I]** interpretation: our explanation, not written in the source.
- **[U]** unread: the name or place is known, the inside was not checked.

Numerical examples only illustrate a mechanism. They are not the proof's actual values, and each one says so.

**For whom:** readers who can follow mathematical notation but are not Lean experts.

---

## 0. In one paragraph

The goal is to show that Dirichlet L-functions have no zeros with Re s > ½. Each step of the route is one of six ideas. [I]

1. An **upper** bound on the prime-counting error is enough.
2. To get that bound, an auxiliary quadratic field and a good prime pair are chosen.
3. Derivatives of CM theta functions are **forced** to be divisible by certain primes.
4. A divisible but nonzero object cannot be too small; this conflict bounds the prime sum.
5. The step is iterated m ≈ √x times, and that is where the exponent ½ comes from.
6. All of this needs enough objects and small denominators; the Galois side controls the denominators.

The same six ideas appear in the shortened proof. The two versions share no names, only roles. [I]

## 1. What is proved

- Four statements in `Statements.lean`, byte for byte those of the shortened proof. [S] `lean/src/Statements.lean`
**The five theorems proved** [S] `lean/src/Main.lean:4-12`, statements in `lean/src/Statements.lean:3-14`:

| Theorem | What it says |
|---|---|
| `riemannHypothesis` | Mathlib's statement of RH |
| `riemannZeta_eq_zero_re` | every nontrivial zero of ζ has real part ½ (except −2, −4, … and s = 1) |
| `LFunction_ne_zero_of_half_lt_re` | for every Dirichlet character χ, L(s, χ) ≠ 0 for Re s > ½ (except s = 1 for the trivial character) |
| `LFunction_eq_zero_re` | every zero of L(s, χ) with 0 < Re s < 1 has real part ½ |
| `…_of_isPrimitive` | the same for primitive characters |

**The step to RH:** what is really proved is the third, **zero-freeness in the right half-plane**. The rest follows from it. The
functional equation reflects zeros by ρ ↦ 1 − ρ̄; a zero left of ½ would have its reflection on the right. So zeros with
0 < Re s < 1 lie on Re s = ½. ζ is the L-function of the trivial character, so RH is a special case. [I] (the derivation itself was not read [U])

- The release has 175,187 files and 17,374,215 lines. The farthest declaration is 43 steps from `Main.lean`. [S] Röntgen map

## 2. The main mechanism: seven steps

This summarizes the reading route tested in the reader rounds (P08).

1. **From an arithmetic window to the family input.** The cohomology-length bound in auxiliary fields (`VWin`) becomes the input of a character family. [S] `Development/AutomorphicArithmetic/CharacterBoxes/SupplyChi.lean:8`
2. **From family data to a growth bound:** `Gm(x) ≤ x^(1/2 + (eD+eL+7)ε)`. [S] `Development/AutomorphicArithmetic/PrimitiveCosets/CoreGm.lean:12`
3. **The window where the bound holds.** The bound does not hold for every x, only in a window. [S] `Development/AutomorphicArithmetic/PrimitiveCosets/WindowInequalityOfArtinInputs.lean:17`
4. **Two representations carry the same object.** [S] `Development/AutomorphicArithmetic/PrimitiveCosets/LevelFamily.lean:41`
5. **From a power bound to an integral condition** (Mellin transform). [S] `Development/AutomorphicArithmetic/DedekindLFunctions/LandauTheorems/WindowHypOfRpow.lean:27`
6. **From the integral condition to zero-freeness** (Landau's method). [S] `Development/AutomorphicArithmetic/DedekindLFunctions/LandauTheorems/lemmaL.lean:13`
7. **Approaching the critical line.** For a zero with β > ½, take θ = ½ + m/2 and shrink ε. [S] `Formalism/SharpRestriction/RamificationFrobenius/TotientGaloisClasses/TopWin.lean:68`

**In one sentence:** small cohomology lengths keep character sums at square-root size. Mellin and Landau then turn that size into
zero-freeness for Re s > ½. [I]

## 3. The six ideas in the original

### Idea 1 · A one-sided bound is enough

A zero to the right makes the error large in both directions, so an upper bound alone gives zero-freeness. [I]

- **Landau window:** a bound of the form ‖c_k(σ+iγ)‖ + Re c_k(σ) ≤ C·e^{ηU}/(σ−θ)^k. [S] `Development/AutomorphicArithmetic/DedekindLFunctions/LandauTheorems/landauWindow.lean:42-45`
- **Signs matter:** positive weights alone are not enough; the signs of the residues matter too. A small experiment outside Lean shows this (sieve-to-spectrum, KS-07). [I]

### Idea 2 · Auxiliary field and prime pair

- **The prime pair (q, d):** q ≡ 3 (mod 8), d ≡ 7 (mod 16), q | d + 1. [S] P04 note; `Development/AutomorphicArithmetic/CharacterBoxes/ExistsPageN.lean:36-37` (`WinPair`)
- **`PairGood`:** zero-free boxes up to 1 − 1/400 for the twisted characters. [S] P04
- **Why zero-free boxes are needed:** the error is turned into a weighted sum over the auxiliary field, where the zeros of the twisted L-functions enter **with the opposite sign**. A twisted zero in the box could cancel the contribution of the zero we are after, and the sign argument of idea 1 would collapse. An empty box keeps the sign information. [I]
- **Why a pair:** the residue classes of q and d decide which primes stay inert in the auxiliary field; the pair exists by a density argument (`pairEx`). [S] P04
- **Not read:** the proof that the boxes are zero-free (mean square, exceptional zero). [U]

### Idea 3 · Forced divisibility

- **The coefficient:** the formal-group coefficient is gam(p) = p/(p² − 1). [S] `Formalism/SharpRestriction/GrowthBounds/FormalGroupSystem.lean:51`
- **What it counts:** this equals Σ_{i odd} p^(−i), so divisibility is counted at **odd** exponents only. [I] (an algebraic identity; the source does not state it as a comment)
- **Example** (not an actual value): for p = 3, gam = 3/8 = 0.375, and 1/3 + 1/27 + 1/243 + … = 0.375. [I]

### Idea 4 · Size versus divisibility

- **Lattice slopes:** the lattice slopes and the slope inequality. [S] `Formalism/LatticeSlopes/Statement.lean:75-81`
- **`TheoremFSharp`:** its conclusion keeps a log-cardinality term, `s − Real.log (Fintype.card I) − …`. [S] `Formalism/HarderNarasimhan/StatementFrameF.lean:61`
- **The main term:** the huge main term appears on both sides and cancels. [I]

### Idea 5 · Iteration and the exponent ½

- **Ranks:** n ≈ x^(2+8ε), m ∈ [√(x·δ₁), 2√(x·δ₁)], k ≈ x^(9/2+10ε). [S] `Development/AbelianVarietyTheory/Definitions/GlobalTwisting/PairRowIffQdRows.lean:28-32` (`RankVal`)
- **Chain length:** √(x·x^(−ε/8)) = x^(1/2−ε/16), so the chain length m sits just below √x. [S] `Development/AbelianVarietyTheory/Proofs/DivisorProofs/FiveElementaryInequalitiesEventually.lean:16-21`
- **The condition k ≳ m⁵·f.** [S] `Development/AbelianVarietyTheory/Proofs/FlagMeasures/InhabitedAtLargeScale.lean:142-158`
- **Why ½:** the gain is linear in m and the cost grows like m², so the balance is at m ≈ √x. [I] The source's derivation of this balance was not read. [U]
- **In the shortened proof** the same ½ is computed from source: with m ≥ √x and log b ≈ x^ε, R(x) ≤ C·x^(−1/2+6ε). See the short guide, idea 5. [S] (shortened proof)
- **Toy example:** with gain m and cost m²/x, the best m is √x and the error is of order x^(−1/2). [I]

### Idea 6 · Enough objects, small denominators

**The bound 400.** [S] P07 note
- The rank bound is t ≤ x^400.
- The largest term is x^377 · x^22.67 = x^399.67.
- 401 = 400 + 1 is a scaling margin.

**Where the Galois side enters (Q5).**
- **The window:** `VWinAt ψ 401`, with ε < 1/52, the window [Y, Y²] and the bound exp(½x^ε). [S] `Development/AutomorphicArithmetic/CharacterBoxes/ExistsPageN.lean:42-51`
- **Entry as an assumption:** the bound enters the main chain as `HypV` → `DIVinN` → `LinkDIV`. [S] `Development/AutomorphicArithmetic/CharacterBoxes/DivinNOfHypV.lean:10-11`
- **Three regions:** `ThmBab` and `ThmBcFree`. [S] `Development/AutomorphicArithmetic/AutomorphicVarieties/PrimeSetBoundDataOfPrimitiveChar.lean:40-64`
- **Six cases** in the plus part. [S] `Development/AutomorphicArithmetic/AutomorphicVarieties/HeightAndVanishing/Cases.lean:8-13`
- **The general case:** every prime is trapped among the factors of a single integer NN. [S] `Development/AutomorphicArithmetic/AutomorphicVarieties/UnitaryThreeGroups/KatoUse.lean:36-50` (`PropGK`, `CorGK`)
- **Other modules:** GSp₄, Rallis, seesaw, Behrend and Ferrero–Washington modules exist. Their inner proofs were not read. [U]

**In short:** the Galois side controls the denominators. It is not the main idea; it is the guarantee that keeps the price small. [I]

## 4. Glossary (short)

| Name | Meaning |
|---|---|
| `Gm` | a weighted sum of character values; if it is of size x^(1/2+…), zero-freeness follows |
| `lw` | weight of a place, log N(w)/[K:ℚ] |
| Sha length | a cohomology quantity counted in the auxiliary field; `VWin` bounds it |
| `Ranks` | the family's size parameters (n, m, k, r, t) |

## 5. What remains open

| Topic | Status |
|---|---|
| Correctness of the proof | not the subject of this guide |
| Derivation of the exponent ½ | the result was read, the derivation was not |
| Inner proofs on the Galois side | the place was read, the inside was not |
| Why 377 and 1/400 | not traced |
| Inner proofs of the Landau lemmas | statements only |
| A human reader | nobody has tried this guide yet |

## 6. How this guide was made

It summarizes:
- nine reader rounds;
- seven source-reading steps (P01–P07);
- one reading route (P08);
- one source-audit note (idea 5 and Q5).

It was tested in two reader rounds (rehber-v1, rehber-v2).
