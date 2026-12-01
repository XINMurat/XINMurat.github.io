---
layout: evidence
title: "star_inequality — adım kapsamı (Lean ↔ ISPAT-METNI.md)"
lang: tr
---

# star_inequality — adım kapsamı (Lean ↔ ISPAT-METNI.md)

Lean adım listesi: LEAN-ADIMLARI.md. Çeviri adım no'ları ISPAT-METNI.md §2'den.

## Adım tablosu

| Lean | Satır | Çeviri | Not | Durum |
|---|---|---|---|---|
| L1 | 91–94 | 1 | enough_forms dört bileşeni birebir | K |
| L2 | 95 | 2 | loss | K |
| L3 | 96 | 2 | logNormSq | K |
| L4 | 97 | 2 | indexPerDim | K |
| L5 | 98–100 | 2 | short: Lean `∀ g : D.chosenGL`; çeviride "∀ g ∈ GL" — seçili GL alt kümesi yerine tüm GL gibi okunuyor | Ks |
| L6 | 101 | 3 | | K |
| L7 | 104–106 | 4 | | K |
| L7a | 107 | 5 | | K |
| L7b | 108–109 | 6 | | K |
| L7c | 110 | 7 | | K |
| L7d | 111 | 8 | | K |
| L7e | 112 | 9 | | K |
| L8 | 113 | 10 | | K |
| L9 | 115 | 11 | | K |
| L9a | 116 | 11 | Hadamard indirgemesi | K |
| L9b | 117 | 11 | | K |
| L9c | 118 | 11 | | K |
| L9d | 119 | 11 | | K |
| L10 | 121 | 12 | | K |
| L10a | 122 | 13 | | K |
| L10b | 123–125 | 14 | | K |
| L10c | 126 | 15 | | K |
| L10d | 127–128 | 16 | | K |
| L10e | 129 | 17 | | K |
| L11 | 132–134 | 18 | | K |
| L12 | 135 | 19 | | K |
| L13 | 136–137 | 20 | | K |
| L14 | 138 | 21 | | K |
| L15 | 139–141 | 22 | doğrusal birleşim doğru | K |
| L16 | 143 | 23 | | K |
| L16a | 144 | 24 | | K |
| L16b | 145 | 25 | | K |
| L16c | 146 | 26 | | K |
| L16d | 147 | 27 | | K |
| L17 | 148–149 | 28 | | K |
| L18 | 151 | 29 | | K |
| L19 | 152 | 30 | | K |
| L20a | 153 | 31 | | K |
| L20b | 154 | 32 | | K |
| L20c | 155 | 33 | | K |
| L20d | 156 | 34 | | K |

## Özet

41 Lean adımı: **K 40, Ks 1, Y 0, H 0.** Tek gevşeklik L5'te kısalık kümesinin niceleyicisi (`chosenGL` yerine "GL"). Çeviride Lean'de olmayan adım yok.

## Tahmin tablosu

| Çeviri adımı | Tahmin | Lean ara hedefi | Değerlendirme |
|---|---|---|---|
| 10 | `#Fin n = n`, `finrank hedef = dim` simp ile | `simpa using h_indep.fintype_card_le_finrank` → `(n:ℝ) ≤ targetDim` | uyuşuyor (hedef doğru; simp'in tam lemma kümesi kaynakta görünmüyor) |
| 16 | `2u ≥ 0` yan koşulu adım 13'ten | `grw [ht_card]`; bağlamda `h_errorUnit_nonneg` var | uyuşuyor |
| 22 | 1·h_long + 1·h_main doğrusal birleşimi | `linarith [h_long, h_main]` → `n·m·R ≤ targetDim·(4loss+2indexPerDim)` | uyuşuyor (cebir kontrol edildi: n·mR ≤ nM+n·loss−dimM+3dim·loss+2dim·I, h_main ile 4dim·loss+2dim·I) |
| 26 | `dim·2 ≥ 0` yan koşulunun kapanışı | `grw [h_share]`, yan koşul otomatik (positivity) | kısmen (tahmin yalnız yan koşulun varlığını söylüyor, kapanış mekanizmasını değil) |

## Lemma tablosu

| Lemma | Lean önermesi | Çeviri karşılığı | Değerlendirme |
|---|---|---|---|
| enough_forms | `0<targetDim ∧ ∃ t, #t·finrank src ≤ 5·targetDim·log(1+2b²) ∧ (1−4/b²)·targetDim ≤ finrank ⨆ range` | aynı | uyuşuyor |
| span_short_integralRamified_eq_top | `span {φ ∈ integralRamified | ∀ s σ, ‖Θ₁(nP s φ)‖²_σ ≤ exp(M − mR + faL⁴)} = ⊤` | "kare normu ≤ exp(...) olan tam formlar kaynağı gerer"; `∀ s ∈ chosenGL, ∀ σ` niceleyicisi listede yazılmamış | küçük fark |
| indexLe_normalizedPoincare | hy ⇒ `IndexLe y (#t·finrank src·(2·errorUnit))` | aynı | uyuşuyor |
| covolumeLe_of_normSqAt_le | `∀ i σ, normSq ≤ exp h` ⇒ `CovolumeLe z (n·h)` | aynı | uyuşuyor |
| normSqAt_targetLattice | `targetLattice.normSqAt y σ = (Θ 1 y).normSqAt σ` | aynı | uyuşuyor |
| integral_forms_long | lin.bağ., `(1−4/b²)dim ≤ n`, IndexLe δ, CovolumeLe c ⇒ `dim(M − 3faL⁴) ≤ c + 2δ` | aynı | uyuşuyor |
| mainAmount_nonneg | `0 ≤ mainAmount` | `M ≥ 0` | uyuşuyor |
| exists_fun_fin_finrank_span_eq (Mathlib) | kümeden finrank(span) uzunlukta lin.bağ. aile (üyelik dahil) | aynı | uyuşuyor |
| HasLogBound.pos / le_of_hasLogBound | genel otomasyon: `0 < F` / `F ≤ G` (ölçek varsayımı altında) | "pozitiflik ve büyüklük karşılaştırmaları" | uyuşuyor (genel düzeyde; çeviri bunu §4'te açıkça belirtiyor) |
