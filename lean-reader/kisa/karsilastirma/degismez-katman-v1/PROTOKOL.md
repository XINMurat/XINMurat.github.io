---
layout: evidence
title: "Değişmez katman sınaması v1"
lang: tr
---

# Değişmez katman sınaması v1

Tarih: 2026-11-29. Soru: iki biçimlendirmeden çıkarılan altı fikirlik soyut iskelet (`OZ.md`), hiçbir sürüme özgü ad görmeyen bir
okuyucuya ispatı açıklıyor mu, ve okuyucu iki sürümün somut adımlarını bu iskelete doğru yerleştirebiliyor mu?

- Okuyucu: konuşma geçmişini görmeyen yeni bir model oturumu. Önceki okuyucuların hiçbir kaydını görmez.
- Girdi: yalnız `OZ.md` ve `GOREVLER.md`. Lean kaynakları, iki yolun tüm notları, `DEGISMEZ-KATMAN.md`, bu klasördeki
  `OLCUTLER.md` ve web yasak. Hash'ler `GIRDI-HASH.json`'da, cevaptan önce.
- Görevler: Q1–Q8 (önceki turlarla aynı metin); E1–E12 (somut adımı fikre yerleştirme; adımlar iki sürümden karışık, hangi
  sürümden geldikleri söylenmez); T1–T3 (iskeletten çıkarım).
- Puanlama: Q 0/1/2; E doğru/yanlış (toplam 12 üzerinden); T için D/K/B/S 0/1/2. Ölçütler cevaptan önce yazılır, hash'lenir.
- Sınırlar: tek model okuyucu, tek koşum; iskeleti, görevleri ve ölçütleri yazan ve puanlayan aynı düzenleyici. E'deki
  açıklamalar düzenleyicinin yazdığı tek cümlelik özetlerdir; okuyucu kaynak adlarını değil bu özetleri eşler. Model önbilgisi
  (Stepanov–Bombieri, Arakelov geometrisi) yalıtılamaz.
- OZ.md'de 401 sabiti yok; Q6 için "belgede yok" doğru sınırdır.
