---
layout: evidence
title: "Item coverage · mathematical text (version 2) ↔ Lean statements S1–S10"
lang: en
translation_of: SONUC.html
---

# Item coverage · mathematical text (version 2) ↔ Lean statements S1–S10

2026-12-01. [Items](OGELER.html) · [Matching](ESLESTIRME.html)

Method: a model that had not seen the translation split the ten Lean statements into 130 items (bound variable [B], hypothesis [V], quantifier/filter [N],
conclusion [S], constant/exponent [C]; each with file:line). A separate model searched for each item in the mathematical text: preserved (K), partial (Ks),
missing (Y), technical (T, out of scope).

**Coverage (129 items excluding T):** K 95 (74%) · Ks 28 (22%) · Y 6 (5%). Weighted (K = 1, Ks = ½): **84%**. Preserved at least partially: 95%.

| Item type | K | Ks | Y | Weighted |
|---|---|---|---|---|
| Constants, exponents [C] | 34 | 1 | 2 | 93% |
| Conclusions [S] | 26 | 4 | 1 | 90% |
| Hypotheses [V] | 22 | 2 | 3 | 85% |
| Quantifiers [N] | 7 | 4 | 0 | 82% |
| Bound variables [B] | 6 | 17 | 0 | 63% |

**The weakest type is bound variables:** 17 of 23 are "partial": the variable is there but its type (ℕ, ℝ, Primes, DirichletCharacter) is not written.
This is the numerical counterpart of the "is x an integer" difference in the back-check.

**The six missing items:** five in S7 (the hypothesis 0 < ε < 1/100 and the constant 1/100 are not repeated in S7, they are left to S6; the lower bound
x^(ε/6) − 1 ≤ log x₁ and its constant are missing), one in S10 (the hypothesis N ≠ 0). None of them changes the chain, but S7 read on its own is incomplete.

**Per statement:** the most faithful are S2 (scale conditions, 18/20 K) and S6; the loosest S4 (3 of 5 items partial: `rem`, f, a are not
defined in the text) and S7.

**Limits:** item extraction and matching are separate model sessions but the same model family; no human audit. The "partial" boundary relies on
judgment. The measure is for statements; it does not measure the translatability of proof bodies.

**Fix proposal (for version 3):** a variable-type table in Notation; the ε range and the lower bound on log x₁ in S7; N ≠ 0 in S10;
the definition of rem, f, a in S4. With these, expected weighted coverage is above 95%.

## After version 3 (same 130 items, new matching session)

[Matching v3](ESLESTIRME-v3.html) · for comparison [version 2](MATEMATIK-METNI-v2.html)

| | K | Ks | Y | Weighted |
|---|---|---|---|---|
| Version 2 | 95 | 28 | 6 | 84% |
| **Version 3** | **120** | **9** | **0** | **97%** |

- No missing items remain. Bound variables rose from 63%; the type table worked.
- Eight of the remaining nine "partial"s are of the same kind: the implicit parameters P = (q₀, d) and D are not quantified separately in each statement, only
  defined in Notation. This is a writing choice (usual in mathematical texts); the ninth is S4 deferring its scale conditions to S2.
- Caution: the v2 and v3 matchings were done by different sessions; a small part of the increase may be a session difference. Version 3 is not the text read by
  the earlier prediction rounds (they read version 2; their hashes are tied to it).
