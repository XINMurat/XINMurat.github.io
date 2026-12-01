---
layout: evidence
title: "Pilot: from Lean to a mathematical text, then testing (short version)"
lang: en
translation_of: SONUC.html
---

# Pilot: from Lean to a mathematical text, then testing (short version)

2026-12-01. [Mathematical text](MATEMATIK-METNI.en.html) · [Back-check](GERI-KONTROL.html) · Tests *(not published)* · [Test output](TESTLER-CIKTI.html)

## What was done
1. The ten statements of the main chain (S1–S10) were translated into mathematical notation with LaTeX and Turkish; each carries file:line.
2. A separate model that had not seen the translation compared each statement with the Lean source: **7 match, 3 minor differences, 0 mismatch**.
   Differences: in S6 and S7, that x is an integer and the line range; in S9, the hypotheses on d. All three were fixed (version 2).
3. A Python script tested the scale conditions and the bound chain numerically on a logarithmic scale and varied the parameters.

## Findings: three "why"s answered by computation from the source
- **Why ε < 1/100?** The condition (log b)^100 ≤ x, with log b ≈ x^ε, means x^(100ε) ≤ x. At ε = 0.011 the condition fails.
- **Why x₁ = exp(x^(ε/6))?** With this choice the condition (log x₁)^6 ≤ log b is exactly at the boundary: (x^(ε/6))^6 = x^ε. With ε/5 it fails.
- **Where does the constant 64 come from?** log b ≤ 2x^ε ⇒ log⁶ b ≤ 64·x^(6ε). The 64 is the same as the one in 64 φ(q₀) in S8.
- **½:** with m ≥ x^0.4, at most Re s > 0.6. m ≥ √x gives exactly ½. If m ≥ x^0.6, then β < ½ would follow; S1 does not accept this,
  and such a bound would contradict zeros on the critical line [Y: this last part is interpretation, it is not written in the source]. On this reading ½ is
  pinned from both sides; this may also explain why the upper bound on m sits in the scale table.
- The four conditions of S2, with the choices in S7, hold together after log x ≳ 3·10⁴ (ε = 0.005): "sufficiently large x" is really very large.

## What it does not show
- The translation is a model's work; the back-check is also a model. Equivalence was not proved; Lean was not compiled.
- The numerical tests only check consistency of scales and exponents; they do not test the "+3" term (prime number theorem) or the main inequality.
- The paper mutation is at the level of "computation showed", not "machine showed".

## Conclusion
The idea works: the mathematical text can be tested numerically and counterfactually without compilation; "why"s of the choice kind
can be answered from it. Natural next step: generate prediction tasks from this text whose answers are not written in it, and test the reader with them.

**Later (2026-12-01):** prediction tasks were done (`tahmin-v1/`, `tahmin-v2/`), an open-ended round (`acik-uclu-v1/`), a text comparison, item coverage and translations of proof bodies (`ispatlar/`); the proof of the main inequality was also translated and audited there. This record shows the state at that date.
