---
layout: evidence
title: "Değişmez katman: iki biçimlendirmede aynı kalan altı fikir"
lang: tr
---

# Değişmez katman: iki biçimlendirmede aynı kalan altı fikir

Tarih: 2026-11-29. Uzun (özgün, `riemann-lean`, 54f24d4 okuması) ve kısa (`lsernau/grh-lean` @ `72fead10`) sürümün okumalarından
çıkarıldı. Her fikir için: soyut ifade, iki sürümdeki karşılığı ve dayanağı, kaldırılırsa ne bozulduğu.
Bu belge ispatın doğruluğu hakkında bir şey söylemez. Eşleşmeler kavram düzeyindedir; adlar iki sürümde ortak değil
(`ESLEME.md`). "Dayanak", o yolun kendi okuma kaydıdır; kaynak satırları o kayıtlarda.

Kendi beyanına göre çerçeve: kısa sürümün ana eşitsizlik dosyası "boyuta karşı bölünebilirlik" yöntemi için Bombieri 1973
(sonlu cisimler üzerindeki eğriler, Stepanov yöntemi) ve van Frankenhuijsen 2008'i gösteriyor
(`grh/src/New/Reduction/MainInequality.lean`, "Relation to the literature").

## Fikir 1 · Tek yönlü sınır yeter

**Soyut.** Kritik doğrunun sağında bir sıfır, asal sayma hatasını iki yönde de büyük yapar. Bu yüzden hataya yalnız bir
**üst** sınır koymak, o bölgede sıfır olmadığını gösterir. Araç: pozitif ağırlıklı bir toplamın dönüşümünde kutupların
işareti ve Landau lemması.

| | Karşılık | Dayanak |
|---|---|---|
| Uzun | Mellin/Landau zinciri: `MellinRamp`, `LandauDichotomy`, `landauWindow` (`Development/AutomorphicArithmetic/DedekindLFunctions/LandauTheorems/`) | `riemann-lean/…/yol-plani/P06-ANALITIK-ALTYAPI.md` |
| Kısa | `New.LFunction_ne_zero_of_primeRemainder_le` (`New/Reduction/Zeros/Criterion.lean:37`) | `grh-lean/…/moduller/tur-6-…md` §1 |

**Kaldırılırsa:** üst sınırdan sıfırsızlığa geçiş kalmaz; aynı sınır iki yönlü olarak istenmek zorunda kalır.

## Fikir 2 · Yardımcı kuadratik cisim ve iyi bir d seçimi

**Soyut.** Hata, ℚ(√−d)'de asal kalan asallar üzerinden ağırlıklı bir toplama dönüştürülür. d, bükülmüş L-fonksiyonlarının
belirli bir kutuda sıfırı olmayacak şekilde seçilir; böyle d'lerin çoğunlukta olduğunu bir sıfır yoğunluğu ("adayların çoğu
iyi") argümanı verir. Bükülmüş sıfırlar ters işaretle girdiğinden, kutuda olmamaları fikir 1'deki işaret bilgisini korur.

