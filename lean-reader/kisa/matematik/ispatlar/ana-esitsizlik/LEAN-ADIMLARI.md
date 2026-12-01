---
layout: evidence
title: "star_inequality — Lean adımları (MainInequality.lean 87–157)"
lang: tr
---

# star_inequality — Lean adımları (MainInequality.lean 87–157)

Hedef: `D.m * D.totalRemainder ≤ D.f * D.a * D.logB ^ 5`

| # | Satır | Adım | Kurduğu |
|---|---|---|---|
| L1 | 91–94 | obtain ⟨h_dim_pos, t, ht_card, h_fill⟩ := D.enough_forms | `0 < targetDim`; sonlu `t ⊆ chosenGL`; `#t·finrank(ramifiedSourceForms) ≤ 5·targetDim·log(1+2b²)`; `(1-4/b²)·targetDim ≤ finrank(⨆_{g∈t} range(normalizedPoincare g))` |
| L2 | 95 | let loss | `loss = f·a·logB⁴` |
| L3 | 96 | let logNormSq | `mainAmount − m·totalRemainder + loss` |
| L4 | 97 | let indexPerDim | `10·log(1+2b²)·errorUnit` |
| L5 | 98–100 | let short | `{φ ∈ integralRamified | ∀ g σ, ‖Θ₁(normalizedPoincare g φ)‖²_σ ≤ exp logNormSq}` |
| L6 | 101 | have h_span | `span ℂ short = ⊤` (span_short_integralRamified_eq_top) |
| L7 | 104–106 | obtain ⟨n,y,h_indep,h_many,hy⟩ (blok) | `y : Fin n → targetForms` lineer bağımsız, `(1-4/b²)·targetDim ≤ n`, her `y i` bir `g∈t` için `normalizedPoincare g '' short` içinde |
| L7a | 107 | let images | `⋃_{g∈t} normalizedPoincare g '' short` |
| L7b | 108–109 | have span_eq (simp) | `span images = ⨆_{g∈t} range(normalizedPoincare g)` (h_span kullanılarak) |
| L7c | 110 | obtain exists_fun_fin_finrank_span_eq | `images` içinden `finrank(span images)` uzunlukta lineer bağımsız aile |
| L7d | 111 | refine | `n := finrank(span images)`; `h_many` h_fill + span_eq ile |
| L7e | 112 | simpa | üyelik koşulu |
| L8 | 113 | have hn_le | `(n:ℝ) ≤ targetDim` (lin. bağımsız ⇒ n ≤ boyut) |
| L9 | 115–119 | have h_cov (blok) | `targetLattice.CovolumeLe y (n·logNormSq)` |
| L9a | 116 | refine covolumeLe_of_normSqAt_le | her i, σ için normSq ≤ exp logNormSq'ye indirger |
| L9b | 117 | obtain | `y i = normalizedPoincare g φ`, φ short |
| L9c | 118 | rw normSqAt_targetLattice | kafes normu = Θ₁ normu |
| L9d | 119 | exact hφ_short g σ | |
| L10 | 121–129 | have h_index (blok) | `targetLattice.IndexLe y (targetDim·indexPerDim)` |
| L10a | 122 | have h_errorUnit_nonneg | `0 ≤ errorUnit` |
| L10b | 123–125 | have hy_int | her `y i` bir `g∈t` için `normalizedPoincare g '' integralRamified` içinde |
| L10c | 126 | refine (indexLe_normalizedPoincare t hy_int).mono | IndexLe y (#t·finrank·2errorUnit), monotonluk |
| L10d | 127–128 | calc 1 | `#t·finrank·2eU ≤ 5·targetDim·log(1+2b²)·2eU` (ht_card) |
| L10e | 129 | calc 2 | `= targetDim·indexPerDim` (ring) |
| L11 | 132–134 | have h_long | `targetDim·(mainAmount − 3·loss) ≤ n·logNormSq + 2·targetDim·indexPerDim` (integral_forms_long) |
| L12 | 135 | have h_loss_pos | `0 < loss` |
| L13 | 136–137 | have h_main | `n·(mainAmount+loss) ≤ targetDim·(mainAmount+loss)` (hn_le, mainAmount_nonneg) |
| L14 | 138 | let err | `4·loss + 2·indexPerDim` |
| L15 | 139–141 | have h_both (simp; linarith) | `n·(m·totalRemainder) ≤ targetDim·err` |
| L16 | 143–147 | have h_half (blok) | `targetDim ≤ 2n` |
| L16a | 144 | have h_share | `4/b² ≤ 1/2` |
| L16b | 145 | calc 1 | `targetDim = (1−1/2)·targetDim·2` |
| L16c | 146 | calc 2 | `≤ (1−4/b²)·targetDim·2` |
| L16d | 147 | calc 3 | `≤ 2n` (h_many) |
| L17 | 148–149 | have hn_pos | `0 < n` |
| L18 | 151 | have h_err | `|2·err| ≤ f·a·logB⁵` (le_of_hasLogBound) |
| L19 | 152 | refine le_of_mul_le_mul_left _ hn_pos | hedefi `n·(m·R) ≤ n·(f·a·logB⁵)`'e çevirir |
| L20a | 153 | calc 1 | `n·m·R ≤ targetDim·|err|` |
| L20b | 154 | calc 2 | `≤ 2n·|err|` |
| L20c | 155 | calc 3 | `= n·|2err|` |
| L20d | 156 | calc 4 | `≤ n·f·a·logB⁵` |

## Çağrılan lemmaların Lean önermeleri
- enough_forms: L1'deki konjunksiyon (ShortAndEnough.lean:448).
- span_short_integralRamified_eq_top: short kümesi (logNormSq açık yazılmış) ℂ-span'i ⊤ (ShortAndEnough.lean:254).
- indexLe_normalizedPoincare t hy: `IndexLe y (#t·finrank ramifiedSourceForms·(2·errorUnit))` (ShortAndEnough.lean:373).
- integral_forms_long: lin. bağımsız y, `(1−4/b²)·targetDim ≤ n`, IndexLe y δ, CovolumeLe y c ⇒ `targetDim·(mainAmount − 3·f·a·logB⁴) ≤ c + 2δ` (LongForms.lean:214).
- covolumeLe_of_normSqAt_le: ∀ i σ, normSq ≤ exp h ⇒ CovolumeLe z (n·h) (TwistedLattice.lean:317).
- normSqAt_targetLattice: kafes normSq = Θ₁ normSq (IntegralTargetForms.lean:102).
- mainAmount_nonneg: 0 ≤ mainAmount (PrimeSums.lean:295).
- le_of_hasLogBound: genel F ≤ G büyüklük karşılaştırması (Magnitudes.lean:405).
- HasLogBound.pos, exists_fun_fin_finrank_span_eq, LinearIndependent.fintype_card_le_finrank: yardımcı.
