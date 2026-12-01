---
layout: evidence
title: "A single reading path: from an arithmetic bound to zero-freeness"
lang: en
translation_of: OKUMA-YOLU.html
---

# A single reading path: from an arithmetic bound to zero-freeness

Version 2026-11-29 · P08. The P09 reader read the first version of this document (SHA-256 `fcbd0cc2…`, [P09 input hashes](../p09-okuma-yolu-v1/PROTOKOL.html)). The only section added later: "Four mechanisms tested outside" at the end of §4. This document gathers the P01–P07 source readings and the seven-step route on the dashboard into a single path. It contains no new source reading; every claim rests on source lines in the documents named below.

**What this document does not say:** whether the proof is correct. No re-check with the Lean kernel was done. The explanations are author interpretation; no human reader has tried this path yet.

**For whom:** a technical reader who can read mathematical notation but is not a Lean expert.

**How to read:** read section 1 once, follow section 2 from start to end. Return to sections 3–5 as needed. Section 6 says what is not known.

---

## 1. Prerequisites: six concepts

| Concept | What it means on this path |
|---|---|
| Dirichlet character χ and L(s, χ) | A modular multiplicative function and its associated L-function. The goal is to show that L(s, χ) has no zero in Re s > 1/2. |
| Zero-freeness (`ZeroFree F θ`) | The L-functions of a character family F have no zero in the region Re s > θ. |
| `Gm` | A weighted sum of character values (a "Chebyshev-type" count). If its size is x^(1/2+…), zero-freeness follows. |
| Place w and its weight `lw` | A prime ideal of the number field. `lw(w) = log N(w) / [K:ℚ]`; over the places above a prime, `Σ lw·e = log p` [P03]. |
| Galois cohomology length (`shaLen`) | The quantity counted over the auxiliary field; VWin bounds these. |
| Rank data (`Ranks`) | The family's dimension parameters (n, f, r, t). `t ≤ x^400` [P07]. |

More: [SOZLUK.md](../../lean-export/SOZLUK.en.html).

---

## 2. Main mechanism: seven steps

Each step is a single transition. The source lines are in the route cards on the dashboard (pano.html *(not published)*, "Reading route" tab) and in the file gecisler.json *(not published)*.

