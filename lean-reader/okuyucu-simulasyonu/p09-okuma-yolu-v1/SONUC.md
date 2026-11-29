---
layout: evidence
title: "P09 sonucu"
lang: tr
---

# P09 sonucu

2026-11-29. [Protokol](PROTOKOL.html) · [Görevler](GOREVLER.html) · [Ölçütler](OLCUTLER.html) · [Cevaplar](CEVAPLAR.html) · [Değerlendirme](DEGERLENDIRME.html)

## Ne ölçüldü

Konuşma geçmişini görmeyen tek bir model okuyucu, dondurulmuş tek okuma yolu paketini ([OKUMA-YOLU.md](../yol-plani/OKUMA-YOLU.html) ve bağlı belgeleri) okudu. Eski sekiz soruyu ve dört yeni görevi cevapladı. Görevler ve ölçütler cevaptan önce hash'lendi. Girdi hash'leri cevaptan sonra yeniden doğrulandı ve değişmemişti.

## Sonuç

- **Eski sekiz soru:** `2, 2, 2, 2, 1, 2, 2, 2`. Tarihsel seriden (`2, 2, 1, 2, 1, 2, 2, 2`) tek fark **Q3: 1 → 2**. Dokuz tur boyunca kıpırdamayan iki sorudan biri ilk kez değişti. **Q5 hâlâ 1**: okuyucu, belgenin Galois/theta mekanizmasını açıklamadığını doğru belirtti.
- **Yeni görevler:** N1, N2 ve N3'te dört boyutun hepsi yeterli.
  - Yeni sayılarla üç hesap doğru.
  - "401 zorunlu mu?" sorusunda okuyucu ölçütten de ince bir ayrım yaptı.
  - N4'te ayrım beşte üç: iki maddede "açık" ile "reddediyor"u karıştırdı. Bunlardan biri (sıfırsız kutu) gerçek bir aşırı sınıflandırma. Diğeri büyük ölçüde benim görev ifademin belirsizliğinden kaynaklanıyor.

## Bu sonuç neyi göstermez

- **İnsan öğrenmesi değil.** Tek bir model okuyucu, tek bir koşum. Stokastik fark ve model önbilgisi ayrılamaz.
- **Tarihsel seriyle aynı ölçüm değil.** Eski puanlar aynı yazarın makalesinden, bu puanlar ayrı bir okuyucunun cevaplarından kodlandı. Q3'teki değişim "belge artık bunu taşıyor ve bir okuyucu aktarabiliyor" demek; "okuyucular daha iyi öğreniyor" demek değil.
- **Bağımsız hakem yok.** Okuma yolunu, görevleri, ölçütleri yazan ve puanlayan aynı düzenleyici.
- **Protokol sapması:** okuyucu iki ek P01 notu okudu; bir atıfta kullandı. Puanlar etkilenmedi, ama paket sınırı tam korunmadı.
- **Nedensel bir skill etkisi değil.** Belgeyi yazanın genel yazma yeteneği ile Röntgen çıktılarının katkısı ayrılamaz.

## Sonraki adım için

- **P10:** okuyucunun cevaplarından ve okuma yolundan bir makale yazılıp dondurulmalı; sonra üç tabanla ayrı ayrı karşılaştırılmalı.
- **Görev düzeltmesi:** N4'ün dördüncü maddesi bir sonraki sürümde soru olarak sorulmalı.
- **P11:** gerçek bir insan okuyucu. Bu sonucun bir insana taşınıp taşınmadığını ancak o gösterir.
