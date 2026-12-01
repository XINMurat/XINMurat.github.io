---
layout: evidence
title: "Teorem C — adım kapsamı (LongForms.lean ↔ ISPAT-METNI.md)"
lang: tr
---

# Teorem C — adım kapsamı (LongForms.lean ↔ ISPAT-METNI.md)

Ölçek: K doğru karşılık · Ks eksik/gevşek · Y yok · H yanlış. Adım kimlikleri LEAN-ADIMLARI.md'deki gibidir.

## L1 `exists_span_isAuxiliaryForm_eq_top` (59–101)
| Lean | Satır | Çeviri adımı | Not |
|---|---|---|---|
| A1 obtain scalar,h_modulus,h_span | 69 | 1 | K |
| A2 set F | 70 | 2 | K |
| A3 hF | 71–73 | 3 | K |
| A4 hF_one | 74–77 | 4 | K |
| A5 hF_nonneg | 78–81 | 5 | K |
| A6 obtain e,he | 82–84 | 6 | K |
| A7 hγ_norm | 85–87 | 7 | K |
| A8 refine tanıklar | 88–90 | 8 | K |
| A9 h_onto | 92–93 | 9 | K |
| A10 rw at h_onto | 94 | 10 | K |
| A11 eq_top_mono/span_mono | 95 | 11 | K |
| A12 rintro | 96 | 12 | K |
| A13 h_exponent_le | 97–98 | 13 | K |
| A14 refine ikiye ayırma | 99 | 14 | K |
| A15 integrallik | 100 | 15 | K |
| A16 norm sınırı | 101 | 16 | K |

## L2 `HasSmallRatios.heightLe_inv_rpow_mul_prod_turnRatio` (108–115)
| B1 refine genel lemma .mono (by simp) | 113–114 | 1, 2 | K |
| B2 rw prod_product | 115 | 3 | K |

## L3 `mul_completion_cost_le` (120–131)
| C1 hb | 124 | 1 | K |
| C2 h_dim | 125 | 2 | K |
| C3 h_few | 126 | 3 | K |
| C4 h_cost | 127 | 4 | K |
| C5 calc 1 | 129 | 5 | K |
| C6 calc 2 | 130 | 6 | K |
| C7 calc 3 | 131 | 7 | K |

## L4 `exists_hasSmallRatios_heightLe_liftDeterminant_div` (139–151)
| D1 obtain regular family | 144 | 1 | K |
| D2 refine toHasSmallRatios | 145 | 2 | K |
| D3 hk | 146 | 3 | K |
| D4 h_budget | 147–149 | 4 | K |
| D5 rw ← h_budget, ← mul_sub | 150 | 5 | K |
| D6 exact | 151 | 6 | K |

## L5 `exists_chainDeterminant_one_div_eq` (162–172)
| E1 obtain | 168 | 1 | K |
| E2 refine | 169 | 2 | K |
| E3 obtain h_ratio | 170 | 3 | K |
| E4 rw zinciri | 171 | 4 | K |
| E5 simp inv_div | 172 | 5 | K |

## L6 `heightLe_chainDeterminant_one_div` (180–204)
| F1 obtain | 187 | 1 | K |
| F2 let scalar | 188–189 | 2 | K |
| F3 h_scalar (+h_cost) | 192–194 | 3, 4 | K |
| F4 h_lifts (+hm, prod, rw, field_simp) | 196–202 | 5, 6, 7, 8 | K |
| F5 pow·mul·mono (ring) | 203 | 9, 10 | K |
| F6 rw h_factor | 204 | 11 | K |

