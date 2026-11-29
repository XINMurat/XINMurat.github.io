---
layout: evidence
title: "Karşılaştırma: boyut/bölünebilirlik ve Euler sistemi — uzun sürüm ↔ kısa sürüm tur 3"
lang: tr
---

# Karşılaştırma: boyut/bölünebilirlik ve Euler sistemi — uzun sürüm ↔ kısa sürüm tur 3

Uzun yol: gain/tau ve formal grup notları, `lw` yer ağırlıkları (`riemann-lean/rontgen-out/okuyucu-simulasyonu/yol-plani/`).
Kısa yol: `grh-lean/rontgen-out/moduller/tur-3-bukmeler-ve-a-teoremi.md`.

| Konu | Uzun sürüm | Kısa sürüm, tur 3 | Eşleşme |
|---|---|---|---|
| Boyut ile bölünebilirlik | gain/tau adayları, formal grup nicelikleriyle karşılaştırma | `jetSize` (log j! + j·log(M/Ω)) − `primeSum` (Λ_K ağırlıklı); ana terim `mainAmount` | Aynı ilke (Chebyshev); nicelikler adla eşleşmiyor |
| Yer ağırlıkları | `lw` normalizasyonu | `D.weight σ` (b-yerlerinde b, ötekilerde a/x₁); `primeSum` içinde κ(−νσ) | Muhtemel karşılık; doğrulanmadı |
| Formal grup | Okuma rotasında vardı | `New/Derivatives/FormalGroup` klasörü var; bu turda okunmadı | Açık |
| Euler sistemi / tek sınıflar | Okunmadı (Q5) | `exists_length_shaOdd_le`: sonlu düzeyde açık boyutlu üst sınır; Iwasawa ana sanısının zayıf biçimi; Ribet yönteminin sabitine giriyor | Yalnız kısa sürümde görüldü |
| Bükmelerin seçimi | Okunmadı | Selmer uzunluğu + L-değeri oranlarının değerlemesi; Greenberg–Wiles sayımı | Yalnız kısa sürümde görüldü |
| Okunan satır (birikimli) | ~1.200 | 991 (%0,2) | |

## Ne söylüyor

- Boyut/bölünebilirlik ilkesi iki sürümde de var; kısa sürümde tek bir tanım çiftine (`jetSize`, `primeSum`) inmiş ve
  Rubinstein özetinin Adım 5–7'siyle birebir aynı dille yazılmış.
- Euler sistemi tarafında kısa sürüm, tur 2'deki örüntüyü tekrar gösteriyor: literatürdeki güçlü teorem (Mazur–Wiles)
  yerine sonlu düzeyde, açık sabitli daha zayıf bir sınır ispatlanmış.

## Ne söylemiyor

- Uzun sürümdeki gain/tau ve `lw` notlarının bu tanımların aynısı olduğunu. Ad düzeyinde ortak bildirim yok;
  eşleşme yalnız kavramsal ve doğrulanmadı.
