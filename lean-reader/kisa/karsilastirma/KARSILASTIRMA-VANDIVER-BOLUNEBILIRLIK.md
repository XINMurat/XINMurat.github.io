---
layout: evidence
title: "Karşılaştırma: Vandiver tipi kohomoloji sınırı ve bölünebilirlik kestirimleri"
lang: tr
---

# Karşılaştırma: Vandiver tipi kohomoloji sınırı ve bölünebilirlik kestirimleri

Tarih: 2026-11-29. Rubinstein özetinin "değiştirildi" dediği iki parça daha (ilki için bkz. `KARSILASTIRMA-EGIM-GRAM.md`).
Özetin iddiaları (anlamca): kısa ispat önceki **Vandiver tipi kohomoloji sınırından kaçınıyor**; bölünebilirlik
kestirimlerini **yerel bir parametrede açık bir formül** veriyor. Bu belge ispatın doğruluğu hakkında bir şey söylemez;
iki tarafta da tanımlar, önermeler ve belge yorumları okundu, ispat gövdeleri okunmadı.

## 1. Kohomoloji sınırı

### Uzun sürüm

- "Vandiver" kelimesi kaynakta hiç geçmiyor (175.187 dosyada tarandı). Karşılık kavram üzerinden bulundu.
- **Nesne** (`Formalism/GaloisCohomology/Statement.lean:71-78`): ℓ üzerindeki yerlerde dallanmasız sınıflar için
  `Sha D e` = H¹(ℚ_ℓ/ℤ_ℓ(−e)) içinde seçili yerlerde sıfır olan global sınıflar; `shaLen` bunun ℤ_ℓ-uzunluğu.
  **Tüm sınıflar**, parite ayrımı yok.
- **Ana zincirdeki talep** (`riemann-lean/rontgen-out/okuyucu-simulasyonu/yol-plani/P07-USS-400.md` §2): `WinDatum`,
  kohomoloji uzunluk sınırını t ≤ ⌊x^400⌋ aralığının tamamında, √exp(x^ε) boyutunda istiyor. 400 üssünün görevlerinden
  biri bu.

### Kısa sürüm

- **Nesne ve sınır** `exists_length_shaOdd_le` (`src/Lib/Cyclotomic/OddSha.lean:636-645`, tur 3): N'nin siklotomik
  cismindeki bir CM cismi için, açık boyutlu bir X ≠ 0 (X ≤ 2^(4(N+t+3)^27)·h_E), **yalnız tek (odd) sınıfların**
  modülünün uzunluğunu her l için sınırlıyor. Yorumun notu: büyük l için Mazur–Wiles'ın Iwasawa ana sanısından da çıkar;
  burada sonlu düzeyde, açık bir tamsayıyla ispatlanıyor.
- Kullanıldığı yer: Ribet yönteminin sabiti (`src/New/Congruences/FirstOrder/TraceRelations.lean:75-85`).

### Karşılaştırma

| | Uzun | Kısa |
|---|---|---|
| Sınırlanan | Tüm Sha(D, e), t ≤ x^400 | Yalnız tek sınıflar |
| Biçim | √exp(x^ε) boyutunda uzunluk | Açık bir tamsayının l-değerlemesi |
| Kanıttaki görevi | `WinDatum` (pencere verisi) | Ribet yönteminde payda sınırı |

**Ne söylüyor:** Kısa sürüm kohomoloji sınırını yalnız **tek parçaya** daraltmış. Literatürde tek parça, Stickelberger ve
Euler sistemleriyle denetlenen taraf; çift parçanın küçüklüğü ise Vandiver sanısının konusu (bu son cümle belge dışı
bilgi, iki kaynakta da yazmıyor). Bu, özetin "Vandiver tipi sınırdan kaçınılıyor" cümlesiyle tutarlı bir okuma.
**Ne söylemiyor:** uzun sürümün tüm Sha sınırını nasıl kanıtladığını ya da gerçekten "Vandiver tipi" bir girdi olup
olmadığını. Uzun sürümde ispat okunmadı; adlandırma özetten.

## 2. Bölünebilirlik kestirimleri

### Uzun sürüm

`riemann-lean/rontgen-out/okuyucu-simulasyonu/yol-plani/P02-GAIN-TAU-GIRDILERI.md`:
- Aritmetik kazanç adayları `g0`, `gU` ve bedel `Pr`; gam(p) = p/(p² − 1) ağırlığı; `dl` güvenlik payı.
- Bunların karşılığı formal grup nicelikleri `gA`, `gB`; `LowAt` bir kuvvet serisinin katsayılarının garantili alt düzeyi.
- Köprü `NumCmp` üç eşitsizlik: gU ≤ gB, g0 ≤ gA, Pr(formal) ≤ Pr. Hesaplanabilir taraf güvenli bir alt tahmin.
  Bunu sabitlere dayalı `numeric_comparison_of_constants` kuruyor (5 ≤ dl1, 4 ≤ dl2, 1 ≤ Pr1, …).

### Kısa sürüm

