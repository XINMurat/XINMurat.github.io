---
layout: evidence
title: "Zor ispat: ana eşitsizlik (`star_inequality`)"
lang: tr
---

# Zor ispat: ana eşitsizlik (`star_inequality`)

2026-12-01. [Çeviri](ISPAT-METNI.html) · [Lean adımları](LEAN-ADIMLARI.html) · [Adım kapsamı](ADIM-KAPSAMI.html) · [Adım denetimi](ADIM-DENETIMI.html)

`New/Reduction/MainInequality.lean:87–157`; ispat dokuz büyük lemmayı çağırıyor (A, B, C teoremleri, kafes ve Hadamard sınırları).
Protokol önceki pilotla aynı. Lemmaların iç ispatları kapsam dışı.

| Ölçüm | Elementer pilot (P5, P8, P9) | Ana eşitsizlik |
|---|---|---|
| Çeviri adımı / [tahmin] | 54 / 16 | 34 / 4 |
| Kör adım kapsamı | 54 K, 0 Ks, 0 H (kapsam içinde) | 40 K, 1 Ks, 0 Y, 0 H (41 adım) |
| Tahminlerin uyuşması | 15/16 + 1 kısmen | 3/4 + 1 kısmen |
| Lemma önermelerinin çevirisi | — | 8/9 uyuşuyor, 1 küçük fark |
| Cebirsel denetim | 8/8 | 5/5 sembolik + 1 elle |

**Beklenenin tersine, zor ispatın gövdesi daha kolay çevrildi.** Neden: gövde, ağır işi dokuz lemmaya bırakan kısa bir "montaj"; kendi
içinde yalnız doğrusal birleşimler ve büyüklük karşılaştırmaları var, otomasyon payı daha az (4/34). Zorluk gövdede değil, çağrılan
lemmaların içinde. Ana adım (22) sembolik olarak doğrulandı: Teorem C ile ana terim sınırının doğrusal birleşimi dev ana terim M'yi
tam sadeleştiriyor ve n·m·rem ≤ dim·(4·loss + 2·indexPerDim) bırakıyor; MainInequality'nin başındaki "ana terim sadeleşir"
iddiasının hesapla karşılığı bu.

**Tek "kısmen":** bir nicelemede Lean "her g ∈ D.chosenGL" diyor, çeviri "her g ∈ GL": seçilmiş alt küme kayboluyor.

**Göstermediği:** dokuz lemmanın ispatları (Teorem A, B, C ve kafes sınırları) okunmadı; asıl zorluk orada ve oranları bilinmiyor.
Lean çalıştırılmadı; modeller aynı aileden; insan denetimi yok.

**Sonraki aday:** çağrılan lemmalardan birinin gövdesi, örneğin Teorem C (`integral_forms_long`).
