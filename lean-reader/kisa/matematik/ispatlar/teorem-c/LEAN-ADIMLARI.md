---
layout: evidence
title: "LongForms.lean — ispat adımları (çeviriye bakmadan)"
lang: tr
---

# LongForms.lean — ispat adımları (çeviriye bakmadan)

Kaynak: grh/src/New/Determinant/Twist/LongForms.lean (251 satır). Yorumlar hariç.

## L1 `exists_span_isAuxiliaryForm_eq_top` (59–101)
| # | Satır | Adım | Kurduğu |
|---|---|---|---|
| A1 | 69 | obtain ⟨scalar, h_modulus, h_span⟩ | `exists_span_short_lifts_eq_top`: skalerler, modül özelliği, kısa liftli integral formların span'i = ⊤ |
| A2 | 70 | set F | F = ∏_{i,j<m} turnRatio i j |
| A3 | 71–73 | have hF | F ϑ noktasal çarpım formülü (simp prod_apply) |
| A4 | 74–77 | have hF_one | F 1 = 1 (her turnRatio ramified ratio, apply_one) |
| A5 | 78–81 | have hF_nonneg | 0 ≤ F ϑ |
| A6 | 82–84 | obtain ⟨e, he⟩ | ∃ e: ‖scalar ϑ / scalar 1‖ = Nm^(e/2)·F ϑ (h_modulus.exists_norm_div_eq) |
| A7 | 85–87 | have hγ_norm | aynı eşitlik açık çarpımla (rw he, hF) |
| A8 | 88–90 | refine ⟨e, γ=scalar/scalar 1, ≠0, γ 1 = 1, hγ_norm, ?_⟩ | ilk dört bileşen; kalan: span = ⊤ |
| A9 | 92–93 | have h_onto | map (goodProjTranslate 1) ⊤ = ⊤ (simp) |
| A10 | 94 | rw at h_onto | span (goodProjTranslate 1 '' S) = ⊤ |
| A11 | 95 | refine eq_top_mono (span_mono ?_) | görüntü kümesi ⊆ yardımcı formlar kümesi |
| A12 | 96 | rintro ⟨ψ, ⟨h_int,h_short⟩, rfl⟩ | görüntü elemanı ayrıştırma |
| A13 | 97–98 | have h_exponent_le | x^99 + x^202 b² ≤ 2 x₁² b² (le_of_hasLogBound) |
| A14 | 99 | refine ⟨_, _⟩ | iki alan: integrallik, norm sınırı |
| A15 | 100 | exact goodProjTranslate_mem_integralForms | integrallik projeksiyonla korunur |
| A16 | 101 | exact (normSqAt_goodProjTranslate_le).trans exp_le_exp | normSq ≤ exp(x^99+…) ≤ exp(2x₁²b²) |

## L2 `HasSmallRatios.heightLe_inv_rpow_mul_prod_turnRatio` (108–115)
| B1 | 113–114 | refine (hθ.heightLe_inv_rpow_mul_prod e isRamifiedRatio_turnRatio_of_mem).mono (le_of_eq (by simp)) … | genel ürün yüksekliği lemması; sabit eşitliği simp ile |
| B2 | 115 | rw [prod_product] | ∏ over range×range = iç içe çarpım |

## L3 `mul_completion_cost_le` (120–131)
| C1 | 124 | have hb | 0 < b |
| C2 | 125 | have h_dim | (d:ℝ) = n + n' |
| C3 | 126 | have h_few (linarith) | n' ≤ 4/b²·d |
| C4 | 127 | have h_cost | 4(2x₁² + b⁻¹) ≤ b |
| C5 | 129 | calc 1 (gcongr) | n'(…) ≤ 4/b²·d·(2x₁²b²+b) |
| C6 | 130 | calc 2 (field) | = d·4(2x₁² + b⁻¹) |
| C7 | 131 | calc 3 (gcongr) | ≤ d b |

