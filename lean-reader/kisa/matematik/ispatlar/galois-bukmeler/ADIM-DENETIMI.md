---
layout: evidence
title: "Adım denetimi (adim_denetimi.py)"
lang: tr
---

# Adım denetimi (adim_denetimi.py)

| Adım | Sonuç | Not |
|---|---|---|
| Σ v_l(n)·log l = log n | geçti | 500 rastgele n ≤ 10¹²; T ⊆ supp için ≤ |
| T ⊆ asallar: Σ_{l∈T} v_l(n)·log l ≤ log n | geçti | kısmi toplam |
| Lemma 1: β ≤ β' ⇒ exp(−dim·r·β') ≤ exp(−dim·r·β) | geçti | monotonluk; 1000 örnek |
| defectBound toplamının dağılması | geçti | doğrusal toplam (sembolik) |

Not: defectBound ve clearingBound'un açık formülleri bu dosyada yazmıyor; dağılma denetimi çevirinin verdiği biçime göre.
