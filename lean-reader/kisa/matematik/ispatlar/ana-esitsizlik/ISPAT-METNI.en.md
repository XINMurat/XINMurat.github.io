---
layout: evidence
title: "Main inequality (`star_inequality`) — proof text"
lang: en
translation_of: ISPAT-METNI.html
---

# Main inequality (`star_inequality`) — proof text

Source: `grh/src/New/Reduction/MainInequality.lean`, lines 87–157.
Abbreviations: `dim = D.targetDim`, `M = D.mainAmount`, `rem = D.totalRemainder`, `m = D.m`, `f = D.f`, `a = D.a`, `L = D.logB = log b`, `u = D.errorUnit`.

**Statement.** `m · rem ≤ f · a · L⁵`.

## 1. Idea of the proof

Theorem B (`enough_forms`) gives a finite set of translations `t ⊂ GL`; the images of the translations in `t` fill at least `(1 − 4/b²)·dim` dimensions of the target space, and `#t · dim(source) ≤ 5·dim·log(1+2b²)`. Theorem A(a) says that the "short" integral source forms (squared norm `≤ exp(M − m·rem + faL⁴)` under every translation and for every `σ`) span the source; hence the `t`-images of the short forms span the same subspace, and from there a linearly independent family `y` with `n ≥ (1 − 4/b²)·dim` elements is chosen. For this family the covolume is bounded above by Hadamard by `n·(M − m·rem + loss)`, and the index by Theorem A(b) by `dim·indexPerDim`. Theorem C (`integral_forms_long`) gives from below `dim·(M − 3·loss) ≤ covolume + 2·index`. Since `M + loss ≥ 0` and `n ≤ dim`, the terms involving `M` cancel: `n·m·rem ≤ dim·err`. Finally, using `dim ≤ 2n`, one divides by `n` and the error is closed off by `|2·err| ≤ faL⁵`.

## 2. Steps

1. **(91–94, `obtain … := D.enough_forms`)** `dim > 0` and there is a finite `t ⊂ GL` such that `#t · dim_ℂ(source) ≤ 5·dim·log(1+2b²)` (ht_card) and `(1 − 4/b²)·dim ≤ dim_ℂ(⨆_{g∈t} im(g𝔭))` (h_fill). [source]
2. **(95–100, `let`)** Definitions: `loss = f·a·L⁴`; `logNormSq = M − m·rem + loss`; `indexPerDim = 10·log(1+2b²)·u`; `short = {φ integral : ∀ g ∈ GL, ∀ σ, ‖Θ₁(g𝔭 φ)‖²_σ ≤ exp(logNormSq)}`.
3. **(101, `h_span`)** `span_ℂ(short) = the whole source space` (Theorem A(a)). [source]
4. **(104–106, `obtain ⟨n, y, …⟩`)** Intermediate claim: there exist `n ∈ ℕ` and `y : Fin n → target`; `y` is linearly independent, `(1 − 4/b²)·dim ≤ n`, and for every `i`, `∃ g ∈ t, y_i ∈ g𝔭(short)`. [source]
5. **(107, `let images`)** `images = ⋃_{g∈t} g𝔭(short)`.
6. **(108–109, `span_eq`, `simp`)** `span(images) = ⨆_{g∈t} im(g𝔭)`: span distributes over the union, `span(g𝔭(S)) = g𝔭(span S) = g𝔭(⊤) = im(g𝔭)` (by step 3). [source] (goal written out; the equalities used are given by name in the simp list)
7. **(110, `obtain … exists_fun_fin_finrank_span_eq`)** From `images` one chooses a linearly independent `y` of length `dim span(images)` (each `y_i ∈ images`). [source]
8. **(111, `refine`, `rwa [span_eq]`)** `n := dim span(images)`; `(1 − 4/b²)·dim ≤ n` from h_fill in step 1, rewritten with `span_eq`. [source]
9. **(112, `simpa`)** `y_i ∈ ⋃_{g∈t} g𝔭(short)` ⇔ `∃ g ∈ t, y_i ∈ g𝔭(short)`. [source]
10. **(113, `hn_le`, `simpa`)** `n ≤ dim`: `n` linearly independent vectors cannot exceed the dimension of the target space (the identification `#Fin n = n` and `finrank target = dim` is left to simp). **[guess]**
11. **(115–119, `h_cov`)** Covolume: `CovolumeLe y (n·logNormSq)`. By Hadamard (`covolumeLe_of_normSqAt_le`) it suffices that `‖y_i‖²_σ ≤ exp(logNormSq)` for every `i, σ`; take `y_i = g𝔭 φ` with `φ ∈ short`, convert the lattice norm into `‖Θ₁ y_i‖²_σ` with `normSqAt_targetLattice`, and apply the definition of shortness. [source]
12. **(121, `h_index`)** Index: `IndexLe y (dim · indexPerDim)`. [source]
13. **(122, `h_errorUnit_nonneg`)** `u ≥ 0` (`HasLogBound.pos`). [source]
14. **(123–125, `hy_int`)** For every `i`, `∃ g ∈ t, y_i ∈ g𝔭(integral forms)` (short ⊂ integral). [source]
15. **(126, `refine (indexLe_normalizedPoincare …).mono`)** Theorem A(b) gives `IndexLe y (#t·dim(source)·2u)`; by monotonicity it suffices to show `#t·dim(source)·2u ≤ dim·indexPerDim`. [source]
16. **(127–128, `calc`, `grw [ht_card]`)** `#t·dim(source)·(2u) ≤ 5·dim·log(1+2b²)·(2u)`; the side condition that the factor `2u ≥ 0` comes from step 13. [source] (main inequality written out) — how the side condition is closed **[guess]**
17. **(129, `ring`)** `5·dim·log(1+2b²)·2u = dim·(10·log(1+2b²)·u)`. [source]
18. **(132–134, `h_long`)** Theorem C: `dim·(M − 3·loss) ≤ n·logNormSq + 2·dim·indexPerDim`. [source]
19. **(135, `h_loss_pos`)** `loss > 0`. [source]
20. **(136–137, `h_main`)** `n·(M + loss) ≤ dim·(M + loss)`; from `n ≤ dim` (step 10) and `M + loss ≥ 0` (`mainAmount_nonneg` + step 19). [source]
21. **(138, `let err`)** `err = 4·loss + 2·indexPerDim`.
22. **(139–141, `h_both`, `simp`+`linarith`)** `n·m·rem ≤ dim·err`. [source] (goal written out). Linear combination: expanding h_long gives `n·m·rem ≤ n·M + n·loss − dim·M + 3·dim·loss + 2·dim·indexPerDim`; by h_main, `n·M + n·loss ≤ dim·M + dim·loss`; summing, `n·m·rem ≤ dim·(4·loss + 2·indexPerDim)`. **[guess]** (coefficients 1·h_long + 1·h_main)
23. **(143, `h_half`)** `dim ≤ 2n`. [source]
24. **(144, `h_share`)** `4/b² ≤ 1/2` (`le_of_hasLogBound`). [source]
25. **(145, `ring`)** `dim = (1 − 1/2)·dim·2`. [source]
26. **(146, `grw [h_share]`)** `(1 − 1/2)·dim·2 ≤ (1 − 4/b²)·dim·2`. [source]; how the side condition `dim·2 ≥ 0` is closed **[guess]**
27. **(147, `grw [h_many]`)** `(1 − 4/b²)·dim·2 ≤ n·2`. [source]
28. **(148–149, `hn_pos`)** `n > 0`: from `0 < dim ≤ 2n` and `2 ≥ 0`. [source]
29. **(151, `h_err`)** `|2·err| ≤ f·a·L⁵` (`le_of_hasLogBound`). [source]
30. **(152, `refine le_of_mul_le_mul_left _ hn_pos`)** Since `n > 0`, it suffices to show `n·(m·rem) ≤ n·(faL⁵)`. [source]
31. **(153, `grw [h_both, ← le_abs_self]`)** `n·m·rem ≤ dim·err ≤ dim·|err|`; side condition `dim ≥ 0`. [source]
32. **(154, `grw [h_half]`)** `dim·|err| ≤ 2n·|err|`. [source]
33. **(155, `rw`)** `2n·|err| = n·|2·err|`. [source]
34. **(156, `grw [h_err]`)** `n·|2·err| ≤ n·faL⁵`; side condition `n ≥ 0`. [source]

