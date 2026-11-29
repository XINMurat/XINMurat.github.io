---
layout: evidence
title: "Tur 3 — bükmelerin seçimi, Euler sistemi sınırı ve A teoreminin ana terimi"
lang: tr
---

# Tur 3 — bükmelerin seçimi, Euler sistemi sınırı ve A teoreminin ana terimi

Kaynak: `lsernau/grh-lean` @ `72fead10`, `grh/`. Yalnız kısa sürüm. Bu notlar ispatın doğruluğunu değerlendirmez.
Bu turda belge yorumları ve bildirimler okundu; ispat gövdeleri okunmadı.

## 1. Bükme "az kongrüans"ı nasıl sağlıyor

- `src/New/Congruences/Selmer/TwistingTheorem.lean` (başlık, satır 1-40): genel bükme teoremi, sonlu sayıda
  ana-toplam tipindeki temsilin Selmer verisine ve dallanmış çiftlerin Stickelberger sistemlerine uygulanır;
  çıkan Galois karakteri bir evcil karakterin ℓ-adik avatarı olarak okunur.
  Sonuç `exists_mFoldTwist_hasDivisibleSelmerLengthLe`: tek bir evcil karakter, ilk m kuvveti için az dallanma,
  ana toplamlarda **kısa Selmer grupları** ve **küçük değerlemeli L-değeri oranları** verir.
- Ölçü: "az kongrüans" = Selmer grubunun uzunluğu (`HasDivisibleSelmerLengthLe`) ve bükülmüş/bükülmemiş Hecke değeri
  oranının ℓ-değerlemesi (`CriticalPair.ratio`). Hata payı `twistError = (4f + 3)·r·v(chosenGroupOrder) + 2^(−ℓ)`.
- Sayım (`src/New/Congruences/Selmer/Count.lean`, başlık): Greenberg–Wiles eşitsizliği; yerel terimler ℓ'nin üstünde,
  S'nin diğer yerlerinde ve "bağlarda" (ties) kestiriliyor. Dual Selmer grubu yerine bölünen asallardaki bağıntılar modülü.
- Literatür (dosyanın kendi beyanı): yeni asallarda dallanan ℓ-kuvveti mertebeli bükmelerin Selmer gruplarını
  öldürdüğü ya da L-değerlerini az bölünür tuttuğu biliniyor (Mazur–Rubin 2018, Kriz–Nordentoft 2023, Hida 2004).

## 2. Euler sistemi sınırı nereye giriyor

- `exists_length_shaOdd_le` (`src/Lib/Cyclotomic/OddSha.lean:645`), belge yorumu satır 636-645: N'nin siklotomik
  cismindeki bir CM cismi E için, açık boyutlu bir X ≠ 0 tamsayısı (X ≤ 2^(4(N+t+3)^27) · h_E) **tek** kohomoloji
  sınıflarının modülünün uzunluğunu her l için sınırlar.
  Yorumun kendi notu: büyük l için böyle bir sınır Mazur–Wiles'ın Iwasawa ana sanısından çıkar; burada yalnız **sonlu
  düzeyde, açık boyutlu bir tamsayıyla üst sınır** ispatlanıyor. (Tur 2'deki "zayıflatılmış biçim" örüntüsü.)
- Kullanıldığı tek `New` dosyası `src/New/Congruences/FirstOrder/TraceRelations.lean` (satır 75-85): Ribet
  yönteminin sabitleri, `oddClassBound` olarak.
- Zincir: C → bükme ailesi → Ribet yöntemi (paydalar, `FirstOrder`) → tek sınıf sınırı (Euler sistemi tarafı).

## 3. A teoreminin ana terimi: boyut eksi bölünebilirlik

`mainAmount = m · k · directionAmount` (`src/New/Reduction/PrimeSums.lean:62`), ve
`directionAmount = Σ_σ (s_∞(κ(σ)) − s_fin(κ(σ), σ))`:

- **Boyut** `jetSize j = log j! + j·log(M/Ω)` (`src/New/Reduction/Data/AdmissibleData.lean:259`); Ω içinde
  exp(γ − Re L'/L(1, χ_K))·2π/rd_E var. Rubinstein özetindeki Gauss normu ve Chowla–Selberg periyodu buraya karşılık geliyor.
- **Bölünebilirlik** `primeSum y σ = Σ_{1≤ν≤a} Λ_K(ν)·(y/ν − κ(−νσ))₊`, Λ_K(ν) = Λ(ν)(1 − χ_K(ν))
  (`AdmissibleData.lean:251-252`): asal kalan asalların tek kuvvetleri, özetteki "1 − χ_d(n)" ağırlığı.
- Ana terim iki sınırda sadeleşiyor (tur 1); hiç hesaplanmıyor.

## 4. Bölünebilirlik ve seesaw nerede

- `src/New/Derivatives/Divisibility/Count.lean` (başlık): minör çarpımları boyunca normal formlu bir serinin
  jetinin **öngörülen bölünebilirliği**, hata payıyla (`norm_jet_minorProd_le_of_hasNormalForm`). Legendre
  sınırı + zincir kuralı; her kutu yaklaşık γ_p kazanıyor. CM türevlerinin zorunlu bölünebilirliği burada sayılıyor.
- `src/New/UpperBound/Seesaw/SeesawIdentity.lean` (başlık): kesin Y_m üzerinde, X_m'deki bir formun matris katsayısının
  integrali, kısıtlanmış formla iç çarpımın bir katı. Bessel periyodu alt zincirde birer kaldırım yukarı taşınıyor.
  Sabit `seesawConst` (`src/New/Reduction/ShortAndEnough.lean:170`) bu özdeşlikten `choose` ile geliyor.

## Özet: üç teoremin girdi haritası (tur 1–3)

| Teorem | Ne kullanıyor |
|---|---|
| A | boyut (`jetSize`) − bölünebilirlik (`primeSum`); CM jetlerinin bölünebilirlik sayımı (`New/Derivatives`); seesaw (`New/UpperBound/Seesaw`) |
| B | ikinci moment (`New/Spanning`) — henüz okunmadı |
| C | bükmeler → Selmer/Greenberg–Wiles → Ribet yöntemi → tek sınıf sınırı (Euler sistemi, zayıf biçim); Galois temsilleri (zayıf biçim) |

## Açık sorular

1. B teoremi (`New/Spanning`, en büyük klasör: 91 dosya, 59 bin satır) hiç okunmadı.
2. Ribet yöntemi (`New/Congruences/FirstOrder`) paydaları nasıl sınırlıyor?
3. `New/Derivatives/FormalGroup`: formal grup burada ne iş görüyor?
