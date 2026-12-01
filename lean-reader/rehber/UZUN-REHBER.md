---
layout: evidence
title: "Özgün Lean ispatına okuma rehberi (uzun sürüm)"
lang: tr
---

# Özgün Lean ispatına okuma rehberi (uzun sürüm)

Sürüm 4 · 2026-12-01 · Kaynak: özgün yayın, `lean/src` (54f24d4). Kardeş belge: kısa sürümün rehberi (`lsernau/grh-lean` @ `72fead10`).

**Bu rehber neyi söylemez:** ispatın doğru olup olmadığını. Lean çekirdeğiyle yeniden denetim yapılmadı. İspat gövdelerinin çoğu
okunmadı; okunanlar tanımlar, önermeler ve dosya yorumlarıdır.

**Nasıl okunur:** her iddianın yanında üç etiketten biri var.

- **[K]** kaynakta okundu; dosya:satır verilir (yollar `src/`e göre).
- **[Y]** yorum: bizim açıklamamız, kaynakta yazılı değil.
- **[O]** okunmadı: adı ya da yeri biliniyor, içi denetlenmedi.

Sayısal örnekler yalnız mekanizmayı göstermek içindir, ispatın gerçek değerleri değildir; her birinde öyle yazılır.

**Kimin için:** matematik gösterimini okuyabilen ama Lean uzmanı olmayan okuyucu.

---

## 0. Bir paragrafta

Hedef: Dirichlet L-fonksiyonlarının Re s > ½'de sıfırı olmadığını göstermek. Yol şöyle: asal sayma hatasına yalnız **üst** sınır
koymak yeter (fikir 1). Bu sınırı elde etmek için yardımcı bir kuadratik cisim ve iyi bir asal çifti seçilir (fikir 2). Kompleks
çarpımlı theta fonksiyonlarının türevleri bazı asallarla bölünmek **zorundadır** (fikir 3). Bölünebilir ama sıfırdan farklı bir
nesne çok küçük olamaz; bu çatışma asal toplamını sınırlar (fikir 4). İşlem m ≈ √x kez yinelenir ve ½ üssü buradan gelir (fikir 5).
Bütün bunlar için yeterince nesne ve küçük paydalar gerekir; paydaları Galois tarafı denetler (fikir 6). [Y]

Bu altı fikir kısa sürümde de aynıdır; iki sürümde adlar ortak değil, görevler ortak. [Y]

---

## 1. Ne ispatlanıyor

- Dört ifade `Statements.lean`'de; kısa sürümdekilerle bayt bayt aynı. [K] `lean/src/Statements.lean`

**İspatlanan beş teorem** [K] `lean/src/Main.lean:4-12`, ifadeler `lean/src/Statements.lean:3-14`:

| Teorem | Ne der |
|---|---|
| `riemannHypothesis` | Mathlib'in RH ifadesi |
| `riemannZeta_eq_zero_re` | ζ'nin aşikâr olmayan her sıfırının gerçel kısmı ½ (−2, −4, … ve s = 1 hariç) |
| `LFunction_ne_zero_of_half_lt_re` | her Dirichlet karakteri χ için Re s > ½'de L(s, χ) ≠ 0 (aşikâr karakterde s = 1 hariç) |
| `LFunction_eq_zero_re` | 0 < Re s < 1'deki her L(s, χ) sıfırının gerçel kısmı ½ |
| `…_of_isPrimitive` | aynısı ilkel karakterler için |

**RH'ye geçiş:** asıl ispatlanan üçüncüsüdür, yani **sağ yarı düzlemde sıfırsızlık**. Gerisi ondan çıkar. Fonksiyonel denklem
sıfırları ρ ↦ 1 − ρ̄ ile yansıtır; ½'nin solunda bir sıfır olsaydı yansıması sağda olurdu. Bu yüzden 0 < Re s < 1'deki sıfırlar
Re s = ½ üzerinde kalır. ζ, aşikâr karakterin L-fonksiyonudur; RH bu yüzden özel durumdur. [Y] (türetmenin kendisi okunmadı [O])
- Zincirin tepesi: `Main.lean`'den en uzak bildirime 43 adım; yayında 175.187 dosya, 17.374.215 satır. [K] Röntgen haritası

## 2. Ana mekanizma: yedi adım

Bu yol, okuyucu turlarında sınanan okuma yolunun (OKUMA-YOLU, P08) özetidir.

