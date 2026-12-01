---
layout: evidence
title: "Round 6 — the one-sided criterion, the role of d and E, theta lifts and geometry"
lang: en
translation_of: tur-6-olcut-cisim-theta-geometri.html
---

# Round 6 — the one-sided criterion, the role of d and E, theta lifts and geometry

Source: `lsernau/grh-lean` @ `72fead10`, `grh/`. Short version only. These notes do not assess the correctness of the proof.
This round was opened for three gaps seen in reader round v1; doc comments, declarations and the comment lines of one proof were read.

## 1. The one-sided criterion: how an arithmetic bound turns into zero-freeness

**Proposition** (`src/New/Reduction/Zeros/Criterion.lean:31-37`): q₀ a positive multiple of 8, d₀ ≡ 7 (mod 8) and coprime to q₀, β > 1/2.
If for **every** prime d with d ≡ d₀ (mod q₀), for large x

  R(x) = Σ_{n≤x} λ(n)(1/n − 1/x) − log x / φ(q₀) − c ≤ x^(β−1),   λ(n) = Λ(n)(1 − (n/d)), n ≡ 1 (mod q₀),

then for every character ψ mod q₀ and every ρ ≠ 1 with re ρ > β, L(ρ, ψ) ≠ 0.

**Mechanism** (comments of the proof, `Criterion.lean:43-46`):
1. Choice of box: a d is chosen such that no twisted L(s, χ·(·/d)) has a zero in the box re s ≥ β, |im s| ≤ |im ρ|
   (`exists_entireL_quadTwist_ne_zero`, zero density; round 1 and `Lib/Analytic/QuadraticTwist`).
2. Pole structure (`src/New/Reduction/Zeros/PrimeError.lean`, header): the Laplace transform of v ↦ R(e^v) has at most
   simple poles in re s > 0; at s ≠ 1 the residue is (n(s) − n'(s)) / (φ(q) s (1 − s)). n(s): the sum of the zero orders of the L(s, χ) at s,
   n'(s): those of the twisted ones. Since the twisted ones have no zero in the box, the residue is n(s)/(φ(q₀) s(1 − s)).
3. Sign: this residue is ≥ 0 at real x > β; by the one-sided bound and **Landau's lemma** the residue at ρ comes out 0, i.e. L(ρ, ψ) ≠ 0.
- Weight λ(n) ≥ 0 (header of `PrimeError.lean`). Literature: Landau 1905, Montgomery–Vaughan §15.1–15.2, Suzuki 2024
  (`Criterion.lean:20-26`). Critical detail: the hypothesis is only on the remainders, not on the real zeros of the L's.

## 2. The single prime d and the field E = K(ζ)

`src/New/Reduction/Data/FieldsAndPlaces.lean` (header, lines 1-25):
- **Parameters**: q₀ a multiple of 18480, d ≡ q₀/2 − 1 (mod q₀) prime. Consequences: d ≡ 7 (mod 8) and (p/d) = 1 for every p dividing q₁,
  i.e. the primes of q₁ **split** in K (`chiK_eq_one_of_dvd`).
- K = ℚ(√−d); E = K(ζ), with ζ of order q₁ = q₀ · towerDeg s. The cyclotomic polynomial is irreducible over K, Gal(E/K) =
  (ℤ/q₁)ˣ; E is abelian (embeds in ℚ(ζ_{q₁d})).
- The infinite places of E form a group (≅ Gal(E/K)); this gives the CM type of E. There are towerDeg s · φ(q₀) places; of these,
  towerDeg s are in the class 1 mod q₀.
- **Roles**: d is the twist character (·/d) in the one-sided criterion and the inert-prime weight Λ_K = Λ(1 − χ_K) (round 3); complex
  multiplication by the integers of K, divisibility of CM derivatives (round 3 §4); E is the field where the forms, lifts and places (b-places, a-places)
  live. A **pair** of primes as in the original version does not exist in this version; there is a single prime d.

## 3. What theta lifts do

- **Definition** (`src/Lib/Weil/CompactLift/DefiniteThetaLift.lean`, header): between definite unitary spaces I_n → I_n' there are two
  lifts: the analytic theta lift (integral of a theta kernel over [U(n)]) and the **algebraic lift**
  (a class sum with the jet matrix `thetaKernel`). `exists_lift_ofAlgForm_eq_smul`: the two are equal up to a constant multiple.
- **Task**: computability and divisibility. The algebraic lift is a finite matrix; its entries are CM theta derivatives
  (header of `New/UpperBound/Kernels/DefiniteKernelSize.lean`: after a normalization constant, kernels with p-integral entries
  are p-integral, their conjugates bounded).
- **Place in the proof**: the chain of m lifts Y₀ → Y_m (round 1, `D.Θ`); each lift adds the inert-prime divisibility once more
  (theorem A, round 3), the seesaw turns the lift in the indefinite space into finite sums in definite spaces (round 3 §4),
  in C the lift determinants Z(ξ) are the object of the lower bound (round 1). The "theta lift iterated √x times
  and the exponent ½" in the Rubinstein summary is this chain: m ∈ [√x, 2√x] (`src/New/Reduction/OneSidedBound.lean:27-31`).

## 4. What geometry does

Geometry is entirely in `Lib` and exists **to produce C's Galois input**:
- `src/Lib/Shimura/Eigenspace.lean` (header): an integral model of Kuga–Sato type for the unitary similitude group of signature (1, n−1)
  (`exists_model`), with the congruence relation at safe places. The quotient that a Hecke eigenvalue system cuts out of ℓ-adic cohomology
  gives a Galois representation: `Variety.Model.exists_galois_rep` (`:681-689`): unramified or crystalline at safe places,
  the Hecke polynomial kills geometric Frobenius.
- `src/Lib/Cohomology/WoodsHole.lean:205-213`: half of the Atiyah–Bott formula ("Woods Hole"): maps killed by λ_h on Hodge classes
  are h-null. (Interpretation, not verified in the source: the fixed-point count may enter the Hecke–Frobenius relation through this.)
- Chain (with round 2): geometry (Shimura model, ℓ-adic cohomology) → Galois representations of eigenforms (`sphericalCompat_std`,
  weak form) → Selmer conditions → twists → C.

## Summary table: the three parts of Q5

| Part | Task | In which theorem |
|---|---|---|
| Theta (lift chain) | A computable object whose divisibility grows at each step; source of the exponent ½ (m ≈ √x) | A (size/divisibility), C (determinant) |
| Galois representations | Choosing twists that bound the denominators and congruences | C |
| Geometry | Producing Galois representations from cohomology | C (indirectly, via `Lib`) |
| Harmonic analysis | Enough forms | B |
