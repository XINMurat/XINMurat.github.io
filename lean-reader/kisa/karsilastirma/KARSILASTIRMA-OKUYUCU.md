---
layout: evidence
title: "Karşılaştırma: okuyucu turu — uzun yol P09 ↔ kısa yol v1"
lang: tr
---

# Karşılaştırma: okuyucu turu — uzun yol P09 ↔ kısa yol v1

Uzun: `riemann-lean/rontgen-out/okuyucu-simulasyonu/p09-okuma-yolu-v1/SONUC.md`.
Kısa: `grh-lean/rontgen-out/okuyucu-v1/SONUC.md`. Aynı sekiz soru metni, aynı 0/1/2 ölçeği; ölçütler her yolun
kendi kaynağına göre yazıldı ve cevaptan önce hash'lendi.

| Soru | Uzun (P09) | Kısa (v1) | Kısa (v2, tur 6 sonrası) | Fark neden |
|---|---|---|---|---|
| Q1 hedef ve RH'ye geçiş | 2 | 2 | 2 | — |
| Q2 sınır → sıfırsızlık | 2 | 1 | 2 | Kısa notlar tek yönlü ölçütün mekanizmasını yazmıyor |
| Q3 asal(lar) ve yardımcı cisim | 2 | 1 | 2 | Uzun yolda P04 bu soruya ayrıldı; kısa notlarda tek asal ve E'nin rolü dağınık |
| Q4 sınırlanan büyüklük | 2 | 2 | 2 | — |
| Q5 Galois/theta/geometri | 1 | 1 | 2 | Farklı nedenle: uzun yolda **yer** bulunamamıştı; kısa yolda yer ve zincir var, theta ve geometrinin görevi adlandırılmamış |
| Q6 401 | 2 | 0* | 0* | *Kısa sürümde 401 yok; "belgede yok" doğru sınır |
| Q7 doğrulama sınırı | 2 | 2 | 2 | — |
| Q8 dayanağa dönüş | 2 | 2 | 2 | — |

| Yeni görevler | Uzun (P09) | Kısa (v1) |
|---|---|---|
| N1–N3 | dördü de yeterli | dördü de yeterli |
| N4 açık/kurulu ayrımı | beşte üç (iki aşırı sınıflandırma) | beşte beş |

Görevler iki yolda farklı içerikte (N1–N4 her yolun kendi zincirine göre yazıldı); yalnız biçim aynı.

## Okuma emeği

| | Uzun yol | Kısa yol |
|---|---|---|
| Okunan kaynak satırı | ~1.200 | 1.322 |
| Kodun payı | %0,007 | %0,28 |
| Tur / plan | 9 okuyucu turu + P01–P10 | 5 okuma turu, ilk okuyucu turu |

## Ne söylüyor

- Q5'te iki yol aynı puanı alıyor ama boşluk farklı: kısa yol Galois tarafının **nerede ve hangi zincirle** girdiğini
  gösterdi (C → bükmeler → Selmer → Ribet → tek sınıf sınırı); eksik olan yalnız adlandırma ve görev ayrımı.
  Bu, kısa sürüme geçişin asıl kazancı.
- Q2 ve Q3'teki düşüş notların eksikliği, kısa sürümün değil: ikisi de kısa sürümün belge yorumlarında var
  (`Criterion.lean` başlığı, `FieldsAndPlaces`), notlara geçirilmedi. Bir sonraki tur bunları kapatabilir.

## Ne söylemiyor

- İki ispattan birinin daha anlaşılır olduğunu ya da okuyucuların bir yoldan daha iyi öğrendiğini. Tek model okuyucu,
  tek koşum, aynı düzenleyici; iki yol eşit olgunlukta değil.

## v2 güncellemesi (tur 6 sonrası)

Tur 6, v1'in gösterdiği üç boşluğa (tek yönlü ölçüt, d ve E'nin rolü, theta ve geometrinin görevi) göre yazıldı; aynı
dondurulmuş görev ve ölçütlerle yeni bir okuyucu: **2, 2, 2, 2, 2, 0*, 2, 2**. Q5 iki yolda ilk kez 2. N4'te bir maddede
sınır karışıklığı (S = 1). Artış ölçüte göre yazılmış bir notun sonucudur; bkz. `grh-lean/rontgen-out/okuyucu-v2/SONUC.md`.