- **Bir eğri üzerindeki üs** (`src/New/Derivatives/FormalGroup/Exponent.lean`, başlık): d ≡ 7 (mod 8), p ℚ(√−d)'de ayrışmayan
  bir asal. Valuasyonu ρ_p olan bir ϖ için θ(ϖz), tek bir üstel exp(c_ϖ Ξ₁) dışında tam; c_ϖ = ϖ^(p+1)/p, Ξ₁ tam ve π_p
  modunda yalnız e ∈ I_p° (asal kalanda tek üsler) terimlerini taşıyor. İspat dört adımda: birim kökleri üzerinden
  ortalama, **Frobenius kongrüansı**, derece derece çözüm, birim katsayı.
- **Normal form** (`src/New/Derivatives/Divisibility/NormalForm.lean`, başlık): F(ϖz) = W·exp(c_ϖ Ξ), W tam,
  Ξ = Σ λ_{ej} Γ_e^(p^j). Γ_e bağlaşımları π ile bölünüyorsa F(ϖZ) B'ye kadar tam (`norm_coeff_subst_le_one`).
- **Theta çarpımları** (`src/New/Derivatives/FormalGroup/ThetaProducts.lean`, başlık): ayrışmayan p'de p^e'inci kuvvet,
  π_p modunda, eşindeki karmaşık eşleniğe eşit; buradan Π θ(u_j† z)^(m_j) için normal form.
- Sayım (tur 3): `New/Derivatives/Divisibility/Count.lean`; Legendre sınırı ve her kutuda yaklaşık γ_p kazanç.

### Karşılaştırma

| | Uzun | Kısa |
|---|---|---|
| Bölünebilirlik nereden | Formal grup nicelikleri (gA, gB, LowAt) | θ(ϖz) için açık normal form W·exp(c_ϖ Ξ) |
| Aritmetik tarafla bağ | Sabitlere dayalı üç eşitsizlik (NumCmp), güvenlik payı dl | Bağlaşımların π ile bölünmesi ⇒ tamlık; doğrudan |
| Asalların payı | gam(p) = p/(p² − 1) | γ_p (tur 3, Count) |
| Hangi asallar | Tek üsler, dışlanmamış e | Ayrışmayan p, I_p°: asal kalanda tek üsler |

**Ne söylüyor:** İki sürüm aynı olguyu kullanıyor: CM theta fonksiyonlarının türevleri ayrışmayan asallarda tek üslerde
zorunlu bölünebilirlik taşıyor. Uzun sürüm bu bölünebilirliği formal grup nicelikleriyle **alttan tahmin edip**
aritmetik adaylarla sabitler üzerinden karşılaştırıyor; kısa sürüm **açık bir normal formdan doğrudan** okuyor. Özetin
"yerel parametrede açık formül" cümlesi `Exponent.lean`'deki ϖ ve exp(c_ϖ Ξ₁) yapısıyla örtüşüyor. "Formal grup" adı kısa
sürümde de klasör adı olarak duruyor; nesne aynı aile, kullanım biçimi değişmiş.
**Ne söylemiyor:** gam(p) = p/(p² − 1) ile γ_p'nin aynı sayı olduğunu; iki taraftaki kazançların denk olduğunu.
Kısa sürümde γ_p'nin tanımı okunmadı.

## Üç parçanın birlikte sonucu

Özetin "değiştirildi" dediği üç parçanın üçünde de aynı örüntü görüldü:

| Parça | Uzun | Kısa | Ortak ilke |
|---|---|---|---|
| Alt sınır | Kafes eğimleri, Harder–Narasimhan | Tek Gram determinantı, çarpım formülü | Tam nesnenin hacmi aşağıdan sınırlı |
| Kohomoloji | Tüm Sha, x^400'e kadar | Yalnız tek sınıflar, açık sabit | Selmer/Sha uzunluğu paydaları sınırlıyor |
| Bölünebilirlik | Formal grup tahminleri + sabit karşılaştırma | Açık normal form | CM theta türevlerinin zorunlu bölünebilirliği |

**Teori aynı, araçlar daha doğrudan.** Kısa sürüm her parçada ya daha az şey istiyor (tek sınıflar) ya da aynı şeyi daha
açık bir nesneyle alıyor (tek determinant, normal form). Bu bir okuma bulgusudur, denklik ispatı değildir.

## Okunan satırlar (bu karşılaştırma için)

Uzun: `Formalism/GaloisCohomology/Statement.lean` 40-110; `P07-USS-400.md` §2; `P02-GAIN-TAU-GIRDILERI.md` 1-45;
`Development/AutomorphicArithmetic/CyclotomicBounds/ClassNumberBounds/SelmerDuality` bildirim başlıkları (yalnız göz atıldı);
"Vandiver" için tam tarama (0 eşleşme).
Kısa: `src/New/Derivatives/Divisibility/NormalForm.lean`, `src/New/Derivatives/FormalGroup/ThetaProducts.lean`,
`src/New/Derivatives/FormalGroup/Exponent.lean` başlıkları; `OddSha.lean` 625-650 (tur 3).
