---
layout: evidence
title: "Adım kapsamı — v2/ISPAT-METNI.md (FitTwistsExist.lean)"
lang: tr
---

# Adım kapsamı — v2/ISPAT-METNI.md (FitTwistsExist.lean)

Referans: `LEAN-ADIMLARI.md` (19 lemma, 102 adım). Kaynak denetimi: `grh/src/New/Congruences/FitTwistsExist.lean` (535 satır; `wc -l`), tanımlar `TraceRelations.lean`, `LocalLoss/Basic.lean`, `SelmerHypotheses.lean`, `Twist/FitTwists.lean`; dış lemmalar ad + dosya:satır grep'iyle.

## 1. Adım kapsamı (K / Ks / Y / H)

Çeviri her lemmayı daha ince böler (122 adım); aşağıda her referans adımın çevirideki karşılığı.

| Lemma | Adımlar | Sonuç | Not |
|---|---|---|---|
| L1 | 1.1–1.6 | K×6 | çeviri 1–6 birebir |
| L2 | 2.1–2.4 | K×4 | |
| L3 | 3.1–3.3 | K×3 | |
| L4 | 4.1–4.5 | K×5 | |
| L5 | 5.1–5.5 | K×5 | 5.4 çeviride 4–8'e bölünmüş |
| L6 | 6.1–6.4 | K×4 | 6.1 çeviride 1–3 |
| L7 | 7.1–7.5 | K×5 | |
| L8 | 8.1–8.4 | K×4 | |
| L9 | 9.1, 9.2, 9.4, 9.5 K; 9.3 **Ks** | K×4, Ks×1 | 9.3: ayrışma doğru, ama dayandığı `denominatorError_eq_natCast` "bulunamadı" deniyor; lemma `TraceRelations.lean:113`'te var |
| L10 | 10.1–10.4 | K×4 | |
| L11 | 11.1–11.3 | K×3 | 11.1 beş toplam doğru |
| L12 | 12.1–12.5 | K×5 | 12.3 çeviride 4–7; 12.4–12.5 adım 8 |
| L13 | 13.1–13.7 | K×7 | |
| L14 | 14.1–14.8 | K×8 | |
| L15 | 15.1–15.7 | K×7 | |
| L16 | 16.1–16.5 | K×5 | |
| L17 | 17.1–17.4 | K×4 | |
| L18 | 18.1–18.14 | K×14 | |
| L19 | 19.1–19.4 | K×4 | 19.4 çeviride 4–6 |

**Toplam: K 101, Ks 1, Y 0, H 0.**

## 2. [tahmin] etiketleri (çevirinin kendi sayımı 33)

