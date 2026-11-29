---
layout: evidence
title: "Değişmez katman sınaması v2: ham önermeler"
lang: tr
---

# Değişmez katman sınaması v2: ham önermeler

Tarih: 2026-11-29. v1'in zayıf noktası: eşleme maddelerini iskeleti yazan düzenleyici tek cümlelik özetler olarak yazmıştı.
v2'de maddeler kaynak kodundan **olduğu gibi** alınmış bildirimlerdir (ve varsa belge yorumları); düzenleyici yalnız seçti ve kesti.

- Okuyucu: konuşma geçmişini görmeyen yeni bir model oturumu; v1'in kayıtlarını görmez.
- Girdi: `OZ.md` (v1 ile bayt bayt aynı), `HAM.md` (12 ham parça, karışık sıra, dosya adı ve sürüm verilmeden), `GOREVLER.md`.
  Yasak: bu klasördeki `OLCUTLER.md` ve `ANAHTAR.json`, v1 klasörü, diğer tüm dosyalar, Lean kaynakları, web.
- Parçalar v1'in E1–E12'siyle aynı on iki adımdır (`ANAHTAR.json`: dosya, satır aralığı, dosya SHA-256). Altısı uzun, altısı kısa
  sürümden. Uzun sürümün parçalarında belge yorumu yok; kısa sürümünkilerde var. Bu asimetri bilerek korunmuştur: ölçülmek
  istenen biri de budur.
- Ölçüt cevaptan önce yazılır ve hash'lenir. Toplam ve sürüm başına doğru sayısı raporlanır.
- Sınırlar: tek model okuyucu, tek koşum; seçen ve puanlayan düzenleyici. Kesilen uzunluk ve seçilen satırlar ipucu taşıyabilir.
  Model önbilgisi yalıtılamaz.
