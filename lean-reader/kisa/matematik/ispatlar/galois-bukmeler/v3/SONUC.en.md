---
layout: evidence
title: "Translation with an automatic context package (version 3)"
lang: en
translation_of: SONUC.html
---

# Translation with an automatic context package (version 3)

2026-12-01. [Translation v3](ISPAT-METNI.en.html) · [Blind evaluation v3](ADIM-KAPSAMI.html) · [v1](../SONUC.html) · [v2](../v2/SONUC.html)

The context package was produced by Röntgen's `baglam_paketi.py` script (113 names; copied from Lean, not published). Instructions same as v2.
Translator and evaluator are fresh sessions; the same 102-step Lean list.

| Measurement | v1 (no context) | v2 (hand-made package) | **v3 (automatic package)** |
|---|---|---|---|
| Blind step coverage (102) | 99 K, 3 Ks | 101 K, 1 Ks | **101 K, 1 Ks** |
| Wrong steps | 0 | 0 | 0 |
| Guesses | 9/13 agree | 25/33 | 9/12 |
| External lemma statements | 8 agree, 2 minor differences, 5 not given | 30/32 | **33 agree, 6 minor differences, 0 not found (39)** |
| Overall summary | 4/7 correct | 7/8 | 3/5 correct, 2 partial |
| Definition formulas | — | 9/9 | **13/13** |

**Reading:** the automatic package is as good as the hand-made package in step coverage and in definitions; it is broader on external lemmas (39 lemmas, none missing).
The overall summary is shorter and less accurate (3/5); the package supplies local information, not the question "what does this file do as a whole".
Limits: session differences; a single file; the same model family; no human audit.
