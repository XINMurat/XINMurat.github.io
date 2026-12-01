---
layout: evidence
title: "P10 result: article and comparison with three baselines"
lang: en
translation_of: SONUC.html
---

# P10 result: article and comparison with three baselines

2026-11-29. [Article](MAKALE-P10.html) · Article hash *(not published)* · Comparison data *(not published)* · [TAMND](KARSILASTIRMA-TAMND.html) · [MIT](KARSILASTIRMA-MIT.html) · [XINMurat](KARSILASTIRMA-XINMURAT.html)

## Method

- **Article:** written from only two sources: the [single reading path](../yol-plani/OKUMA-YOLU.en.html) and the [P09 reader answers](../p09-okuma-yolu-v1/CEVAPLAR.html). No new source reading or external site information was used. It was frozen with a hash before the baseline comparison.
- **Questions:** the same eight questions as in earlier rounds and the same 0/1/2 content scale.
- **Baselines:** baseline levels were taken **fixed** from round 9; the sites were not re-graded. There are three reasons for this:
  - comparability,
  - the TAMND site returning 403 on direct access,
  - the XINMurat baseline being the first Lean case page. The new page arising from this work (`case-study-lean-reader`) is not live and was not taken as a baseline, to avoid comparing the work with itself.
- **Grader:** the same author. Not blind, not causal.

## Result

| Baseline | Article more / same / less (P10) | (round 9) | What changed |
|---|---|---|---|
| TAMND mathematical exposition | 2 / 5 / 1 | 2 / 4 / 2 | Q3 is now at the same level (1 → 2, site 2). On Q5 the site is still ahead |
| MIT verification record | 6 / 2 / 0 | 6 / 2 / 0 | Unchanged. The MIT page does not explain mechanisms; its purpose is different |
| XINMurat first case page | 6 / 2 / 0 | 6 / 2 / 0 | Unchanged. The case page explains the tool, not the mathematics |

The article's content level is `2, 2, 2, 2, 1, 2, 2, 2`. The only difference from round 9 is Q3. The change comes from the information added by P04 and from the P09 reader transferring it.

## What the article newly carries relative to the baselines

The items below were not in earlier articles either. Whether they are on the baseline sites was not re-checked in this round.
- The analytic goodness condition of the prime pair (`PairGood`: zero-free box and square-root sum bound for twisted characters) and the existence of the pair via a density argument.
- The treatment of the circularity question at source level, and its limit.
- That 401 is not necessary (ThmBab for every Ct ≥ 1) and the numerical source of 400.
- The place in the mechanism of θ being able to approach 1/2 (the θ ≤ 3/4 observation and the "if θ ≥ 0.9" counterexample).

## What the article still loses

- **Q5:** the function of Galois representations and the theta lift. The TAMND site is 2 here, the article 1. This is the only big gap that nine rounds and P01–P07 could not close.
- The inner mathematics of the upper chain (`riemannHypothesis … everyCharacter`). The article gives only the names and the order.

## What this result does not show

- It does not show the overall quality of the sites or a ranking. Each baseline was written for a different purpose.
- It does not show a human understanding rate or a learning gain.
- "More" is the content level of a question; it does not mean one text is more correct than the other.
- Baseline levels were coded in round 9. Whether the sites changed after that date was not checked.