1. **From the arithmetic window to the family input** (`SupplyChi.lean:8`). VWin, i.e. the cohomology length bound in the auxiliary fields, is turned into the input needed for a character family (`HostExW`).
2. **From family data to a growth bound** (`CoreGm.lean:12`). From the family data, `Gm(x) ≤ x^(1/2 + (eD+eL+7)ε)` follows. Inner structure: character orthogonality splits Gm into a main term at square-root scale and a separately bounded `SigA` (`ch_core`) [P05, Card 5].
3. **The range where the bound holds** (`WindowInequalityOfArtinInputs.lean:17`). The bound holds not for every x but in a window. The largest of three lower thresholds is taken.
4. **Two representations carrying the same object** (`LevelFamily.lean:41`). The level data and the character family carry the same Gm and the same zero-freeness statement.
5. **From a power bound to an integral condition** (`WindowHypOfRpow.lean:27`). If `Gm ≤ A·y^θ` on `[Y, Y^(1+δ)]`, the weighted integral condition `WindowHyp F θ δ` holds. Infrastructure: the Mellin transform of Gchi is connected to the logarithmic derivative of an L-series (`mellin_ramp`; for modulus 1, ζ'/ζ) [P06, K06].
6. **From the integral condition to zero-freeness** (`lemmaL.lean:13`). Landau's method: the Taylor coefficients of the logarithmic derivative grow fast if there is a nearest pole (`landau_pole_asym`), otherwise they stay slow (`landau_cauchy`). The integral condition forbids fast growth. A real exceptional zero is handled in a separate branch (`landau_dichotomy`, `landau_nearest`) [P06, K07].
7. **Approaching the critical line** (`TopWin.lean:68`). For a zero with Re s = β > 1/2, m = min(β − 1/2, 1/2) and θ = 1/2 + m/2 are chosen. ε is made small enough that `(eD+eL+7)ε ≤ m/2`. Thus the zero falls into the forbidden region.

**In one sentence:** if the cohomology lengths in the auxiliary fields are small (VWin), character counts stay at square-root scale. A square-root-scale count is turned, via Mellin and Landau, into the L-functions being zero-free in Re s > 1/2.

---

## 3. Objects: who comes from where

| Object | What | Where it comes from | Document |
|---|---|---|---|
| (q, d) prime pair | q ≡ 3 (mod 8), d ≡ 7 (mod 16), size windows, q \| d+1 | `pairEx`, i.e. a density argument | [P04](P04-YARDIMCI-ASAL-CISIM.html) |
| Auxiliary field E | `IsChiField`: the fixed field of a subgroup H | `hostLevel`, `hostCond` | ev-sahibi.md *(not published)* |
| `Host` | Character, exponent, (q, d) and modulus N | `exists_host_with_level_prime` | P04 |
| `Ga` | Sum over places of `2·lw·e·(Σ gainD − tau)` | `SizeData₂.Ga` | ga-tanim-v1 *(not published)*, P03 |
| gain, tau | gainP and tauP formulas | `tieWeightData`, `exists_refill` | gain-tau-v1 *(not published)*, [P01](P01-KAPANIS.html) |
| g0, gU, Pr, tv | Gain candidates, cost, tau terms | Formal group comparison (`numeric_comparison_of_constants`) | [P02](P02-GAIN-TAU-GIRDILERI.html) |
| `FamP` (family) | Scale family; carries `fills` at every point | `classSel → … → exists_ledPart → Kit → FamP` | P01 |
| Lattice package | `FrameReal_at`, `JointARam`, `WordsR` | Lattice geometry | [P05](P05-GEOMETRI-KARAKTER-KARTLARI.html) |

---

## 4. Examples (not actual proof values)

- **lw normalization.** Let [K:ℚ] = 4 and let p split into two places with e = 2, f = 1. At each place lw·e = log p / 2; the sum over the two places is log p. [P03]
- **gain and tau.** VV a single representative, m = 2, ep = 1, tv = 1.2, Dp = 3: tauP = 13. gU − Pr = 4, g0 = −2, outside g0 = 3: gainP = 7. Difference −6. Positive gain and tau do not require a positive difference. [gain-tau-v1]
- **Word count.** For C0 = 2, Gam = 1, sg = 0.05, Dstar = 1, 40 words, each of dimension 1: RsG = 40 ≥ 20. [P05, Card 3]
- **The exponent 400.** The largest term is x^377 · x^22.67 = x^399.67. The remaining x^0.33 absorbs the constants: t ≤ x^400. [P07]
- **The 401 margin.** To absorb the constant k, (k·x')^400 ≤ x'^401, i.e. k^400 ≤ x'. [P07]

**Four mechanisms tested outside.** In the sieve-to-spectrum project, four small preregistered experiments tested four mechanisms on this path outside Lean. All four passed their criterion. None of them tests RH or this proof; they only make concrete what the mechanism says:
- KS-05: the Mellin transform of a finite Λχ ramp sum agrees with the kernel n^(−s)/(s(s−1)) (step 5).
- KS-06: an FFT peak finds the frequency but not the growth exponent; the growth bound is separate information (step 2).
- KS-07: if the residues are opposite, positive weights do not prevent cancellation either; that is why the argument in Lean additionally requires the same pole and nonnegative multiplicity (step 6).
- KS-08: two functions equal on every good window can grow differently in between; the window condition is not a global bound (steps 3 and 5).

Reports: [sieve-to-spectrum, posts 13–16](https://github.com/XINMurat/sieve-to-spectrum/tree/main/docs/tr).

---

## 5. Conditions: when a step holds

- **ε range:** everywhere 0 < ε < 1/52.
- **Domains:** the Mellin identities in Re s > 1; the Landau lemmas require the zeros to be isolated in Re > 0 and Re < σ [P06].
- **Constants:** the formal group comparison requires `5 ≤ dl1`, `4 ≤ dl2` and `1 ≤ Pr1`; these come from the family's `fixed` field [P02].
- **Windows:** the results hold for sufficiently large x and in certain windows. Outside the window, for x > x1 the index set may be empty [P01-KAYNAK-IZI].
- **Goodness of the pair:** `PairGood` requires, for twisted characters, a zero-free box up to 1 − 1/400 and a square-root sum bound [P04].
- **Galois:** `factEtaMean` requires the field to be Galois [P03].

---

## 6. Open limits: what is not known

| Topic | Status | Document |
|---|---|---|
| Correctness of the proof | Not the subject of this work; no kernel check | — |
| Galois/theta side (Q5) | The names `TLiftK` + `GeoOne` are known; the mechanism was not explained | galois-kaynaklari.md *(not published)* |
| The eleven geometry hypotheses of `linkGLOBAL7_min` | How they are supplied was not traced | P05 |
| Proof of the zero-free box | `stage` → mean square, PNT, exceptional zero; inner proofs not read | P04 |
| The choice of 377 and 1/400 | Source not traced | P07 |
| Inner proofs of the Landau lemmas | Only the statements were read | P06 |
| Semantic matching of all declarations | 12 of 13 declarations matched at name level | EXPLANATION.md *(not published)* |
| Reader success | Not measured; P09 and P11 pending | PLAN.md *(not published)* |

---

## Appendices (historical, not part of the main path)

These files are records of earlier rounds. Scores and articles are kept unchanged; the main path does not replace them.

- Reader rounds 1–9: [SONUC.md](../SONUC.en.html), [round 2](../tur2/SONUC-V2.html) … [round 9](../tur9/SONUC-V9.html)
- Closing inventory and question pool: kapanis-envanteri *(not published)*
- Six-task A/B reader experiment: [alti-gorev-v1](../alti-gorev-v1/SONUC.en.html)
- Detailed mathematical transitions (33 cards): MATEMATIKSEL-GECIS.md *(not published)*
- Old reading guide: OKUMA-REHBERI.md *(not published)*
