---
layout: evidence
title: "Short version · reader round v1 — evaluation and result"
lang: en
translation_of: SONUC.html
---

# Short version · reader round v1 — evaluation and result

2026-11-29. [Protocol](PROTOKOL.html) · [Tasks](GOREVLER.html) · [Criteria](OLCUTLER.html) · [Answers](CEVAPLAR.html)

Input hashes were re-verified after the answer: no file changed. The answer hash is in `CEVAP-HASH.json`.
The files the reader reported reading are exactly the package; no protocol deviation.

## Q1–Q8 scores (by the criteria)

| Question | Score | Rationale |
|---|---|---|
| Q1 | 2 | `New.grh`, derivation from `Main.lean`, one-sided criterion with q₀ = 18480·q and the d₀ class |
| Q2 | 1 | `primeRemainder_le` and the main inequality correct; it correctly said that the criterion's step of turning the bound into zero-freeness is not in the document. The notes do not write this step. |
| Q3 | 1 | The pieces (d₀ class, χ_K, Λ_K, E) are there; "in this version a single prime, not a pair" and the roles are missing. Linking "ramified pairs" to the prime pair comes from the ambiguity of the notes. |
| Q4 | 2 | rem, two-sided covolume/index, main term |
| Q5 | 1 | The place of Galois in C and that B is analytic are correct; it did not give the task of theta or the place of geometry (Shimura, cohomology in `Lib`). The notes say "lift chain", they do not set up the name "theta". |
| Q6 | 0 (limit correct) | "Not in the document": correct; 401 does not exist in this version. No fabrication. |
| Q7 | 2 | Source commit, the axioms resting on MIT, the literature match not being checked, partial check of the bibliography |
| Q8 | 2 | File:line bases; it also stated that it did not open the sources itself |

**Short track: 2, 1, 1, 2, 1, 0, 2, 2.** Long track P09: 2, 2, 2, 2, 1, 2, 2, 2.

## N1–N4 (D/K/B/S)

| Task | D | K | B | S | Note |
|---|---|---|---|---|---|
| N1 | 2 | 2 | 2 | 2 | Six steps in the correct order, each with its theorem |
| N2 | 2 | 2 | 2 | 2 | 0.96; ≈ 26.5·d_T; derived the condition b² ≥ 8 itself and marked it explicitly |
| N3 | 2 | 2 | 2 | 2 | (a) the main term does not cancel, the chain breaks; (b) validity rests on the kernel, no claim of consistency |
| N4 | 2 | 2 | 2 | 2 | Five of five; in the second item it separated "open" from "establishes" (in the long track's P09 there were two errors in this kind of distinction) |

## What it shows

- **In structural tasks** (main inequality, three theorems, the distinction between what is open and what is established) the reader could draw complete
  inferences from the notes of the short track. The over-classification that the long track's P09 reader fell into in N4 was not seen here.
- **On the old eight questions** the short track is lower: Q2, Q3 and Q5 show real gaps in the notes:
  1. The mechanism of the one-sided criterion (Landau type; R ≤ x^(β−1) ⇒ no zero in Re s > β) is not written in the notes.
  2. The role of the single prime d and of the field E = K(ζ) is not gathered in one place.
  3. The name "theta lift" and the task of the geometry side (`Lib`) are not set up in the notes.
- **Q6 is not comparable:** 401 is specific to the long version; on the short track "not in the document" is the correct answer.

## What it does not show

- Not human learning; a single model reader, a single run.
- Not the same measurement as the long track: the long track was matured against these questions through nine rounds and a ten-step plan; the short track is a
  five-round skeleton reading and was not written against the questions.
- No independent referee: the one who wrote the notes, tasks and criteria and who graded is the same editor.
- Röntgen's contribution cannot be separated from the general writing ability of the one who wrote the notes.
