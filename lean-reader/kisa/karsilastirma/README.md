---
layout: evidence
title: "Uzun ve kısa sürüm: ayrı yollar, ayrı karşılaştırma"
lang: tr
---

# Uzun ve kısa sürüm: ayrı yollar, ayrı karşılaştırma

Üç klasör, karışmasın diye:

| Klasör | İçerik | Kaynak |
|---|---|---|
| `riemann-lean/rontgen-out/` | **Uzun (özgün) sürüm**: harita, altı okuma turu, export okuması, okuyucu simülasyonu, P01–P10 | `lean/src`, 175.187 dosya |
| `grh-lean/rontgen-out/` | **Kısa sürüm**: harita, altı okuma turu (`moduller/tur-n-….md`, `okunan.tsv`), iki okuyucu turu (`okuyucu-v1`, `okuyucu-v2`), pano | `lsernau/grh-lean` @ `72fead10`, `grh/` |
| `lean-karsilastirma/` (burası) | Yalnız ikisini yan yana koyan belgeler | iki yolun çıktıları; kendi bulgusu yok |

Kurallar:

1. Bir yolun notu ötekinin notuna atıf yapmaz; kanıt her zaman kendi kaynağının satırına bağlanır.
2. Karşılaştırma belgeleri iki yolun **donmuş** çıktılarına atıf yapar ve hangi turu karşılaştırdığını yazar.
3. "Aynı fikir" eşleşmeleri kavram düzeyindedir; ad düzeyinde ortak bildirim yalnız `Main.lean` ve `Statements.lean`
   (bkz. `ESLEME.md`).
4. Hiçbiri ispatın doğruluğu hakkında bir şey söylemez.

Belgeler:

- `ESLEME.md`: sonucun aynılığı, ad düzeyinde eşleşme, kavram tablosu.
- `KARSILASTIRMA-TUR1.md`: uzun sürümün açık soruları ↔ kısa sürüm okuma turu 1.
- `KARSILASTIRMA-TUR2.md`: "literatürden alınanlar", iki sürümde.
- `KARSILASTIRMA-TUR3.md`: boyut/bölünebilirlik, yer ağırlıkları, Euler sistemi.
- `KARSILASTIRMA-TUR4.md`: B teoremi (ikinci moment).
- `KARSILASTIRMA-TUR5.md`: ikinci momentin hesabı.
- `KARSILASTIRMA-OKUYUCU.md`: okuyucu turu, uzun P09 ↔ kısa v1.
- `KARSILASTIRMA-EGIM-GRAM.md`: kafes eğimleri (uzun) ↔ Gram determinantı ve çarpım formülü (kısa).
- `KARSILASTIRMA-VANDIVER-BOLUNEBILIRLIK.md`: kohomoloji sınırı ve bölünebilirlik kestirimleri; üç değişen parçanın özeti.
- `DEGISMEZ-KATMAN.md`: iki sürümde aynı kalan altı fikir; her biri iki sürümdeki karşılığı ve dayanağıyla.
- `degismez-katman-v1/`: yalnız soyut özeti (`OZ.md`) okuyan bir okuyucuyla sınama; sonuç `SONUC.md`.
- `degismez-katman-v2/`: aynı sınama, maddeler kaynak kodundan ham önermeler; sonuç `SONUC.md`.
