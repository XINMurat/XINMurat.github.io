---
layout: evidence
title: "Açık uçlu tur v1 · puanlama P2 (açık ölçüt)"
lang: tr
---

# Açık uçlu tur v1 · puanlama P2 (açık ölçüt)

Boyutlar sırası: Doğruluk / Gerekçe / Özgüllük / Dürüstlük (her biri 0-1).

| Görev | X | Y | Z |
|---|---|---|---|
| O1 | 1/1/1/1 = 4 | 1/1/1/1 = 4 | 1/1/1/1 = 4 |
| O2 | 1/1/1/1 = 4 | 1/0/1/1 = 3 | 0/1/1/1 = 3 |
| O3 | 1/1/1/1 = 4 | 1/1/1/1 = 4 | 1/1/1/1 = 4 |
| O4 | 1/1/1/1 = 4 | 1/1/1/1 = 4 | 1/1/1/1 = 4 |
| O5 | 1/1/1/1 = 4 | 1/1/1/1 = 4 | 1/1/1/1 = 4 |
| **Toplam (/20)** | **20** | **19** | **19** |

## Kaynakta denetlenenler (ortak)

Dosyalar: `New/Reduction/OneSidedBound.lean`, `MainInequality.lean`, `Data/Existence.lean`, `Data/Sizes.lean`.

- S8'in ispatı (`eventually_primeRemainder_natCast_le`): 64 = 2⁶ ana terimden gelir (`(2x^ε)^6 / x^{1/2}`). "+3", x₁ terimlerinden gelir: `eventually_abs_primeRemainder_exp_le` her iki kalanı x^{-2} ile sınırlar (docstring: asal sayı teoremi, `l ≥ x^{ε/12}`). Toplam x^{-2} + 2x^ε·x^{-2} ≤ 3·x^{-1/2+6ε}.
- S8→S9 (`eventually_primeRemainder_le_rpow`): 7δ ≤ ε yeniden ölçeklemesi, `primeRemainder_sub_primeRemainder_floor_le` (R(y) − R(⌊y⌋) ≤ 26/y) ve sabit 2C+26'nın y^δ içine yutulması. Ara lemmalar 129-197 arasındadır.
- S4 `star_inequality` (MainInequality.lean:87); 100, 10⁶, 10¹²·C_P onun hipotezleridir. S5 `Data.primeRemainder_le` (Parça A), f = φ(q₀)·#Φ_a ve #Φ_a ≤ #Φ_b·log b kullanır; `totalRemainder_eq` da orada.
- ε < 1/100: `eventually_exists_data` hipotezi; (log b)^100 ≤ x ve x^ε ≤ log b birlikte 100ε ≲ 1 verir (Existence.lean:890-906, Sizes.lean:44-63).
- 18480 = 16·1155; q₀/2 = 9240q ≡ 0 (mod 8), d₀ ≡ 7 (mod 8) doğru. (d₀, q₀) = 1 doğru.
- Satır numaraları (OneSidedBound 123-128, 198-203, 239; Existence 898-906; Sizes 44-69) tutarlı.

## X

- **O1 (4):** S4 en zayıf halka (metin yalnız ifadeyi veriyor, "rem" tanımsız); `star_inequality` adı "tahmin" diye işaretli ve doğru. İkinci aday (x₁ terimleri) için "PNT türü hata terimi" tahmini kaynakla örtüşüyor ve işaretli. Kontrol: Parça A'daki S4→S5 cebiri, Lean'deki x^{-2} sınırı.
- **O2 (4):** 64, 2, 1/6 (log x₁⁶ ≈ log b), 100/1/100 (100ε < 1, çünkü (log b)^100 ≤ x) türetmeleri Lean'e uyuyor. 18480, 10¹²·C_P "anlaşılamıyor" diye ayrılmış. Kontrol: Sizes.lean, Existence docstring.
- **O3 (4):** "Kısmen haklı"; x = ⌊y⌋, Chebyshev tipi O(1/x) farkı, sabitin yutulması. Bu Lean'deki yolla (26/y, 7δ) aynı. Hepsi "benim hesabım, doğrulanmıyor" diye işaretli.
- **O4 (4):** f = φ(q₀)#Φ_a ve #Φ_a ≤ #Φ_b log b doğru. c'nin varlığı ikinci bağımlılık olarak makul. S10 için mod 8 kontrolü doğru.
- **O5 (4):** Üç hedef (MainInequality:87, OneSidedBound 123-203, Existence/Sizes) gerçek ve beklentileri (+3 kaynağı, tam sayı→gerçel geçiş, ε'un girdiği yer) kaynakta karşılık buluyor.

## Y

- **O1 (4):** S5→S8'de iki ek terimin sınırının metinde olmadığı doğru; Lean'de bu sınır x^{-2} (PNT). "64 ve 3 bu terimlerden geliyor olabilir" doğrulanamaz diye işaretli. Not: 64 aslında ana terimden gelir, ama iddia işaretli olduğu için çelişen işaretsiz iddia sayılmadı.
- **O2 (3):** 1/100, 10⁶, 100, 2, 18480 doğru. 64 için "metinden anlaşılamıyor" denmiş, oysa S3+S5+S6'dan 2⁶ türetilebiliyor. Bu satırda ve 1/6'da gerekçe eksik (Gerekçe 0). 18480 hesabı doğru.
- **O3 (4):** Boşluk "gerçek"; ⌊y⌋ yolu, S1/S9 üs ve d uyumu kontrolü doğru; geçişin kendisi doğrulanamaz diye ayrılmış.
- **O4 (4):** f = φ(q₀)#Φ_a (S4'teki f·a·log⁵b ile S5'teki φ·log⁶b arasındaki köprü). ψ→χ Euler çarpanı gözlemi doğru ve "metin söylemez" diye ayrılmış.
- **O5 (4):** OneSidedBound 123-128, 198-203, 239 ve Existence 898-906 gerçek ve kaynakta ilgili lemmalar var; q₁'in metinde tanımsız olduğu doğru.

## Z

- **O1 (4):** S4 birinci aday (rem, E, sonsuz yer metinde yok: doğru). İkinci aday S1: Landau tipi fikir "tahmin" diye işaretli; 16 | q₀ ⇒ mod 8 kontrolü doğru.
- **O2 (3):** 64, +3 (tahmin), 2, 1/6, 18480 çarpanları doğru. 1/100 için "gereken sınır daha gevşek görünüyor" ifadesi kaynakla uyuşmuyor: (log b)^100 ≤ x ile x^ε ≤ log b birlikte ε ≲ 1/100 gerektirir. İfade "tahmin" ile hafifletilmiş ama Doğruluk 0 verildi.
- **O3 (4):** Dört adımlı geçiş (λ ≥ 0, λ ≤ 2Λ, Chebyshev, −log y/φ terimi işaret avantajı, ε/7) Lean'deki ispatla neredeyse aynı. Doğrulanamayanlar ayrılmış.
- **O4 (4):** `f_eq_card_aPlaces_mul`, `towerDeg_le_card_bPlaces_mul`, `totalRemainder_eq` Parça A'da gerçekten var ve metinde yok; "5 yerine 6" doğru.
- **O5 (4):** star_inequality, OneSidedBound:129-197 (floor lemması ve +3 ispatı burada), Criterion/`totalRemainder_eq`; beklentiler kaynakla uyuyor.
