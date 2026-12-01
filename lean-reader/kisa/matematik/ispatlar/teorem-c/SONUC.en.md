---
layout: evidence
title: "Theorem C file (`New/Determinant/Twist/LongForms.lean`)"
lang: en
translation_of: SONUC.html
---

# Theorem C file (`New/Determinant/Twist/LongForms.lean`)

2026-12-01. [Translation](ISPAT-METNI.en.html) · [Lean steps](LEAN-ADIMLARI.html) · [Step coverage](ADIM-KAPSAMI.html) · [Step audit](ADIM-DENETIMI.html)

The seven lemmas/theorems in the file: Theorem C (`integral_forms_long`), the lemma by which the Galois side supplies the twists
(`exists_hasSmallRatios_heightLe_liftDeterminant_div`), and five auxiliaries. The protocol is the same as before; the bodies of external lemmas are out of scope.

| Measurement | Elementary (P5, P8, P9) | Main inequality | Theorem C file |
|---|---|---|---|
| Translation steps / [guess] | 54 / 16 | 34 / 4 | 65 / 12 |
| Blind step coverage | 54 K, 0 H | 40 K, 1 Ks, 0 H | **49 K, 0 Ks, 0 Y, 0 H** |
| Agreement of guesses | 15/16 + 1 partial | 3/4 + 1 partial | **12/12** |
| External lemma statements | — | 8/9 + 1 minor difference | 16/19 + 1 minor difference, 2 not verifiable |
| Algebraic audit | 8/8 | 5/5 + 1 by hand | 4/4 + 1 by hand |

**Reading:** in all three measurements there is no mistranslation at the step level. The Theorem C file is also an "assembly": the heavy work is on the Galois side (existence
of the twists) and in the lattice lemmas. The file's own bodies consist of height and volume computations. The symbolic audit showed that the term mainAmount = m·k·dirAmt
is built by summing over the m lifts; this is the source of the main term that cancels in the main inequality.

**Limits:** the declarations of two external lemmas (`IsRegularFamily.toHasSmallRatios`, `HeightLe.mono/mul/pow/prod`) could not be found with grep;
their statement counterparts were not verified. The step counts differ (translator 65, blind count 49): the translator split some tactic blocks into several
steps. The internal proofs of the Galois side (Selmer, odd Sha, Galois representations) were not read. Lean was not run; the models are from the same family;
no human audit.
