---
layout: evidence
title: "Pilot: translating proof bodies into mathematical language (P5, P8, P9)"
lang: en
translation_of: SONUC.html
---

# Pilot: translating proof bodies into mathematical language (P5, P8, P9)

2026-12-01. [Translation](ISPAT-METNI.en.html) · [Lean steps](LEAN-ADIMLARI.html) · [Step coverage](ADIM-KAPSAMI.html) · [Step audit](ADIM-DENETIMI.html)

Three proofs (`New/Reduction/OneSidedBound.lean`): the bound on the remainder (S5), x^(−1/2+6ε) on integers (S8), the passage to reals (S9, with two auxiliary
lemmas). Lean has already checked these proofs; what is measured here is only the faithfulness of the explanation.

**1. Translation:** 54 steps; 16 are [guess] (the intermediate goal of an automatic tactic is not written in the source), the rest [source] (have type, calc line).

**2. Blind step coverage:** a model that had not seen the translation first listed the steps in Lean (60), then searched for them in the translation:
**54 preserved, 0 partial, 0 wrong, 6 missing.** All six "missing" belong to a single auxiliary lemma (`dvd_two_mul_succ_and_not_dvd_succ`,
lines 183–196); that lemma was not named in the scope given to the translator. There is no loss in the in-scope steps.

**3. Audit of the guesses:** of the 16 guessed intermediate goals, 15 match the actual goal in Lean, 1 partially (in P9, how `gcongr` closes the
side goal y⁻¹ ≤ y^t is not visible in the source), none mismatch.

**4. Algebraic audit (sympy and numerical sampling):** all eight testable claims passed. Side finding: the origin of two constants
is now clear: the 3 in 64φ(q₀) + 3 = 1 + 2 (two terms at the x₁ scale), the 26 in 2C + 26 = 13·2 (from ⌊y⌋ ≥ y/2).

## What it shows
For these proofs, despite automatic tactics, the proof bodies can be translated with high faithfulness: all in-scope steps and
15/16 of the guesses are correct. The work done by automatic tactics is mostly simple (linear arithmetic, exponent comparison) and can be
reconstructed from context.

## What it does not show
- The chosen proofs are the most "elementary" part of the main chain: chains of inequalities. The really hard proofs (of the main inequality, the A/B/C theorems,
  the criterion) contain hundreds of lines, deep library lemmas and much more automation; the rate there is unknown.
- Lean was not run; the intermediate goals were built from the source and context. The "match" decisions are also a model's.
- Translation, coverage and guess audit are separate sessions of the same model family; no human audit.
