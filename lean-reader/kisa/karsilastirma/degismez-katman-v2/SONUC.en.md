---
layout: evidence
title: "Invariant layer test v2 (raw statements) — evaluation and result"
lang: en
translation_of: SONUC.html
---

# Invariant layer test v2 (raw statements) — evaluation and result

2026-11-29. [Protocol](PROTOKOL.html) · [Tasks](GOREVLER.html) · [Criteria](OLCUTLER.html) · [Answers](CEVAPLAR.html) ·
Raw pieces *(not published)* · [Key](ANAHTAR.json) · [Summary](OZ.html)

Input hashes were verified after the answer: nothing changed. `OZ.md` is byte-for-byte identical to v1. The reader reported reading only the three permitted files;
no protocol deviation.

## Result

| | Correct | |
|---|---|---|
| Total | **11/12** | v1 (with summaries): 12/12 |
| Pieces of the long version (no doc comments) | **5/5** | |
| Pieces of the short version (with doc comments) | 6/7 | |
| Matched pairs under the same idea | **4/4** | (H5, H9) 2 · (H7, H10) 3 · (H3, H11) 4 · (H1, H4) 6 |
| Wrong answers given with high confidence | 0 | |

**The only wrong one:** H8, the `star_inequality` of the short version (m·rem ≤ f·a·log⁵ b). Key: idea 4 (main inequality). Reader: idea 5,
with **medium** confidence; its rationale was "the factor m", and it wrote itself that it could also be idea 4. The main inequality sits at the intersection of two ideas
(output of 4, input of 5); it was not foreseen as a second option in the criteria, so it was counted wrong.

**P1 (separating the versions), unscored:** the reader separated the two groups flawlessly: pieces with doc comments and the `D : Data P` structure (short) and pieces without comments,
with abbreviated names, in the `Formalism.`/`GlobalTheory.` namespaces (long). It did not say which group was which version; it was not asked.

## What it shows

- **The weak point of v1 is closed.** When the source code itself was given instead of the editor's summaries, the matching dropped from 12/12 to 11/12;
  the only loss is on the boundary between two ideas and with medium confidence.
- **It works without doc comments too.** The pieces of the long version have not a single line of explanation (bare `def`/`structure`/`theorem`). All
  five of them were put under the correct idea. The reader's rationales rest on elements in the definitions: `ZeroBox` and `1 − 1/400`, `IsOddPos` and
  `p^(2e+1)`, `muMaxDual ≤ 0`, `shaLen`, `GmLevel j y ≤ y^θ ⇒ ZeroFreeAbove`.
- **The different tools of the two formalizations go to the same idea.** All four of the four matched pairs were put under the same idea, and the reader noted itself that the pairs
  "look very different" from each other (P2). The finding "same theory, different tools" was thus tested at the raw source level
  as well.

## What it does not show

- **Neutrality of the selection.** The editor chose which declaration to take, with which line range; the selected lines may be the discriminating ones.
  The same rate should not be expected with randomly chosen declarations.
- **Correctness of the skeleton.** The reader took the skeleton as given; that the skeleton really works this way in both versions rests on our concept-level
  reading.
- **Human understanding or correctness of the proof.** A single model reader, a single run; model prior knowledge (Lean/Mathlib, Arakelov, Iwasawa) cannot be isolated;
  the one who selected and the one who graded is the same editor.
