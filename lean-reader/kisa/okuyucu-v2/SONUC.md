---
layout: evidence
title: "Kısa sürüm · okuyucu turu v2 — değerlendirme ve sonuç"
lang: tr
---

# Kısa sürüm · okuyucu turu v2 — değerlendirme ve sonuç

2026-11-29. [Protokol](PROTOKOL.html) · [Görevler](GOREVLER.html) · [Ölçütler](OLCUTLER.html) · [Cevaplar](CEVAPLAR.html)

Görevler ve ölçütler v1'in dondurulmuş dosyalarıyla bayt bayt aynı. Tur 1–5 notları v1'deki hash'lerle aynı; tek yeni
girdi tur 6. Girdi hash'leri cevaptan sonra doğrulandı: değişen yok. Okuyucunun bildirdiği okunan dosyalar paketle aynı.

## Q1–Q8

| Soru | v1 | v2 | Gerekçe (v2) |
|---|---|---|---|
| Q1 | 2 | 2 | `New.grh`, türetme, q₀/d₀ ile ölçüt |
| Q2 | 1 | **2** | Kutu seçimi, Laplace dönüşümünün kalıntısı, λ ≥ 0 ile işaret, Landau lemması; `primeRemainder_le` bağlantısı |
| Q3 | 1 | **2** | "Çift yok, tek asal d"; d ≡ 7 (mod 8), q₁ asallarının ayrışması; Λ_K ağırlığı; E = K(ζ) ve CM tipi |
| Q4 | 2 | 2 | rem, kovolüm/indeks, sadeleşen ana terim |
| Q5 | 1 | **2** | Theta (zincir, bölünebilirlik, ½ üssü), Galois (C'de bükmeler), geometri (Galois temsillerini üretmek), B harmonik analiz. Eksik: ölçütteki "ispat gövdeleri okunmadı" sınırı bu cevapta değil, Q7'de söylendi. |
| Q6 | 0* | 0* | Belgede yok (doğru sınır; bu sürümde 401 yok) |
| Q7 | 2 | 2 | — |
| Q8 | 2 | 2 | — |

**v2: 2, 2, 2, 2, 2, 0*, 2, 2.** v1: 2, 1, 1, 2, 1, 0*, 2, 2. Uzun yol P09: 2, 2, 2, 2, 1, 2, 2, 2.

## N1–N4

| Görev | D | K | B | S | Not |
|---|---|---|---|---|---|
| N1 | 2 | 2 | 2 | 2 | Sıra doğru; C'nin alt sınırını açıkça yazdı |
| N2 | 2 | 2 | 2 | 2 | v1 ile aynı sonuçlar; b² ≥ 8'i kendi çıkarımı olarak işaretledi |
| N3 | 2 | 2 | 2 | 2 | (b)'de "geçerlilik değil, etiketin anlamı etkileniyor" ayrımı |
| N4 | 2 | 2 | 2 | **1** | 2. madde "kısmen kuruluyor, kesin olarak açık": (i) ile (iii)'ü karıştırıyor; ölçüte göre S ≤ 1. v1 bu maddede temizdi. |

## Ne gösteriyor

- v1'in gösterdiği üç boşluk (Q2, Q3, Q5) tur 6 ile kapandı; üçü de 1'den 2'ye çıktı.
- **Q5, iki yolda da ilk kez 2.** Uzun yolda dokuz tur ve on adımlık plan boyunca 1'de kaldı.
- N4'te küçük bir gerileme: v2'nin okuyucusu bir maddede "açık" ile "kuruluyor"u birleştirdi. Farklı bir okuyucu örneği;
  tek koşumla bunun notlardan mı yoksa okuyucudan mı geldiği ayrılamaz.

## Ne göstermiyor

- Tur 6 bu sorulara göre yazıldı (ölçüte göre yazmak). Artış "notlar artık bu soruları taşıyor" demektir; okuma
  yönteminin ya da kısa sürümün daha anlaşılır olduğunu göstermez.
- Q5'in 2 olması Galois/theta **mekanizmasının ispatının** anlaşıldığı anlamına gelmez: notlar görevleri ve zinciri
  anlatıyor, ispat gövdeleri okunmadı.
- Tek model okuyucu, tek koşum; notları yazan, ölçütü koyan ve puanlayan aynı düzenleyici.
