---
layout: evidence
title: "Invariant layer test v1 — evaluation and result"
lang: en
translation_of: SONUC.html
---

# Invariant layer test v1 — evaluation and result

2026-11-29. [Protocol](PROTOKOL.html) · [Tasks](GOREVLER.html) · [Criteria](OLCUTLER.html) · [Answers](CEVAPLAR.html) · [Summary (input)](OZ.html)

Input hashes were verified after the answer: nothing changed. The reader reported reading only `OZ.md` and `GOREVLER.md`;
no protocol deviation.

## Q1–Q8

| Question | Score | Rationale |
|---|---|---|
| Q1 | 2 | Zero-freeness from an upper bound (idea 1) and x^(−1/2+ε) (idea 5); said that the formal statement is not in the document |
| Q2 | 2 | Positive weight, pole sign, Landau; idea 2 preserving the sign information |
| Q3 | 2 | ℚ(√−d), inert primes, choice of d; "the pair is not in the document, single d" |
| Q4 | 2 | Error of the prime sum; volume from below, size from above; division by m |
| Q5 | 1 | Theta (ideas 3, 5) and Galois (6b) correct. Linked "geometry" to the Arakelov principle of idea 4; the geometry in the criterion (Shimura/cohomology producing Galois representations) is not in the summary, and it did not separate this as "not in the document" |
| Q6 | 0* | "Not in the document": correct limit |
| Q7 | 2 | Said explicitly that the document says nothing about correctness and does not make the distinction |
| Q8 | 0* | "No, the document gives no names": correct limit |

**2, 2, 2, 2, 1, 0*, 2, 0*.** (*: content 0, limit correct; there is no other correct answer in this document.)

## E1–E12

**12/12 correct.** All four of the four matched pairs from the two versions were put under the same idea: E2–E3 (idea 2), E4–E5 (idea 3),
E6–E7 (idea 4), E10–E11 (idea 6b). The reader did not know which version the steps came from.

## T1–T3

| Task | D | K | B | S |
|---|---|---|---|---|
| T1 inert primes, the same set as idea 2 | 2 | 2 | 2 | 2 |
| T2 nonzero and integral; 6(a) independence and determinant | 2 | 2 | 2 | 2 |
| T3 weak form: "not in the document" + marked inference | 2 | 2 | 2 | 2 |

## What it shows

- **The abstract skeleton matches the concrete steps of the two versions discriminatingly.** A reader who saw no names put all twelve of twelve
  mixed steps from the two versions under the correct idea; each of the four matched step pairs done with different tools was gathered under the same idea. The finding "same theory,
  different tools" was thus tested from two directions: we extracted the skeleton from two sources; the reader who saw the skeleton put the steps
  back in place.
- **The abstract skeleton alone carries the main questions of the proof.** Q1–Q4 and Q7 full marks; with only these six paragraphs.
- **The cost of abstraction is clear:** Q8 ("return to the concrete basis") and Q6 (401) are impossible at this layer; in Q5 what "geometry" is
  gets lost in the abstract layer. The reader linked the word to the Arakelov geometry in idea 4; the actual geometry (Shimura model, ℓ-adic
  cohomology) is only implicit in the summary behind "Galois representations". In the next version a sentence could be added to 6(b).

## What it does not show

- **How easy the matching task is.** The step descriptions were written by the editor who wrote the skeleton; some carry the skeleton's words
  (for example "cancellation" in E12, "constant 1" in E7). 12/12 shows that the matching can be done with these descriptions; not that
  a reader looking at the source code could do the same.
- **Correctness of the skeleton or of the proof.** The reader trusted the skeleton; that the skeleton really works this way in both versions rests on
  our concept-level reading.
- **Human understanding.** A single model reader, a single run; model prior knowledge (Stepanov–Bombieri, Arakelov) cannot be isolated. The grader is the author of the skeleton.
