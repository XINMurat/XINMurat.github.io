---
layout: evidence
title: "Kısa sürüm — okuma turu 2: Galois/Selmer tarafı ve 'literatürden alınanlar'"
lang: tr
---

# Kısa sürüm — okuma turu 2: Galois/Selmer tarafı ve "literatürden alınanlar"

Kaynak: `lsernau/grh-lean` @ `72fead10`, `grh/`. Yalnız kısa sürüm; özgün sürüm notları kullanılmadı.
Bu notlar ispatın doğruluğunu değerlendirmez.

## Soru

Tur 1, Galois tarafının yalnız C teoremine, bükmelerin seçimi üzerinden girdiğini gösterdi. Tur 2'nin sorusu:
bu taraftaki derin sonuçlar (Galois temsilleri, Selmer grupları, p-adik Hodge kuramı) kanıtta **hipotez olarak mı
alınıyor, içeride mi ispatlanıyor**, ve ispatlanıyorsa literatürdeki teoremle aynı şey mi?

## 1. Hipotez olarak alınan bir şey yok

- Beş teoremin hipotezi yok (`Statements.lean`, `Main.lean`); MIT'ye göre `#print axioms` yalnız `propext`,
  `Classical.choice`, `Quot.sound` veriyor. Kaynakta `axiom` bildirimi yok (tarama: tek eşleşme bir yorumdaki
  "axioms" kelimesi, `New/Spanning/MainTerm/GlobalSieve.lean:1135`).
- Kılavuzun kuralı (`GUIDE.md:133`): `Lib`, "literatürde bilinen ve Mathlib'de olmayan sonuçları, ispat adımlarıyla"
  tutar; `New`'den hiçbir şey import etmez.

Yani "literatür teoremi" etiketi bir **sınıflandırma**, bir varsayım değil: her biri çekirdekten geçen bir ispat taşıyor.

## 2. Ama çoğu literatürdeki teoremin kendisi değil, daha zayıf bir biçimi

`GUIDE.md:30`: `Lib`, standart kuramların **parçalarını, çoğu zaman burada yeten daha zayıf bir biçimde ve kendi
tanımlarıyla** ispatlıyor. Kılavuzun kendi örnekleri:

- Galois temsilleri Hecke polinomlarıyla **yalnız Frobenius'ların çoğunda ve her η > 0'a kadar** uyuşuyor.
  Tanım: `GaloisRep.Attached` (`Lib/GaloisRep/Main/AttachedRepresentations.lean:62-74`); koşul
  `eventually_norm_coeff_le`, "çoğu Frobenius verisi" filtresi üzerinde katsayı farkı ≤ η.
- Yerel polinomlar yalnızca "öldürüyor", karakteristik polinom olmaları gerekmiyor.
- Weil–Deligne temsili kurulmuyor.

Ana teorem `GaloisRep.sphericalCompat_std` (`Lib/GaloisRep/Main/AllRanks.lean:465`) kendi belge yorumunda
(`:455-467`) kendini, Shin, Chenevier–Harris ve Barnet-Lamb–Gee–Geraghty–Taylor'ın Galois temsillerinin **zayıf bir
benzeri** olarak tanımlıyor: kesin (definite) U(n) üzerindeki formlar için, Weil verisi verildiğinde, yerel uyum
yalnız küresel yerlerde.

## 3. Galois tarafının içerideki büyük taşları

Kılavuzun saydığı başlıca teoremler (`GUIDE.md:30`); hepsi kaynakta bulundu:

| Kuram | Teorem | Yer |
|---|---|---|
| Sınıf cisim kuramı ve dualite | `artin_reciprocity` | `Lib/ClassField/Global/ArtinReciprocity.lean:453` |
| ℓ-adik ve Hodge kohomolojisi | `Variety.ellAdicCohom.woods_hole` | `Lib/Cohomology/WoodsHole.lean:214` |
| Siklotomik cisimlerde tek sınıflar (Euler sistemi tarafı) | `exists_length_shaOdd_le` | `Lib/Cyclotomic/OddSha.lean:645` |
| Özformların Galois temsilleri | `GaloisRep.sphericalCompat_std` | `Lib/GaloisRep/Main/AllRanks.lean:465` |
| p-adik karşılaştırma | `isCrystalline_and_linearFrob_rel` | `Lib/PadicComparison/CrystallineFrobenius.lean:713` |
| p-adik Hodge kuramı | `GaloisRep.local_clauses_of_trace_limit` | `Lib/PadicHodge/Limit/TraceLimit.lean:894` |
| Kisin modülleri | `frame_theorem` | `Lib/PadicHodge/Kisin/FrameTheorem.lean:735` |
| Shimura çeşitleri | `Variety.Model.exists_galois_rep` | `Lib/Shimura/Eigenspace.lean:689` |

