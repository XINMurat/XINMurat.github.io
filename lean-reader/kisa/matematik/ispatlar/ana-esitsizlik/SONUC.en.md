---
layout: evidence
title: "Hard proof: the main inequality (`star_inequality`)"
lang: en
translation_of: SONUC.html
---

# Hard proof: the main inequality (`star_inequality`)

2026-12-01. [Translation](ISPAT-METNI.en.html) · [Lean steps](LEAN-ADIMLARI.html) · [Step coverage](ADIM-KAPSAMI.html) · [Step audit](ADIM-DENETIMI.html)

`New/Reduction/MainInequality.lean:87–157`; the proof calls nine major lemmas (theorems A, B, C, lattice and Hadamard bounds).
Protocol the same as the previous pilot. The internal proofs of the lemmas are out of scope.

| Measurement | Elementary pilot (P5, P8, P9) | Main inequality |
|---|---|---|
| Translation steps / [guess] | 54 / 16 | 34 / 4 |
| Blind step coverage | 54 K, 0 Ks, 0 H (in scope) | 40 K, 1 Ks, 0 Y, 0 H (41 steps) |
| Agreement of guesses | 15/16 + 1 partial | 3/4 + 1 partial |
| Translation of lemma statements | — | 8/9 match, 1 minor difference |
| Algebraic audit | 8/8 | 5/5 symbolic + 1 by hand |

**Contrary to expectation, the body of the hard proof was easier to translate.** Why: the body is a short "assembly" that leaves the heavy work to nine lemmas; within
itself it has only linear combinations and size comparisons, with a smaller share of automation (4/34). The difficulty is not in the body but inside the called
lemmas. The main step (22) was verified symbolically: the linear combination of Theorem C and the main-term bound cancels the huge main term M
exactly and leaves n·m·rem ≤ dim·(4·loss + 2·indexPerDim); this is the computational counterpart of the claim "the main term cancels" at the top of
MainInequality.

**The only "partial":** in one quantification Lean says "every g ∈ D.chosenGL", the translation "every g ∈ GL": the chosen subset is lost.

**What it does not show:** the proofs of the nine lemmas (Theorems A, B, C and the lattice bounds) were not read; the real difficulty is there and their rates are unknown.
Lean was not run; the models are from the same family; no human audit.

**Next candidate:** the body of one of the called lemmas, for example Theorem C (`integral_forms_long`).
