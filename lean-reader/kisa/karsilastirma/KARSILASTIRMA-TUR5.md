---
layout: evidence
title: "Karşılaştırma: ikinci momentin hesabı — uzun sürüm ↔ kısa sürüm tur 5"
lang: tr
---

# Karşılaştırma: ikinci momentin hesabı — uzun sürüm ↔ kısa sürüm tur 5

Kısa yol: `grh-lean/rontgen-out/moduller/tur-5-ikinci-momentin-hesabi.md`.

| Konu | Uzun sürüm | Kısa sürüm, tur 5 |
|---|---|---|
| İkinci moment / doldurma | Okunmadı | Moments.lean'de dört sınır; açılım + ana terim + kalan terimler |
| Elek kestirimi | Okunmadı | Tek yönlü Poisson toplaması (`GlobalSieve`); özetin "Poisson summation supplies the sieve estimate" cümlesiyle örtüşüyor |
| Siegel formülü | Okunmadı | Üst sınır olarak kullanılıyor (`SiegelTopBound`) |
| Okunan satır (birikimli) | ~1.200 | 1.322 (%0,28) |

## Ne söylüyor

- Rubinstein özeti, kısa sürümün özgün sürümdeki bazı argümanları değiştirdiğini söylüyor; bunlardan biri elek
  kestirimi ("Poisson summation supplies the sieve estimate"). Kısa sürümde Poisson toplaması tam bu yerde görüldü.
  Uzun sürümde elek kestiriminin nasıl yapıldığı okunmadığı için **neyle değiştirildiği** bu iki yoldan çıkarılamaz.
- Kısa sürümde okunan satır artık uzun sürümünkünü geçti (1.322'ye ~1.200), ama kısa sürüm 36 kat küçük; oran
  olarak %0,28'e %0,007.

## Ne söylemiyor

- Uzun sürümün B karşılığının ne olduğu. Bu tur için uzun sürümde karşılaştırılacak bir okuma yok; tablo bunu
  açıkça "okunmadı" diye gösteriyor.
