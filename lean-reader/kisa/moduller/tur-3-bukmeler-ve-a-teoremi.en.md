---
layout: evidence
title: "Round 3 — choice of twists, the Euler system bound and the main term of theorem A"
lang: en
translation_of: tur-3-bukmeler-ve-a-teoremi.html
---

# Round 3 — choice of twists, the Euler system bound and the main term of theorem A

Source: `lsernau/grh-lean` @ `72fead10`, `grh/`. Short version only. These notes do not assess the correctness of the proof.
In this round doc comments and declarations were read; proof bodies were not read.

## 1. How the twist achieves "few congruences"

- `src/New/Congruences/Selmer/TwistingTheorem.lean` (header, lines 1-40): the general twisting theorem, applied to the Selmer data of finitely many
  representations of main-summand type and to the Stickelberger systems of ramified pairs;
  the resulting Galois character is read as the ℓ-adic avatar of a tame character.
  Result `exists_mFoldTwist_hasDivisibleSelmerLengthLe`: a single tame character gives, for its first m powers, little ramification,
  **short Selmer groups** on the main summands, and **L-value ratios of small valuation**.
- Measure: "few congruences" = the length of the Selmer group (`HasDivisibleSelmerLengthLe`) and the ℓ-valuation of the twisted/untwisted Hecke value
  ratio (`CriticalPair.ratio`). Error margin `twistError = (4f + 3)·r·v(chosenGroupOrder) + 2^(−ℓ)`.
- Count (`src/New/Congruences/Selmer/Count.lean`, header): Greenberg–Wiles inequality; local terms are estimated above ℓ,
  at the other places of S and at the "ties". Instead of the dual Selmer group, the module of relations at the dividing primes.
- Literature (the file's own statement): it is known that twists of ℓ-power order ramified at new primes kill Selmer groups
  or keep L-values only slightly divisible (Mazur–Rubin 2018, Kriz–Nordentoft 2023, Hida 2004).

## 2. Where the Euler system bound enters

- `exists_length_shaOdd_le` (`src/Lib/Cyclotomic/OddSha.lean:645`), doc comment lines 636-645: for a CM field E in the cyclotomic
  field of N, an explicitly sized integer X ≠ 0 (X ≤ 2^(4(N+t+3)^27) · h_E) bounds, for every l, the length of the module of **odd**
  cohomology classes.
  The comment's own note: for large l such a bound follows from the Iwasawa main conjecture of Mazur–Wiles; here only an **upper bound at finite
  level, with an explicitly sized integer** is proved. (The "weakened form" pattern from round 2.)
- The only `New` file where it is used is `src/New/Congruences/FirstOrder/TraceRelations.lean` (lines 75-85): the constants of the Ribet
  method, as `oddClassBound`.
- Chain: C → twist family → Ribet method (denominators, `FirstOrder`) → odd class bound (Euler system side).

## 3. The main term of theorem A: size minus divisibility

`mainAmount = m · k · directionAmount` (`src/New/Reduction/PrimeSums.lean:62`), and
`directionAmount = Σ_σ (s_∞(κ(σ)) − s_fin(κ(σ), σ))`:

- **Size** `jetSize j = log j! + j·log(M/Ω)` (`src/New/Reduction/Data/AdmissibleData.lean:259`); Ω contains
  exp(γ − Re L'/L(1, χ_K))·2π/rd_E. The Gauss norm and the Chowla–Selberg period in the Rubinstein summary correspond to this.
- **Divisibility** `primeSum y σ = Σ_{1≤ν≤a} Λ_K(ν)·(y/ν − κ(−νσ))₊`, Λ_K(ν) = Λ(ν)(1 − χ_K(ν))
  (`AdmissibleData.lean:251-252`): odd powers of inert primes, the "1 − χ_d(n)" weight in the summary.
- The main term cancels between the two bounds (round 1); it is never computed.

## 4. Where divisibility and the seesaw are

- `src/New/Derivatives/Divisibility/Count.lean` (header): the **predicted divisibility** of the jet of a series in normal form
  along minor products, with an error margin (`norm_jet_minorProd_le_of_hasNormalForm`). Legendre
  bound + chain rule; each box gains about γ_p. The forced divisibility of CM derivatives is counted here.
- `src/New/UpperBound/Seesaw/SeesawIdentity.lean` (header): on definite Y_m, the integral of the matrix coefficient of a form in X_m
  is a multiple of the inner product with the restricted form. The Bessel period is carried up one lift at a time along the subchain.
  The constant `seesawConst` (`src/New/Reduction/ShortAndEnough.lean:170`) comes from this identity via `choose`.

## Summary: input map of the three theorems (rounds 1–3)

| Theorem | What it uses |
|---|---|
| A | size (`jetSize`) − divisibility (`primeSum`); divisibility count of CM jets (`New/Derivatives`); seesaw (`New/UpperBound/Seesaw`) |
| B | second moment (`New/Spanning`) — not read yet |
| C | twists → Selmer/Greenberg–Wiles → Ribet method → odd class bound (Euler system, weak form); Galois representations (weak form) |

## Open questions

1. Theorem B (`New/Spanning`, the largest folder: 91 files, 59 thousand lines) has not been read at all.
2. How does the Ribet method (`New/Congruences/FirstOrder`) bound the denominators?
3. `New/Derivatives/FormalGroup`: what does the formal group do here?
