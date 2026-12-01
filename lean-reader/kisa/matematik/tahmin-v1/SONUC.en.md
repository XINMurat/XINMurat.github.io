---
layout: evidence
title: "Prediction round v1 · result"
lang: en
translation_of: SONUC.html
---

# Prediction round v1 · result

2026-12-01. [Protocol](PROTOKOL.html) · [Tasks](GOREVLER.html) · [Key](ANAHTAR.html) · [Scoring](PUANLAMA.html)

Input: only the mathematical text (version 2). None of the answers is written in the text; readers did the computations by hand (scripts forbidden).
The key was computed with a script before the readers. The grader is a separate model that did not see the text. Hashes were verified after the answers.

**Result: both readers 16/16.** Both solved the trap in P1 ("none fails") correctly; the two numerical thresholds (≈ 3,316 and
≈ 2.9·10⁴) are within the accepted range.

**Grader's notes on the key:** in P7 the readers justified the strict inequality (ε < 1/100) via log b > x^ε better than
the key did; in P3 the boundary case ε = 1/200 is left open in the key; in P4 the assumption that "+3" does not change does not follow directly from the text
(the readers marked it as a "guess").

**What it shows:** the mathematical text is enough to make correct inferences on questions whose answer it does not state: counterfactual computation, derivation and numerical
threshold. This is a measurement of the "going beyond the text" kind that earlier rounds could not measure. In two places the readers refined the key.

**What it does not show:** the tasks are of the computation kind; the reader is a model and strong at this kind of computation. The tasks and the key were written by the author of the text;
the ceiling was reached again, so harder tasks are needed (e.g. ones that combine several statements or ask for a source fragment
not in the text). No human reader.
