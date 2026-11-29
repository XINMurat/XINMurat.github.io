---
layout: evidence
title: "P03: lw ağırlığı ve normalizasyonu"
lang: tr
---

# P03: lw ağırlığı ve normalizasyonu

2026-11-29 · Kaynak okuması. Lean yeniden derlemesi, export sorgusu veya okuyucu deneyi yapılmadı; eski puanlar değişmedi.

## Soru

`Ga` toplamındaki her katkı `2·lwP·ramIdx·(Σ gainD − tau)` biçiminde [S2, 205–220]. `lwP` nedir, neden bu biçimde normalleştirilmiş ve toplamda ne işe yarıyor?

## 1. Tanım

- [S1, 39–40]: `lw K w = log N(w) / [K:ℚ]`. Burada `N(w)`, w asal idealinin mutlak normu (kalan cisminin eleman sayısı), `[K:ℚ]` cismin derecesi.
- [S2, 203]: `lwP w = lw D.what₂.LL (D.plEq w)`. Yani ağırlık, `D.what₂.LL` sayı cisminde, yer w'ye karşılık gelen asal ideal üzerinden alınıyor.
- [S2, 205–206]: `sz w y = 2·lwP w·(ramIdx w·y)`. `Ga`, `Fo`, `Ee` gibi bütün yer toplamları bu ağırlıkla yazılıyor [S2, 218–222].

Okuyucu için anlamı: bir yerdeki "uzunluk" y, o yerin büyüklüğüne (log N), dallanmasına (e) ve cismin derecesine göre ölçekleniyor. Böylece farklı yerlerden gelen katkılar aynı birimde toplanabiliyor.

## 2. Normalizasyon: bir asalın üstündeki yerler toplamda log p verir

**Önerme** (`FactEtaMean`, [S2, 265–267]): Galois bir `LL` ve asal l için, artık karakteristiği l olan bütün yerler S üzerinde `Σ_{w∈S} lw(w)·ramIdx(w) = log l`.

**Kanıt** (`factEtaMean`, [S3, 1157–1185]). Önce "resChar w = l" ile "l ∈ w" denkliği kurulur. Bir yön `resChar_mem` ile gelir. Diğer yön Bezout ile gösterilir: iki farklı asal ortak bir asal idealde olamaz. Sonra toplam `sum_lw_e`'ye indirgenir. Son adım `D.ram_eq w`: `sz` içindeki `ramIdx`, sayı cismindeki gerçek dallanma indeksi `eWL`'e eşit.

**Çekirdek hesap** (`sum_lw_e`, [S3, 1090–1107]):
- Her w | p için `N(w) = p^f(w)` (`Ideal.pow_inertiaDeg`). Dolayısıyla `lw(w)·e(w) = log p · e(w)·f(w) / [K:ℚ]`.
- Temel özdeşlik `Σ_{w|p} e(w)·f(w) = [K:ℚ]` (`sum_e_f`).
- Toplam `log p` olur.

Aynı sonucun `2·lw·e` biçimi `FactUnitNormalisation` olarak [S1, 52–56]'da yazılıp [S3, 1121–1132]'de kanıtlanıyor: bir asalın üstündeki toplam `2·log p`.

**Öğretici sayılar** (gerçek ispat örneği değil): [K:ℚ] = 4 ve p, e=2, f=1 olan iki yere ayrılıyor olsun. Her yerde `N = p`, `lw = log p / 4`, `lw·e = log p / 2`. İki yerin toplamı `log p`. Ayrışma nasıl olursa olsun toplam değişmez.

## 3. Toplamda kullanımı

- `Ga`'da her yerin katkısı `2·lw·e` ile ağırlıklanıyor. Bir asalın üstündeki bütün yerler aynı katkıyı (`2·log p` ile çarpılmış) taşıdığında, toplam o asalın `log p`'sine iner. [H] Yerel uzunluk bilgisi bu ağırlıkla asal sayılar üzerindeki log toplamlarına, yani analitik tarafın beklediği biçime çevriliyor.
- `sum_lwP_le` [S4, 276–277]: aynı p'nin üstündeki herhangi bir alt kümede `Σ lwP ≤ log p`. e çarpanı olmadan bile toplam `log p`'yi aşmıyor.
- `sum_lwP_le_primes` [S4, 303–305]: artık karakteristiği bir P kümesinde kalan yerler için `Σ lwP ≤ Σ_{p∈P} log p`.
- `factEtaMean` başka sınırlarda doğrudan çağrılıyor: `SumPadicLogLe.lean:52`, `RamifiedTau1NeRamifiedTau2.lean:295`, `MemHeightOneIdealIffAdditiveValuationPos.lean:100, 209`. Bu kullanım yerlerinin içi okunmadı.

## Kabul ölçütü

P03 ölçütü: ağırlığın tam tanımı, alan derecesi ve yer normalizasyonu, toplamda kullanımı kaynakla bağlı. **Karşılandı.**

Sınırlar:
- `FactEtaMean` Galois varsayımıyla yazılmış. Kullanılan ailede `LL`'nin Galois olduğu bu turda izlenmedi.
- `D.ram_eq` bir yapı alanı. Bu alanın değeri `D7`'nin kurulduğu yerde verilir; orası okunmadı.
- Üçüncü bölümdeki [H] yorumu, analitik tarafa geçişin genel okunuşudur. Bu turda o geçişin satır düzeyinde izlenmesi yapılmadı.

## Öz kontrol soruları

1. lw neden [K:ℚ]'ye bölünüyor? Bölünmese bir asalın üstündeki toplam `[K:ℚ]·log p` olurdu ve cisme bağlı kalırdı. Bölünce toplam her cisimde `log p` oluyor.
2. Bir p'nin üstündeki yerlerin bir kısmında `Σ lwP` ne kadar olabilir? En fazla `log p` (`sum_lwP_le`).
3. Toplamdaki ramIdx ile sayı cismindeki dallanma indeksi aynı mı? Evet, `D.ram_eq w` ile.

Bu cevaplar yazarın öz kontrolüdür.

## Kaynaklar (SHA-256)

- [S1] `src/Formalism/LocalRingCardinality/DataArith.lean` — 25–56 · `f9cd7b6481f0f48c1d914de7aa3cdb06e8d3548403e803d7f9a4d0e9a5b8e895`
- [S2] `src/Formalism/LocalRingCardinality/DataParams₂.lean` — 198–222, 255–270 · `39d84d7e7db5196715f955ac44f45e61a23fcf4ebd5065ca41444f836efd3099`
- [S3] `src/Formalism/LocalRingCardinality/RankBoundMonotoneInDimension.lean` — 1090–1132, 1157–1185 · `f80fc042708c423ffa4b90ff5365be9ba7603158a41e4c55b363fd0a798a6b1f`
- [S4] `src/Formalism/SharpRestriction/AdmissibleParameterJoins/SumLogPrimeFactorsLe.lean` — 276–282, 303–308 · `8224d8e9387c86a67912457eefe92f38f21ca2c1ac57df8f09da3ba4c2bbb2a6`
