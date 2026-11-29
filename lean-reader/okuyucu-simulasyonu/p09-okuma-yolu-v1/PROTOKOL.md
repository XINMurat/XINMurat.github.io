---
layout: evidence
title: "P09 · Tek okuma yolu için yeni okuyucu referansı (v1)"
lang: tr
---

# P09 · Tek okuma yolu için yeni okuyucu referansı (v1)

Tarih: 2026-11-29. Eski Q1–Q8 serisi, tur 1–9 ve altı görevli A/B deneyi değiştirilmez.

## Okuyucu

Konuşma geçmişini görmeyen tek bir model oturumu (alt ajan). Tek örnekli bir referans ölçümüdür; insan, bağımsız hakem ya da istatistiksel bir örneklem değildir. Model önbilgisi yalıtılamaz. Belge dışı doğru bir cevap bu yüzden belge dayanağı puanı (B) alamaz.

## Girdi paketi (dondurulmuş)

Okuyucu yalnız şu dosyaları okuyabilir:
- `yol-plani/OKUMA-YOLU.md` (ana belge)
- ana belgenin bağlantı verdiği `yol-plani/P01…P07` belgeleri
- `moduller/ev-sahibi.md`
- `lean-export/SOZLUK.md`

Lean kaynakları, export verisi, diğer okuyucu turları, puanlar ve bu klasördeki `OLCUTLER.md` yasak. Okuyucu web'e çıkmaz. Hash'ler `GIRDI-HASH.json` dosyasında; cevaptan önce yazılır.

## Görevler

[GOREVLER.md](GOREVLER.html): eski sekiz soru (Q1–Q8, karşılaştırılabilirlik için) ve planın önceden seçtiği dört görev türü (N1–N4):
- **N1:** kendi sözcükleriyle açıklama,
- **N2:** yeni sayılara uygulama,
- **N3:** kaldırılan bir varsayımda neyin bozulduğu,
- **N4:** kaynakta bilinmeyeni ayırma.

## Puanlama

[OLCUTLER.md](OLCUTLER.html), cevaplardan önce yazılır ve hash'lenir. Q1–Q8, önceki serinin 0/1/2 içerik ölçeğiyle puanlanır. N1–N4, A/B deneyindeki dört boyutla puanlanır: D doğruluk, K koşullar, B belge dayanağı, S sınır; her biri 0/1/2. Toplam veya yüzde verilmez. Puanlayan düzenleyicidir; okuma yolunu yazan da odur. Bu bir çıkar çatışmasıdır ve sonuçta açıkça yazılır.

## Kurallar

- Görevler ve ölçütler cevaptan sonra değiştirilmez.
- Yanlış ya da eksik cevaplar düzeltilmez, olduğu gibi korunur.
- Okuyucuya ikinci bir şans verilmez. Takip sorusu sorulursa ayrı kaydedilir ve puana katılmaz.
- Sonuç bir insanın öğrenme başarısı, zaman tasarrufu ya da genellenmiş bir başarı oranı olarak sunulmaz.