1. **Aritmetik pencereden aile girdisine.** Yardımcı cisimlerdeki kohomoloji uzunluk sınırı (`VWin`) bir karakter ailesinin girdisine çevrilir. [K] `Development/AutomorphicArithmetic/CharacterBoxes/SupplyChi.lean:8`
2. **Aile verisinden büyüme sınırına.** `Gm(x) ≤ x^(1/2 + (eD+eL+7)ε)`. [K] `Development/AutomorphicArithmetic/PrimitiveCosets/CoreGm.lean:12`
3. **Sınırın geçtiği pencere.** Sınır her x için değil, bir pencerede geçer. [K] `Development/AutomorphicArithmetic/PrimitiveCosets/WindowInequalityOfArtinInputs.lean:17`
4. **İki gösterim aynı nesneyi taşır.** [K] `Development/AutomorphicArithmetic/PrimitiveCosets/LevelFamily.lean:41`
5. **Kuvvet sınırından integral koşuluna** (Mellin dönüşümü). [K] `Development/AutomorphicArithmetic/DedekindLFunctions/LandauTheorems/WindowHypOfRpow.lean:27`
6. **İntegral koşulundan sıfırsızlığa** (Landau yöntemi). [K] `Development/AutomorphicArithmetic/DedekindLFunctions/LandauTheorems/lemmaL.lean:13`
7. **Kritik doğruya yaklaşma:** sıfır β > ½ için θ = ½ + m/2, ε küçültülür. [K] `Formalism/SharpRestriction/RamificationFrobenius/TotientGaloisClasses/TopWin.lean:68`

**Bir cümlede:** kohomoloji uzunlukları küçükse karakter sayımları karekök ölçeğinde kalır; karekök ölçeği Mellin ve Landau ile
Re s > ½'de sıfırsızlığa çevrilir. [Y]

## 3. Altı fikir, özgün sürümde

### Fikir 1 · Tek yönlü sınır yeter

Sağda bir sıfır, hatayı iki yönde de büyük yapar; bu yüzden üst sınır sıfırsızlık verir. [Y]

- Landau penceresi: ‖c_k(σ+iγ)‖ + Re c_k(σ) ≤ C·e^{ηU}/(σ−θ)^k biçiminde bir sınır. [K] `Development/AutomorphicArithmetic/DedekindLFunctions/LandauTheorems/landauWindow.lean:42-45`
- Pozitif ağırlık tek başına yetmez; kalıntıların işareti de gerekir. Bunu Lean dışında küçük bir deney gösterdi (sieve-to-spectrum, KS-07). [Y]

### Fikir 2 · Yardımcı cisim ve asal çifti

- Asal çifti (q, d): q ≡ 3 (mod 8), d ≡ 7 (mod 16), q | d + 1. [K] P04 notu; `CharacterBoxes/ExistsPageN.lean:36-37` (`WinPair`)
- `PairGood`: bükülmüş karakterler için 1 − 1/400'e kadar sıfırsız kutular. [K] P04
- **Neden sıfırsız kutu gerekir:** hata, yardımcı cisimde ağırlıklı bir toplama çevrilir; bu toplamda bükülmüş L-fonksiyonlarının sıfırları **ters işaretle** girer. Kutuda bükülmüş bir sıfır olsaydı, aradığımız sıfırın katkısını iptal edebilir ve fikir 1'deki işaret argümanı çökerdi. Kutu boşsa işaret bilgisi korunur. [Y]
- **Neden bir çift:** q ve d'nin kalan sınıfları, yardımcı cisimde asal kalan asalları belirler; çiftin varlığı bir yoğunluk argümanından (`pairEx`) gelir. [K] P04
- Kutudaki sıfırsızlığın ispatı (ortalama kare, istisnai sıfır). [O]

### Fikir 3 · Zorunlu bölünebilirlik

- Formal grup katsayısı gam(p) = p/(p² − 1). [K] `Formalism/SharpRestriction/GrowthBounds/FormalGroupSystem.lean:51`
- Bu sayı Σ_{i tek} p^(−i) toplamına eşit: bölünebilirlik yalnız **tek** üslerde sayılır. [Y] (cebirsel özdeşlik; kaynakta yorum olarak yazmıyor)
- Örnek (gerçek değer değil): p = 3 için gam = 3/8 = 0,375; 1/3 + 1/27 + 1/243 + … = 0,375. [Y]

### Fikir 4 · Boyut ile bölünebilirlik çatışması

