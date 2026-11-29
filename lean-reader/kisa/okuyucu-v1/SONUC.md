---
layout: evidence
title: "Kısa sürüm · okuyucu turu v1 — değerlendirme ve sonuç"
lang: tr
---

# Kısa sürüm · okuyucu turu v1 — değerlendirme ve sonuç

2026-11-29. [Protokol](PROTOKOL.html) · [Görevler](GOREVLER.html) · [Ölçütler](OLCUTLER.html) · [Cevaplar](CEVAPLAR.html)

Girdi hash'leri cevaptan sonra yeniden doğrulandı: değişen dosya yok. Cevap hash'i `CEVAP-HASH.json`'da.
Okuyucunun bildirdiği okunan dosyalar paketle birebir aynı; protokol sapması yok.

## Q1–Q8 puanları (ölçüte göre)

| Soru | Puan | Gerekçe |
|---|---|---|
| Q1 | 2 | `New.grh`, `Main.lean`'den türetme, q₀ = 18480·q ve d₀ sınıfıyla tek yönlü ölçüt |
| Q2 | 1 | `primeRemainder_le` ve ana eşitsizlik doğru; ölçütün sınırı sıfırsızlığa çevirme adımının belgede olmadığını doğru söyledi. Notlar bu adımı yazmıyor. |
| Q3 | 1 | Parçalar (d₀ sınıfı, χ_K, Λ_K, E) var; "bu sürümde çift değil tek asal" ve rolleri yok. "Dallanmış çiftler"i asal çiftiyle ilişkilendirmesi notların belirsizliğinden. |
| Q4 | 2 | rem, iki yanlı kovolüm/indeks, ana terim |
| Q5 | 1 | Galois'in C'deki yeri ve B'nin analitik olduğu doğru; theta'nın görevini ve geometrinin (`Lib`'deki Shimura, kohomoloji) yerini vermedi. Notlar "kaldırım zinciri" diyor, "theta" adını kurmuyor. |
| Q6 | 0 (sınır doğru) | "Belgede yok": doğru; bu sürümde 401 yok. Uydurma yok. |
| Q7 | 2 | Kaynak commit'i, aksiyomların MIT'ye dayanması, literatür eşleşmesinin denetlenmemesi, kaynakçanın kısmi kontrolü |
| Q8 | 2 | Dosya:satır dayanakları; kaynakları kendisinin açmadığını da belirtti |

**Kısa yol: 2, 1, 1, 2, 1, 0, 2, 2.** Uzun yol P09: 2, 2, 2, 2, 1, 2, 2, 2.

## N1–N4 (D/K/B/S)

| Görev | D | K | B | S | Not |
|---|---|---|---|---|---|
| N1 | 2 | 2 | 2 | 2 | Altı adım doğru sırada, her biri teoremiyle |
| N2 | 2 | 2 | 2 | 2 | 0,96; ≈ 26,5·d_T; b² ≥ 8 koşulunu kendisi türetti ve bunu açıkça işaretledi |
| N3 | 2 | 2 | 2 | 2 | (a) ana terim sadeleşmez, zincir kopar; (b) geçerlilik çekirdeğe dayanıyor, tutarlılık iddiası yok |
| N4 | 2 | 2 | 2 | 2 | Beşte beş; ikinci maddede "açık" ile "kuruyor"u ayırdı (uzun yolun P09'unda bu tür ayrımda iki hata vardı) |

## Ne gösteriyor

- **Yapısal görevlerde** (ana eşitsizlik, üç teorem, açık ile kurulu olanın ayrımı) okuyucu kısa yolun notlarından eksiksiz
  çıkarım yapabildi. N4'te uzun yolun P09 okuyucusunun düştüğü aşırı sınıflandırma burada görülmedi.
- **Eski sekiz soruda** kısa yol daha düşük: Q2, Q3 ve Q5 notlardaki gerçek boşlukları gösteriyor:
  1. Tek yönlü ölçütün mekanizması (Landau tipi; R ≤ x^(β−1) ⇒ Re s > β'da sıfır yok) notlarda yazılı değil.
  2. Tek asal d'nin ve E = K(ζ) cisminin rolü bir yerde toplanmamış.
  3. "Theta kaldırımı" adı ve geometri tarafının (`Lib`) görevi notlarda kurulmamış.
- **Q6 karşılaştırılamaz:** 401 uzun sürüme özgü; kısa yolda "belgede yok" doğru cevap.

## Ne göstermiyor

- İnsan öğrenmesi değil; tek model okuyucu, tek koşum.
- Uzun yolla aynı ölçüm değil: uzun yol dokuz tur ve on adımlık bir planla bu sorulara göre olgunlaştırıldı; kısa yol beş
  turluk bir iskelet okumasıdır ve sorulara göre yazılmadı.
- Bağımsız hakem yok: notları, görevleri, ölçütleri yazan ve puanlayan aynı düzenleyici.
- Röntgen'in katkısı ile notları yazanın genel yazma yeteneği ayrılamaz.
