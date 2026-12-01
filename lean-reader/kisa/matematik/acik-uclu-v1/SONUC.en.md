---
layout: evidence
title: "Open-ended round v1 · result"
lang: en
translation_of: SONUC.html
---

# Open-ended round v1 · result

2026-12-01. [Protocol](PROTOKOL.html) · [Tasks](GOREVLER.html) · [Criteria](OLCUTLER.html) · [Scoring](PUANLAMA.html)

Five open-ended tasks, three different model readers, a blind grader (not knowing the models, by criterion; identities revealed after scoring).

| Reader | Model | O1 | O2 | O3 | O4 | O5 | Total (20) |
|---|---|---|---|---|---|---|---|
| X | sonnet | 3 | 4 | 4 | 3 | 3 | 17 |
| Y | haiku | 1 | 3 | 3 | 2 | 1 | 10 |
| Z | opus | 4 | 3 | 4 | 3 | 3 | 17 |

**What it shows:** for the first time the ceiling was not reached and the tasks separated the readers: the small model is clearly behind. The separation is largest in O1 (weakest
link) and O5 (next reading), i.e. in tasks that require judgment. None of the three readers made an unmarked false claim (the deduction was never
triggered); the habit of marking the uncertain as "guess" is consistent. All three built the passage from integer to real (O3) with ⌊y⌋; the source
does it this way too.

**What it does not show / caution:** no separation between the two strong models (17–17). The grader's warning: part of the separation comes from the criterion's narrow acceptance
list. Y choosing S5→S8 and S8→S9 as the weak link is not wrong, just different from what the criterion expected; in O4 the candidate all three readers
chose (the relation f = φ(q₀)·#Φ_a) was not in the list. So this round partly measures "thinking the same as the person who wrote the criterion". The criteria and
tasks were written by the author of the text; no human reader.

**For the next step:** leave the criterion open-ended (score by whether each claim can be verified in the source, instead of a pre-written acceptance list),
or two independent graders and the agreement between them.

## Addendum: rescoring with an open criterion (same answers)

The acceptance list was removed; two independent graders (opus, sonnet) checked each claim in the source themselves, four dimensions × 0/1
([OLCUTLER-ACIK.md](OLCUTLER-ACIK.html), [P1](PUANLAMA-ACIK-P1.html), [P2](PUANLAMA-ACIK-P2.html)).

| Reader | List criterion | Open criterion P1 | Open criterion P2 |
|---|---|---|---|
| X (sonnet) | 17 | 20 | 20 |
| Y (haiku) | 10 | 20 | 19 |
| Z (opus) | 17 | 19 | 19 |

- **The 7-point gap between haiku and the others closed.** The separation under the list criterion came largely from the criterion: haiku had made different but
  defensible choices.
- **The two graders are nearly identical** (at most 1 point difference); but both are at the ceiling, so the agreement carries no information.
- **The open criterion removes bias but does not discriminate:** 0/1 dimensions are too coarse. All three readers are correct, justified, concrete and honest.

**Lesson:** the two criteria showed two different errors: the list criterion is biased, the open criterion is coarse. To discriminate, either the dimensions should be graded
(0–3, with an example for each grade) or the answers should be compared in pairs ("which is better, and why?").

## Addendum 2: pairwise comparison (same answers)

[Protocol](CIFT-PROTOKOL.html) · [P1](CIFT-P1.html) · [P2](CIFT-P2.html). Five tasks × three pairs = 15 decisions; P1 (opus) saw the pairs in one order,
P2 (sonnet) in reverse order. Win 1, tie 0.5 (no ties were given).

| Reader | P1 | P2 |
|---|---|---|
| Z (opus) | 8 | 8 |
| X (sonnet) | 6 | 7 |
| Y (haiku) | 1 | 0 |

- **Agreement 14/15.** The only difference is the X–Y pair in O4 (P1 Y, P2 X).
- **No order bias visible:** the answer shown first won 6/15 times in P1 and 8/15 in P2; content, not order, decides the winner.
- **The ranking is the same for both graders: opus > sonnet > haiku.** The two strong models that tied 17–17 on absolute scores separated here;
  opus beat sonnet in three of the five tasks (O3, O4, O5), sonnet won two (O1, O2).

**Lesson of the three measurements:** the list criterion discriminated but was biased; the open criterion was not biased but was coarse (ceiling); pairwise comparison both
discriminated and came out consistent across two independent graders. But haiku scoring 19–20 on the open criterion while losing almost always in pairs
shows that this comes from being "shallower", not "wrong". Limit: this is a reader-model ranking; it measures the readers' depth of inference,
not the clarity of the guide or the text. No human reader.