## L7 `integral_forms_long` (214–248)
| G1 obtain θ | 219 | 1 | K |
| G2 obtain e,γ | 220 | 2 | K (γ 1 = 1'in atıldığı belirtilmemiş; zararsız) |
| G3 extend basis | 221 | 3 | K |
| G4 hz_aux | 222 | 4 | K |
| G5 hz_int | 223–225 | 5 | K |
| G6 hz_short | 226–228 | 6 | K |
| G7 h_scalar (+h_cost, rw) | 230–234 | 7, 8, 9 | K |
| G8 h_volume | 235–238 | 10, 11 | K |
| G9 h_nonneg | 239–242 | 12, 13 | K |
| G10 h_completion | 243–244 | 14 | K |
| G11 h_b_le_error | 246–247 | 15 | K |
| G12 linarith | 248 | 16 | K |

## Özet
| Lemma | Adım | K | Ks | Y | H |
|---|---|---|---|---|---|
| L1 | 16 | 16 | 0 | 0 | 0 |
| L2 | 2 | 2 | 0 | 0 | 0 |
| L3 | 7 | 7 | 0 | 0 | 0 |
| L4 | 6 | 6 | 0 | 0 | 0 |
| L5 | 5 | 5 | 0 | 0 | 0 |
| L6 | 6 | 6 | 0 | 0 | 0 |
| L7 | 12 | 12 | 0 | 0 | 0 |
| **Toplam** | **49** | **49** | **0** | **0** | **0** |

Küçük gözlem: çeviri dosyayı "250 satır" diyor; dosya 251 satır (son boş satır dahil) — adım kapsamını etkilemez.

## Tahmin tablosu
| Çeviri | Tahmin | Lean'deki gerçek ara hedef | Değerlendirme |
|---|---|---|---|
| L1-9 | range(skaler·id) = ⊤ | `simp [range_smul, NeZero.ne, End.one_eq_id]`: goodProjTranslate 1 = sıfırdan farklı skaler • (1 = id) | uyuşuyor |
| L2-2 | #(range m × range m)·tx₁ = m·m·tx₁ | `le_of_eq (by simp)` card_product | uyuşuyor |
| L2-3 | ∏ çarpım kümesi = iç içe ∏ | `rw [prod_product]` | uyuşuyor |
| L4-5 | hedef d·k(logB·budget − dir) biçimine | `rw [← h_budget, ← mul_sub]` | uyuşuyor |
| L5-4 | Z(1)/Z(ϑ) = (s⁻¹)^d·∏(Z_j(ϑ)/Z_j(1))⁻¹ | `rw [← inv_div, h_ratio, mul_inv, inv_pow, ← prod_inv_distrib]` | uyuşuyor |
| L5-5 | (a/b)⁻¹ = b/a | `simp only [inv_div]` | uyuşuyor |
| L6-7 | ∑ sabit = m·d(…), mainAmount açılır | `rw [sum_const, Nat.card_Icc, add_tsub_cancel_right, nsmul_eq_mul, mainAmount]` | uyuşuyor |
| L6-8 | m·d(fa log⁴b/m − k dir) = d(fa log⁴b − m k dir) | `field_simp` (hm ile) | uyuşuyor |
| L6-9 | d·b + d(…) = d(b + …) | `(by ring)` | uyuşuyor |
| L6-11 | noktasal eşitlik h_factor ile | `rw [h_factor, Pi.mul_apply, Pi.pow_apply, Finset.prod_apply]` | uyuşuyor |
| L7-9 | ‖γ‖⁻² = ((Nm^{e/2}∏turnRatio)⁻¹)² | `rw [hγ_norm, Pi.pow_apply, inv_pow]` | uyuşuyor |
| L7-10 | vol = Z | `simp only [volume_targetLattice]` (vol ϑ = Z ϑ, rfl) | uyuşuyor |

Toplam 12 tahmin; hepsi uyuşuyor (12/12).

## Dış lemma tablosu
| Ad | Çeviri önermesi vs Lean | Değerlendirme |
|---|---|---|
| exists_span_short_lifts_eq_top | c: →ℂˣ, HasAbsUpToNormPower c (∏∏turnRatio), span{y ∈ principalForms Y₀ : (c ϑ/c 1)•lowerChainAtLevel ϑ y tamsal (l∤Nm); ∀σ,g weylNormSq ≤ exp(x^202 b²)} = ⊤ | uyuşuyor |
| HasAbsUpToNormPower.exists_norm_div_eq | aynı | uyuşuyor |
| isRamifiedRatio_turnRatio | i,j<m ⇒ ramifiye | uyuşuyor |
| goodProjTranslate_mem_integralForms | her s için; çeviri aynı | uyuşuyor |
| normSqAt_goodProjTranslate_le | aynı (exp(x^99 + B)) | uyuşuyor |
| HasSmallRatios.heightLe_inv_rpow_mul_prod | aynı (#s·t·x₁) | uyuşuyor |
| isRamifiedRatio_turnRatio_of_mem | aynı | uyuşuyor |
| exists_isRegularFamily | aynı | uyuşuyor |
| IsRegularFamily.toHasSmallRatios | grep'te bildirim bulunamadı (muhtemelen yapı alanı/uzantı) | doğrulanamadı |
| heightLe_liftDeterminant_ratio | aynı | uyuşuyor |
| exists_chainDeterminant_pos_and_div_chainDeterminant_one_eq | aynı | uyuşuyor |
| HasSmallRatios.heightLe_inv_rpow_mul_prod_quotientRatio | aynı (m·m·t·x₁) | uyuşuyor |
| HeightLe.mono/.mul/.pow/.prod | grep'te bulunamadı | doğrulanamadı |
| exists_extend_basis_of_span_eq_top | aynı (z i ∈ S, Sum.elim bağımsız, finrank = n+n') | uyuşuyor |
| normSqAt_targetLattice | eşitlik | uyuşuyor |
| volume_targetLattice | rfl | uyuşuyor |
| injective_lift_targetLattice | aynı | uyuşuyor |
| TwistedLattice.covolume_add_index_nonneg | aynı; çeviri `IsAllowed`'ı "izinli" olarak veriyor | uyuşuyor |
| le_of_hasLogBound, HasLogBound.pos | genel, içerik kontrol edilmedi | küçük fark (yalnız tür olarak verilmiş) |

Özet: 19 satır → 16 uyuşuyor, 1 küçük fark, 0 uyuşmuyor, 2 doğrulanamadı.