## 3. Major lemmas invoked

- `enough_forms` (Theorem B): `dim > 0` and `∃ t`, `#t·dim(source) ≤ 5·dim·log(1+2b²)`, `(1−4/b²)·dim ≤ dim ⨆_{g∈t} im(g𝔭)`. → the translations and the size of the family (step 1).
- `span_short_integralRamified_eq_top` (Theorem A(a)): the integral forms with squared norm bounded by `exp(M − m·rem + faL⁴)` span the source. → existence of the short family (step 3).
- `indexLe_normalizedPoincare` (Theorem A(b)): if `y_i ∈ ⋃_{g∈t} g𝔭(integral)` then `IndexLe y (#t·dim(source)·2u)`. → the index bound (step 15).
- `TwistedLattice.covolumeLe_of_normSqAt_le` (Hadamard): if every `‖z_i‖²_σ ≤ eʰ` then `CovolumeLe z (n·h)`. → the covolume bound (step 11).
- `normSqAt_targetLattice`: the `σ`-squared norm in the target lattice `= ‖Θ₁ y‖²_σ`. → linking the shortness condition to the lattice norm (step 11).
- `integral_forms_long` (Theorem C): linearly independent, `n ≥ (1−4/b²)·dim`, `IndexLe y δ`, `CovolumeLe y c` ⇒ `dim·(M − 3faL⁴) ≤ c + 2δ`. → the lower bound (step 18).
- `mainAmount_nonneg`: `M ≥ 0`. → cancellation of the `M` terms (step 20).
- `exists_fun_fin_finrank_span_eq` (Mathlib): from a set, as many linearly independent vectors as the dimension of its span. → choosing the family (step 7).
- `HasLogBound.pos`, `le_of_hasLogBound`: positivity and size comparisons from the scale hypotheses. → steps 13, 19, 24, 29.

## 4. Steps whose internals I could not explain

- Steps 13 and 19 (`HasLogBound.pos`): from which scale hypotheses `u > 0`, `loss > 0` follow is not visible in this file.
- Step 24 (`4/b² ≤ 1/2`) and step 29 (`|2·(4faL⁴ + 20·log(1+2b²)·u)| ≤ faL⁵`): `le_of_hasLogBound` is a general automation; which scale inequalities close them (e.g. `20·log(1+2b²)·u ≪ faL⁵`, `u = faL³`) cannot be explained without reading its body.
- Step 10: how simp establishes the identity `finrank target = dim` (definitional, or a simp lemma) is unclear.