- Kafes eğimleri ve eğim eşitsizliği. [K] `Formalism/LatticeSlopes/Statement.lean:75-81`
- `TheoremFSharp`: sonuçta bir log-kardinalite terimi var: `s − Real.log (Fintype.card I) − …`. [K] `Formalism/HarderNarasimhan/StatementFrameF.lean:61`
- Dev ana terim iki tarafta görünür ve sadeleşir. [Y]

### Fikir 5 · Yineleme ve ½ üssü

- Ranklar: n ≈ x^(2+8ε), m ∈ [√(x·δ₁), 2√(x·δ₁)], k ≈ x^(9/2+10ε). [K] `Development/AbelianVarietyTheory/Definitions/GlobalTwisting/PairRowIffQdRows.lean:28-32` (`RankVal`)
- √(x·x^(−ε/8)) = x^(1/2−ε/16); yani zincir uzunluğu m, √x'in hemen altında. [K] `Development/AbelianVarietyTheory/Proofs/DivisorProofs/FiveElementaryInequalitiesEventually.lean:16-21`
- k ≳ m⁵·f koşulu. [K] `Development/AbelianVarietyTheory/Proofs/FlagMeasures/InhabitedAtLargeScale.lean:142-158`
- Neden ½: kazanç m ile doğrusal, maliyet m² ile büyür; denge m ≈ √x. [Y] Bu dengenin kaynakta türetilmesi. [O]
- Kısa sürümde aynı ½ kaynaktan hesaplandı: m ≥ √x ve log b ≈ x^ε ile R(x) ≤ C·x^(−1/2+6ε). Bkz. kısa rehber, fikir 5. [K] (kısa sürüm)
- Örnek (oyuncak): kazanç m, maliyet m²/x ise en iyi m = √x ve hata x^(−1/2) ölçeğinde. [Y]

### Fikir 6 · Yeterince nesne ve küçük paydalar

- **400 sınırı:** rank sınırı t ≤ x^400; en büyük terim x^377 · x^22,67 = x^399,67. 401 = 400 + 1 ölçek payı. [K] P07 notu
- **Galois tarafının yeri (Q5):**
  - `VWinAt ψ 401`; ε < 1/52; [Y, Y²] penceresi; sınır exp(½x^ε). [K] `Development/AutomorphicArithmetic/CharacterBoxes/ExistsPageN.lean:42-51`
  - Sınır ana zincire bir varsayım olarak girer: `HypV` → `DIVinN` → `LinkDIV`. [K] `CharacterBoxes/DivinNOfHypV.lean:10-11`
  - Üç bölge: `ThmBab` ve `ThmBcFree`. [K] `AutomorphicVarieties/PrimeSetBoundDataOfPrimitiveChar.lean:40-64`
  - Artı parçada altı vaka. [K] `AutomorphicVarieties/HeightAndVanishing/Cases.lean:8-13`
  - Genel vakada bütün asallar tek bir tamsayı NN'nin çarpanlarına hapsedilir. [K] `AutomorphicVarieties/UnitaryThreeGroups/KatoUse.lean:36-50` (`PropGK`, `CorGK`)
  - GSp₄, Rallis, seesaw, Behrend, Ferrero–Washington modülleri var. [O] iç ispatlar
- **Özet:** Galois tarafı paydaları denetler; ispatın ana fikri değil, bedelini küçük tutan güvencedir. [Y]

## 4. Sözlük (kısa)

| Ad | Anlamı |
|---|---|
| `Gm` | karakter değerlerinin ağırlıklı toplamı; büyüklüğü x^(1/2+…) ise sıfırsızlık çıkar |
| `lw` | yer ağırlığı, log N(w)/[K:ℚ] |
| Sha uzunluğu | yardımcı cisimde sayılan kohomoloji niceliği; `VWin` bunu sınırlar |
| `Ranks` | ailenin boyut parametreleri (n, m, k, r, t) |

## 5. Açık kalanlar

| Konu | Durum |
|---|---|
| İspatın doğruluğu | bu rehberin konusu değil |
| ½ üssünün türetilmesi | sonucu okundu, türetme okunmadı |
| Galois tarafının iç ispatları | yeri okundu, içi okunmadı |
| 377 ve 1/400'ün seçimi | izlenmedi |
| Landau lemmalarının iç ispatları | yalnız önermeler |
| İnsan okuyucu | bu rehberi henüz kimse denemedi |

## 6. Bu rehber nasıl yapıldı

Dokuz okuyucu turu, yedi kaynak okuma adımı (P01–P07), bir okuma yolu (P08) ve bir kaynak denetimi notunun (fikir 5 ve Q5)
özetidir. İki okuyucu turunda sınandı (rehber-v1, rehber-v2).
