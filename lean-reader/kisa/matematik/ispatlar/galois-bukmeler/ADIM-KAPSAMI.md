---
layout: evidence
title: "FitTwistsExist.lean — çeviri adım kapsamı"
lang: tr
---

# FitTwistsExist.lean — çeviri adım kapsamı

Referans: LEAN-ADIMLARI.md (102 adım, çeviriye bakılmadan çıkarıldı). Değerlendirilen: ISPAT-METNI.md.
K = doğru karşılık, Ks = eksik/gevşek, Y = yok, H = yanlış.

## 1. Adım tablosu

| Lemma | Lean adımları | Çeviri karşılığı | Not |
|---|---|---|---|
| L1 clearsProjection | 1.1 K, 1.2 K, 1.3 K, 1.4 K, 1.5 K, 1.6 K | adım 1-4 (1.3-1.5 adım 3'te birleşik) | |
| L2 | 2.1-2.4 K | 1-4 | |
| L3 | 3.1-3.3 K | 1-3 | |
| L4 | 4.1-4.5 K | 1-5 | |
| L5 | 5.1-5.5 K | 1-5 | |
| L6 | 6.1-6.4 K | 1-4 | |
| L7 | 7.1-7.5 K | 1-5 | |
| L8 | 8.1-8.4 K | 1-4 | |
| L9 | 9.1 K, 9.2 K, 9.3 Ks, 9.4 K, 9.5 K | 1-5 | 9.3: denominatorError formülü c'den geri kurulmuş, kaynakta (bu dosyada) yok; çeviri bunu kendisi söylüyor |
| L10 | 10.1-10.4 K | 1-4 | |
| L11 | 11.1-11.3 K | 1-3 | beş toplamlık ayrışma calc satırında açıkça yazılı |
| L12 | 12.1 K, 12.2 K, 12.3 Ks, 12.4 K, 12.5 K | 1-4 (12.4-12.5 adım 4'te) | 12.3: nondeg/trace_conj hedefleri yalnız tahminle; labelled alanının ?_ olarak bırakıldığı belirtilmemiş |
| L13 | 13.1-13.7 K | 1-7 | |
| L14 | 14.1-14.8 K | 1-8 | |
| L15 | 15.1-15.7 K | 1-7 | |
| L16 | 16.1-16.5 K | 1-5 | |
| L17 | 17.1-17.4 K | 1-4 | |
| L18 | 18.1-18.13 K, 18.14 Ks | 1-14 | 18.14: Ξ, Ξ' ve h_free'nin rolü açıklanmamış; hedef "yazmıyor" denip geçilmiş |
| L19 | 19.1-19.4 K | 1-6 (19.4 üç alana bölünmüş) | |

**Toplam: K = 99, Ks = 3, Y = 0, H = 0** (102 adım).

Ek gözlem (adım dışı): L14 "Fikir" paragrafı "özsistemler sonlu" der; sonluluk L14'te değil L18.2'de (`finite_setOf_inf_eigenPart_ne_bot`) kurulur. Başlıktaki "535 satır" dosyanın son içerik satırıyla uyumlu.

## 2. [tahmin] değerlendirmesi (13 adet)

| Yer | Tahmin | Lean'deki gerçek ara hedef | Sonuç |
|---|---|---|---|
| L1 adım 3 | gcongr: r·β ≤ r·β' (β≤β', r,dim ≥0) | rw card_rowIndex sonrası gcongr, hββ' kullanılır | uyuşuyor |
| L5 adım 4 | push_cast tanımları açar, v_l((2b)!Π^H)=v_l(N) | push_cast [defectBound, crystallineLoss, N, hCube]; ring | uyuşuyor |
| L5 adım 5 | gcongr iki alt hedef: Lemma 2 (M≤M, N≤…) | exacts [… le_rfl, … hN] | uyuşuyor |
| L9 adım 3 | denominatorError = t·v_l(odd) + c·v_l(G) | calc satırı tam bu eşitlik; tanım dışarıda | kısmen (eşitlik kaynakta yazılı, açılım formülü doğrulanamaz) |
| L11 adım 1 | clearingBound açılımı | calc satırı beş toplamı açıkça yazıyor | uyuşuyor (aslında [kaynak] sayılabilirdi) |
| L12 nondeg | 1×1 birim matris izi 1 ≠ 0 tipi | simp [IsTraceNondeg, Matrix.trace, ← ext_iff] | kısmen (IsTraceNondeg önermesi görülmedi) |
| L12 trace_conj | 1'in eşlenik-öz-dualliği | `by simp` | anlaşılamıyor (hedef bu dosyadan çıkmıyor) |
| L13 adım 2 | iz yakınsaması by simp, sabit 1 | h_trace: Tendsto (ι(b x.place 1)) → (R g).trace, b=1, R=1 | uyuşuyor |
| L13 adım 7 | simpa only ile ağırlık eşleşmesi | hJ: IsMainSummandWeights … (J σ).map (u - ((card r - rankDiff)/2 - cmSign·weight)) | uyuşuyor |
| L14 adım 2 | 0 ∈ span | obtain rfl, simp | uyuşuyor |
| L17 adım 4 | convert, DecidableEq eşitlikleri | yorum satırı 463 aynısını söyler | uyuşuyor |
| L18 adım 12 | positivity: v_ℓ·log ℓ ≥ 0 | le_add_of_nonneg_right (by positivity) | uyuşuyor |
| L18 adım 14 | HasDenominatorsLe ikinci alanı yazmıyor | norm_inner_starProjection_le _ h_free hΞ hΞ' | anlaşılamıyor |

Özet: 9 uyuşuyor, 2 kısmen, 0 uyuşmuyor, 2 anlaşılamıyor.

## 3. Dış lemma tablosu

| Lemma | Çevirinin karşılığı | Sonuç |
|---|---|---|
| D.le_of_hasLogBound | F ≤ G (büyüklük hiyerarşisi) | uyuşuyor (Magnitudes:405) |
| D.nat_le_of_hasLogBound | aynısı, ℕ | uyuşuyor |
| denominatorLe_clearingBound | ϑ yardımcı, Z ⊆ span(lift-üreteçleri) ⇒ DenominatorLe(clearingBound·log ℓ) | uyuşuyor |
| exists_mFoldTwist_hasDivisibleSelmerLengthLe | aux + Selmer ≤ e + oran değerlemesi ≤ e | uyuşuyor |
| norm_inv_le_exp_of_ellVal_le | v_ℓ(ιx) ≤ c ⇒ ‖ι x⁻¹‖ ≤ exp(c log ℓ) | uyuşuyor |
| exists_isMainSummand_of_isRepOfType | tip koşullu, izleri b'ye yakınsayan, ağırlıkları uygun R ⇒ ana toplanan | küçük fark (IsLiftSetting O c 1 hipotezi ve yakınsamanın yönü — Frobenius değerleri iz'e — belirtilmemiş) |
| exists_isMainSummand_descentPair | W_m özsistemi ⇒ bükümsüz çiftte ana toplanan | uyuşuyor |
| D.range_goodLift_le | iyi öz-formların tek liftlerini içeren her alt uzayı kapsar | küçük fark (c ∈ goodTupleFamilies ve tupleIdem imgesinde olma koşulu atlanmış) |
| localConditions_char_of_finite_image_inertia | sonlu eylemsizlik imgeli karakterin yerel koşulları | bulunamadı (grep yapılmadı; kullanım biçimiyle tutarlı) |
| isMainSummandWeights_mainPair vb. (7'li grup) | toplu, "olgular" | bulunamadı (tek tek önerme verilmemiş) |
| goodForms_inf_eigenPart_eq_bot_of_eq_bot | W_m'de yoksa W_j'de yok | uyuşuyor (genel V, V' için) |
| finite_setOf_inf_eigenPart_ne_bot | özsistemler sonlu | uyuşuyor (kullanımdan) |
| oddClassBound_le vb. (8'li grup) | "sayısal sınırlar ve yapısal olgular" | bulunamadı (önerme düzeyinde karşılık yok) |
| IsNegligible.sum_mul_log_le, HeightLe.of_le, norm_inner_starProjection_le | "tanım açıcılar / sınır aktarımları" | bulunamadı (önerme yok) |
| Mathlib grubu | "standart" | bulunamadı (önerme yok; adlar doğru) |

Özet: 8 uyuşuyor, 2 küçük fark, 0 uyuşmuyor, 5 satır/grup bulunamadı (önerme verilmemiş).

## 4. "Galois/Selmer tarafının özeti" iddiaları

| İddia | Sonuç | Gerekçe |
|---|---|---|
| Ana toplananlar: her j ve W_m iyi özsistemi için rank r, her ana çift için rank 1 (aşikâr karakterden) | doğru | L18.3-18.5, L13 (T = 1) |
| Bunlar sonlu çoktur ve bükümden bağımsızdır (Lemma 14) | kısmen | bağımsızlık: TameChar.one çifti, L14; sonluluk L18.2'de, L14'te değil |
| Twisting teoremi (Mazur–Rubin tipi) tek τ verir; ilk m kuvvetiyle bükülen her temsilin bölünebilir katsayılı kristal Selmer grubu ≤ e | kısmen | büküm ϑ⁻¹ ile (invAvatar); "Mazur–Rubin tipi" yalnız literatür notu |
| L-değer oranları ℓ'de en çok e kadar bölünür | doğru | ellVal(ι ratio) ≤ e (TwistingTheorem:383), L15.7 |
| Ribet–Wiles–Prasanna–Klosin: kısa Selmer ⇒ paydalar clearingBound ile sınırlı | doğrulanamaz | bu dosyada yalnız denominatorLe_clearingBound çağrısı; mekanizma DenominatorBound.lean içinde |
| Yerel kayıplar ve hata terimleri ihmal edilebilir ya da bütçe içinde | doğru | L7-L11 (localDefect ihmal edilebilir değil, bütçeye girer) |
| Bu düzenli büküm ailesini verir | doğru | L19 |

Özet: 4 doğru, 2 kısmen, 0 yanlış, 1 doğrulanamaz.