| | Karşılık | Dayanak |
|---|---|---|
| Uzun | Asal **çifti** (q, d), `PairGood` (1 − 1/400'e kadar sıfırsız kutular), `pairEx`, `pair_share`; `hostLevel`, `hostCond` | `P04-YARDIMCI-ASAL-CISIM.md` |
| Kısa | **Tek** asal d ≡ q₀/2 − 1, q₀ = 18480·q; `exists_entireL_quadTwist_ne_zero` (`Lib/Analytic/QuadraticTwist.lean:796`), O(X^(1−δ/2)) kötü asal | tur 6 §2, tur 1 |

**Kaldırılırsa:** bükülmüş sıfırlar ζ'nin sıfırının katkısını iptal edebilir; fikir 1'in işaret argümanı çöker.

## Fikir 3 · Zorunlu bölünebilirlik

**Soyut.** K'nin tamsayılarıyla kompleks çarpımı olan theta fonksiyonlarının yüksek mertebeli türevleri, K'de asal kalan
asallarla (tek üslerde) bölünmek zorundadır. Bölünebilirlik bir asal kuvvetine değil, asal başına bir kez yuvarlanır.

| | Karşılık | Dayanak |
|---|---|---|
| Uzun | Formal grup nicelikleri `gA`, `gB`, `LowAt`; aritmetik adaylar `g0`, `gU` ile sabitlere dayalı karşılaştırma (`FormalGroupSystem.lean`) | `P02-GAIN-TAU-GIRDILERI.md` |
| Kısa | θ(ϖz) için açık normal form W·exp(c_ϖ Ξ) (`New/Derivatives/FormalGroup/Exponent.lean:702`); bağlaşımlar ⇒ tamlık | `KARSILASTIRMA-VANDIVER-BOLUNEBILIRLIK.md` §2, tur 3 §4 |

**Kaldırılırsa:** boyutla karşılaştırılacak "zorunlu büyük bölünebilirlik" yoktur; fikir 4'ün alt tarafı boş kalır.

## Fikir 4 · Boyut ile bölünebilirlik çatışması (Liouville / Arakelov ilkesi)

**Soyut.** Sıfırdan farklı, tam (integral) bir nesnenin "hacmi" aşağıdan sınırlıdır: sıfırdan farklı bir tamsayı en az 1'dir;
çok boyutlu biçimi çarpım formülü ya da kafes eğimleri. Aynı nesnenin analitik boyutu ise yukarıdan sınırlıdır. Bölünebilirlik
hacmi küçültür; iki sınırın birlikte geçerli olması, bölünebilirliği sayan asal toplamının hatasını sınırlar. Dev ana terim iki
tarafta da görünür ve sadeleşir; hiç hesaplanmaz.

| | Karşılık | Dayanak |
|---|---|---|
| Uzun | Kafes eğimleri ve eğim eşitsizliği (`Formalism/LatticeSlopes/Statement.lean:75-81`); tam Hermitsel kafeste `muMaxDual ≤ 0`; `SlopeIneq`, `Ga_bound5` | `KARSILASTIRMA-EGIM-GRAM.md` |
| Kısa | `star_inequality` (`New/Reduction/MainInequality.lean:87`); alt sınır `covolume_add_index_nonneg` (çarpım formülü), üst sınır Hadamard | tur 1, `KARSILASTIRMA-EGIM-GRAM.md` |

**Kaldırılırsa:** asal toplamı için hiçbir eşitsizlik çıkmaz; ispatın çekirdeği budur.

## Fikir 5 · Yineleme ve ½ üssü

**Soyut.** Nesne m kez yükseltilir (theta yükseltmeleri). Her yükseltme bölünebilirliği bir kez daha ekler: kazanç m ile
doğrusal. Biriken maliyetlerin sınırı m² ile büyür. Kazancı maliyetin önünde tutan en büyük seçim m ≈ √x; m'ye bölünce hata
x^(−1/2 + ε) mertebesine iner. ½ buradan gelir.

| | Karşılık | Dayanak |
|---|---|---|
| Uzun | Kaldırım sayısı m ve `Count5`'teki "lifts" toplamı görüldü; ½'nin m ≈ √x dengesinden geldiği **okunmadı**. Okuma rotasının adım 7'si (θ ve ε seçimi) Landau tarafında | `riemann-lean/…/lean-export/MATEMATIKSEL-GECIS.md` ("Sayım ve eğim sınırlarının taşınması") |
| Kısa | m ∈ [√x, 2√x] (`New/Reduction/OneSidedBound.lean:27-31`); R(x) ≤ φ(q₀) log⁶ b / m + … | tur 1, tur 6 §3 |

**Kaldırılırsa:** tek bir yükseltmeyle bir sınır çıkar ama üs ½'ye inmez; Riemann hipotezi yerine daha zayıf bir sıfırsız bölge kalır
(bu son cümle Rubinstein özetinin Adım 10'una dayanır; iki kaynakta da doğrudan yazmıyor).

## Fikir 6 · Yardımcı garantiler: yeterince nesne ve kontrollü paydalar

**Soyut.** Fikir 4'ün işlemesi için iki şey gerekir. (a) Hedef uzayı neredeyse dolduracak kadar bağımsız nesne olmalı
(harmonik analiz: ikinci moment). (b) Nesneleri tam yapmak için gereken paydalar küçük olmalı; bunu Galois temsilleri ve
Selmer/Sha uzunlukları denetler.

| | Karşılık | Dayanak |
|---|---|---|
| Uzun | (a) aile kurulumu ve `fills` (`ExistsLedPart`, `ExistsRefill`); (b) Sha uzunluğu, x^400'e kadar tüm sınıflar (`Formalism/GaloisCohomology/Statement.lean:75-78`, `WinDatum`) | `P01-KAPANIS.md`, `P07-USS-400.md` §2 |
| Kısa | (a) `enough_forms`, ikinci moment (`New/Spanning/SecondMoment/SpanningTheorem.lean:270`); (b) bükmeler → Selmer → Ribet; yalnız tek sınıflar (`Lib/Cyclotomic/OddSha.lean:645`); Galois temsilleri zayıf biçimde (`Lib/GaloisRep/Main/AllRanks.lean:465`) | tur 2–5 |

**Kaldırılırsa:** (a) olmadan determinant az sayıda vektöre dayanır, alt sınır işe yaramaz; (b) olmadan tamlık için ödenen bedel
kazancı yutar.

## Sınırlar

- Uzun sürümde fikir 5'in mekanizması okunmadı; tablo bunu açıkça söylüyor.
- (a) için uzun sürümdeki `fills` ile kısa sürümdeki ikinci momentin aynı görevi gördüğü bir **tahmin**dir (`KARSILASTIRMA-TUR4.md`).
- İki sürüm bağımsız değil: ikisi de aynı kökenden ve model yardımıyla üretildi; ortak iskelet ortak kökenden de gelebilir.
- Bu katman ispatın neden kapandığını açıklamaz: sabitler ve hata bütçesi ayrıntıdadır.