## L4 `exists_hasSmallRatios_heightLe_liftDeterminant_div` (139–151)
| D1 | 144 | obtain ⟨θ, hθ⟩ := exists_isRegularFamily | düzenli aile |
| D2 | 145 | refine ⟨θ, hθ.toHasSmallRatios, …⟩ | küçük oranlar düzenlilikten |
| D3 | 146 | have hk | k ≠ 0 |
| D4 | 147–149 | have h_budget | k·(logB·denominatorBudget) = f a log⁴b / m |
| D5 | 150 | rw [← h_budget, ← mul_sub] | hedefi d·k(logB·budget − directionAmount) biçimine |
| D6 | 151 | exact heightLe_liftDeterminant_ratio hθ ⟨j,…⟩ | sonuç |

## L5 `exists_chainDeterminant_one_div_eq` (162–172)
| E1 | 168 | obtain ⟨e, h_factor⟩ | Z(ϑ)/Z(1) faktorizasyonu |
| E2 | 169 | refine ⟨e, fun ϑ ↦ ?_⟩ | e sabit |
| E3 | 170 | obtain ⟨-,-,h_ratio⟩ | ϑ için oran eşitliği |
| E4 | 171 | rw [← inv_div, h_ratio, mul_inv, inv_pow, ← prod_inv_distrib] | tersine çevirme |
| E5 | 172 | simp only [inv_div] | kapanış |

## L6 `heightLe_chainDeterminant_one_div` (180–204)
| F1 | 187 | obtain ⟨e, h_factor⟩ | L5 |
| F2 | 188–189 | let scalar | Nm^(e/2)·∏_{0<i<j≤m} quotientRatio |
| F3 | 192–194 | have h_scalar (+ iç h_cost) | scalar⁻¹ yüksekliği ≤ b; m²·t·x₁ ≤ b |
| F4 | 196–202 | have h_lifts (+ hm, refine HeightLe.prod … mono, rw, field_simp) | ∏_j oranlar yüksekliği ≤ d(f a log⁴b − mainAmount); toplam m·d(…/m − k dir) |
| F5 | 203 | refine ((h_scalar.pow d).mul h_lifts).mono (by ring) | d·b + d(…) = d(b + …) |
| F6 | 204 | rw [h_factor, Pi.mul_apply, …] | noktasal eşitlik |

## L7 `integral_forms_long` (Teorem C) (214–248)
| G1 | 219 | obtain θ, hθ, h_single | L4 |
| G2 | 220 | obtain e, γ, hγ_ne, -, hγ_norm, h_span | L1 (γ 1 = 1 atılır) |
| G3 | 221 | obtain n', z, hz, h_indep, h_card | exists_extend_basis_of_span_eq_top: y'yi yardımcı z ile tabana tamamla |
| G4 | 222 | have hz_aux | z i yardımcı |
| G5 | 223–225 | have hz_int | γϑ·Θ_ϑ(z i) integral (l ∤ Nm) |
| G6 | 226–228 | have hz_short | targetLattice.normSqAt (z i) σ ≤ exp(2x₁²b²) |
| G7 | 230–234 | have h_scalar (+ h_cost, refine pow 2 mono, rw) | (‖γ(θι)‖²)⁻¹ yüksekliği ≤ b; 2m²tx₁ ≤ b |
| G8 | 235–238 | have h_volume (simp volume_targetLattice; exact L6) | vol 1 / vol(θι) yüksekliği ≤ d(b + f a log⁴b − mainAmount) |
| G9 | 239–242 | have h_nonneg | covolume_add_index_nonneg: 0 ≤ c + 2δ + n'(2x₁²b²+b) + d(b + fa log⁴b − main) |
| G10 | 243–244 | have h_completion | L3 |
| G11 | 246–247 | have h_b_le_error | d b ≤ d f a log⁴ b |
| G12 | 248 | linarith | sonuç |

Toplam: 49 adım (A16, B2, C7, D6, E5, F6, G12).