Diğer girdiler (aynı satır): Siegel–Weil ve Rallis formülleri (`Lib/SiegelWeil`), basit bir iz formülü
(`Lib/Adelic/TraceFormula`), Chowla–Selberg (`Lib/CM/ChowlaSelberg`), aritmetik dizilerde asallar
(`Lib/Analytic/PrimeNumberTheorem`), d'nin seçimi (`Lib/Analytic/QuadraticTwist`).

## 4. Selmer "hipotezleri" nasıl karşılanıyor

- `New/Congruences/GaloisRepresentations/SelmerHypotheses.lean` (başlık, satır 1-43): Selmer gruplarının
  sınırlandığı koşulları **tanım** olarak koyuyor: `IsConjSelfDual`, `IsConjSelfDualOfLevel`, `IsMainSummandLike`.
  Dosya adındaki "hypotheses" bu koşullar; varsayım değil.
- Koşullar `New/Congruences/GaloisRepresentations/AttachedRepresentations.lean` içinde karşılanıyor (başlık):
  Hecke özformuna bağlı bir temsil `IsConjSelfDual`'dır (`isConjSelfDual_of_attached`); w ve w̄'deki Hecke
  operatörleri dual (`heckeSplit_dual`), bu ilişkiyi Frobenius'ların çoğu için veriyor ve filtre boyunca her g'ye taşınıyor.
- `sphericalCompat_std`'yi kullanan `New` dosyaları: `AttachedRepresentations`, `RowsFromEigensystems`,
  `FirstOrder/HeckeStrings`.
- Zincir (tur 1 + tur 2): C teoremi → bükme ailesi (`FitTwistsExist`, Selmer argümanının sonucu) → Selmer koşulları
  → Hecke özformlarının Galois temsilleri (`Lib/GaloisRep`, zayıf biçim).

## 5. Kaynakça ne kadar kontrol edilmiş

`REFERENCES.md:1-12` (deponun kendi beyanı): karşılaştırmaya giren 228 atıftan 66'sı kaynağıyla karşılaştırılıp yeri
doğrulanmış, 35'i ikinci elden doğrulanmış, 119'unda eser bulunmuş ama yer verilmemiş, 8'i karşılaştırılmamış;
122 dosyanın atıfları bu kontrolün dışında.

## Ne söylüyor, ne söylemiyor

- **Söylüyor:** Galois tarafı kanıta varsayım olarak girmiyor; içeride, ihtiyaca göre zayıflatılmış biçimlerde
  ispatlanıyor. "Literatür" etiketleri yalnızca okuyucuya yön veriyor.
- **Söylemiyor:** zayıf biçimlerin literatürdeki teoremlerle tutarlı ya da onlardan çıkar olduğunu. Kanıtın geçerliliği
  bu eşleşmeye değil çekirdeğe dayanıyor; eşleşmenin kendisini kimse kontrol etmedi (kaynakça tablosu yalnız atıfların
  yerini kontrol ediyor).
- Bu tur belge yorumlarını, bildirimleri ve kılavuzu okudu; ispat gövdeleri okunmadı.

## Sonraki tur için açık sorular

1. Bükmenin "az kongrüans" taşıması nasıl ölçülüyor (`New/Congruences/Selmer/Count`, `TwistingTheorem`)?
2. `exists_length_shaOdd_le` (Stickelberger, Kolyvagin) hangi sınırı veriyor ve C'nin hata bütçesinde nereye giriyor?
3. A teoremindeki `mainAmount`: CM türevlerinin bölünebilirliği (`New/Derivatives`), seesaw (`New/UpperBound/Seesaw`).