| Yer | Değerlendirme |
|---|---|
| L1 a4 (`rw card_rowIndex` sonrası hedef) | uyuşuyor |
| L1 a5 (gcongr → β ≤ β') | uyuşuyor |
| L4 a3 omega iç adımı, a5 positivity yan hedefi | uyuşuyor (×2) |
| L5 a5 (rw sonrası tek toplam), a7 (push_cast), a8 (ring) | uyuşuyor (×3) |
| L5 a9 (gcongr yan hedefleri = L2 iki kullanımı, `exacts`) | uyuşuyor |
| L6 a2 (push_cast), a3 (le_of_hasLogBound, örnekler belirsiz) | uyuşuyor / anlaşılamıyor (örnek seçimi kaynakta yok) |
| L9 a4 (rw sonrası toplam), a7 (push_cast c, ring) | uyuşuyor (×2) |
| L9 a6 (denominatorError doğal sayı dökümü) | uyuşuyor (içerik doğru; lemma aslında bulunur) |
| L11 a2, a5 | uyuşuyor (×2) |
| L11 a4 (`coe_toNNReal_eq_toReal`) | kısmen — "sonluluk gerekir" ile "her durumda" kendi içinde çelişkili; lemma koşulsuz |
| L12 a2 (simpa, μ=1) | uyuşuyor |
| L12 a5 nondeg, a6 trace_conj, a8 labelled | kısmen (×2), anlaşılamıyor (×1: labelled hedefi tam verilmemiş) |
| L13 a3 (iz koşulu `by simp`) | kısmen |
| L13 a8 (simpa sonrası ağırlık hedefi) | uyuşuyor |
| L14 a2 (y=0), a8 (typeProjection = groupAlgAction(tupleIdem)) | uyuşuyor / kısmen |
| L17 a4 (convert, DecidableEq) | uyuşuyor (kaynak yorumu s. 463 ile) |
| L18 a8 (h_coprime), a14 (chosenLevel eşleşmesi) | uyuşuyor / kısmen |
| Diğer satır içi "[tahmin] sayılmadı" notları | uyuşuyor |

Özet (çevirinin 33 etiketi üzerinden): **uyuşuyor 25, kısmen 6, uyuşmuyor 0, anlaşılamıyor 2.**

## 3. Dış lemma tablosu (32 satır)

Ad ve dosya:satır her proje lemması için grep ile doğrulandı; önerme içerikleri başlık/görünen satırlarla tutarlı.

| Satır | Sonuç |
|---|---|
| card_rowIndex, k_add_t_add_one_le_halfGap, le_of_hasLogBound, nat_le_of_hasLogBound, oddClassBound_le, log_classNumber_le, card_stdClasses_le_exp, principalLevel_le_chosenLevel, localConditions_char_of_finite_image_inertia, isGoodAt_iff, exists_isMainSummand_of_isRepOfType, isLiftSetting_mainPair, isMainSummandWeights_mainPair, range_goodLift_le, goodForms_inf_eigenPart_eq_bot_of_eq_bot, hasLiftHeckePolynomial_singleLift, isLiftSetting_descentPair, range_tupleIdem_le, exists_mFoldTwist_hasDivisibleSelmerLengthLe, norm_inv_le_exp_of_ellVal_le, denominatorLe_clearingBound, toAutChar_one_and_toTwist_one_and_Q_one, hasLiftHeckePolynomial_trivialLift, trivialLift_mem_range_typeProjection, finite_setOf_inf_eigenPart_ne_bot, exists_isMainSummand_descentPair, coprime_prod_q_of_isAuxiliary, classAut_eq_bot_of_le_chosenLevel, norm_inner_starProjection_le, HeightLe.of_le (Heights.lean:125) | uyuşuyor (30) |
| denominatorError_eq_natCast | **uyuşmuyor** — çeviri "bulunamadı" diyor; `New/Congruences/FirstOrder/TraceRelations.lean:113`'te var: `denominatorError D ℓ = ((t·v(ocb) + 8ft·v(G) + 2v(G) + ((4t+1)h²²+h)v(G) : ℕ) : ℝ≥0∞)` (`simp`). Tahmin edilen içerik doğru. |
| Mathlib toplu satırı | bulunamadı (depoda Mathlib yok; standart önermeler makul) |

**Uyuşuyor 30, küçük fark 0, uyuşmuyor 1, bulunamadı 1.**

## 4. Bütünsel özet iddiaları

| # | İddia | Sonuç |
|---|---|---|
| 1 | Ana toplananlar: rank-r `exists_isMainSummand_descentPair`, rank-1 L12+L13 | doğru |
| 2 | Özsistemler sonlu ve bükmeden bağımsız (W_m) | doğru |
| 3 | Tek bükme τ hepsine birden; dosya aileleri A⊕B'de birleştirir, değerlemeyi norma çevirir | doğru |
| 4 | Selmer → payda `denominatorLe_clearingBound`'da; dosya IsLiftGenerator alanlarını doldurur | doğru |
| 5 | HasDenominatorsLe: lift kısmı L1, doğru kısmı norm_inner_starProjection_le, #StdClasses kaybı | doğru |
| 6 | L7–L11 analitik iş; "hepsi tek araç L2'ye ve ölçek varsayımlarına dayanır" | kısmen — L8 ayrıca L3'ü, L10 `card_stdClasses_le_exp`/`log_le_iff_le_exp`'i, L5 L4'ü kullanır |
| 7 | exists_isRegularFamily: coprime, yükseklik ≤ x₁, paydalar bütçede | doğru |
| — | Sayım "122 adım" / "535 satır" | doğru (çevirinin kendi bölmesi; dosya 535 satır) |

**Doğru 7, kısmen 1, yanlış 0, doğrulanamaz 0.**

## 5. Tanım formülleri

| Tanım | Lean | Sonuç |
|---|---|---|
| crystallineLoss | `v_l((2b)!·(∏_{Ioc(b−30h³, b+30h³)} k)^{h³})` (LocalLoss/Basic.lean:118) | doğru |
| defectBound | `10⁶(m/k·(natB·v_l(M) + crystallineLoss))` | doğru |
| localDefectBound | `4f·defectBound` (TraceRelations:99) | doğru |
| twistError | `(4f+3)r·v_ℓ(G) + (1/2)^ℓ` (SelmerHypotheses:307) | doğru |
| denominatorError | `t v(ocb) + 8ft v(G) + 2v(G) + ((4t+1)h²²+h)v(G)`, tip ℝ≥0∞ (TraceRelations:106) | doğru (tip belirtilmemiş) |
| clearingBound | `localDefect + (1+2t)twistError + denominatorError.toNNReal + v_ℓ(G)` (TraceRelations:128) | doğru (`toNNReal` atlanmış, sonlu olduğundan zararsız) |
| oddClassBound sınırı | `oddClassBound_le` (TraceRelations:82) | doğru |
| IsNegligible | `e ≥ 0` ve `Σ e l log l ≤ x^C` (FitTwists.lean başlık) | doğru |
| denominatorBudget | `errorUnit / (m·k)` (FitTwists.lean:153) | doğru |

**Doğru 9, kısmen 0, yanlış 0.**
