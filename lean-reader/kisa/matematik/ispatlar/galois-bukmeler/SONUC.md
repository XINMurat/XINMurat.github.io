---
layout: evidence
title: "Galois/Selmer tarafı: bükmelerin varlığı (`New/Congruences/FitTwistsExist.lean`)"
lang: tr
---

# Galois/Selmer tarafı: bükmelerin varlığı (`New/Congruences/FitTwistsExist.lean`)

2026-12-01. [Çeviri](ISPAT-METNI.html) · [Lean adımları](LEAN-ADIMLARI.html) · [Adım kapsamı](ADIM-KAPSAMI.html) · [Adım denetimi](ADIM-DENETIMI.html)

Teorem C'nin istediği bükmeleri kuran dosya (535 satır, 19 lemma): Selmer uzunlukları, payda sınırları, tek sınıflar, Hecke
polinomlarıyla kaldırımlar. Montaj olmayan ilk dosya. Protokol öncekilerle aynı; dış lemmaların gövdeleri kapsam dışı.

| Ölçüm | Elementer | Ana eşitsizlik | Teorem C | **Galois/Selmer** |
|---|---|---|---|---|
| Çeviri adımı / [tahmin] | 54 / 16 | 34 / 4 | 65 / 12 | 101 / 13 |
| Kör adım kapsamı | 54 K | 40 K, 1 Ks | 49 K | **99 K, 3 Ks, 0 Y, 0 H** |
| Tahminler | 15 + 1 kısmen | 3 + 1 kısmen | 12/12 | **9 uyuşuyor, 2 kısmen, 2 anlaşılamıyor** |
| Dış lemma önermeleri | — | 8/9 + 1 | 16/19 + 1 | **8 uyuşuyor, 2 küçük fark, 5 verilmemiş** |
| Özet iddiaları | — | — | — | **7: 4 doğru, 2 kısmen, 1 doğrulanamaz, 0 yanlış** |
| Aritmetik denetim | 8/8 | 5/5 + 1 | 4/4 + 1 | 4/4 |

**Sadakat düşmeye burada başlıyor, ama yanlışa dönmeden.** Adımların %97'si tam; hiç yanlış adım yok. Düşüş üç yerde:
1. **Tanımları dosya dışında olan nesneler:** denominatorError, clearingBound ve HasDenominatorsLe'nin açık formülleri bu dosyada yok;
   çeviri onları çıkarımla kuruyor (3 "kısmen" ve 2 "anlaşılamıyor" tahminin hepsi bu türden).
2. **Önermesi verilmeyen dış lemmalar:** beş grup için çeviri önerme yazmamış; iki dış lemmada hipotez düşmüş (lift ayarı, imge koşulu).
3. **Bütünsel özet:** sonluluğun yeri yanlış lemmaya atfedilmiş; "kısa Selmer ⇒ küçük paydalar" mekanizması bu dosyada değil, çağrılan
   bir lemmada. Yerel adımlar doğru, büyük resim kısmen.

**Okuma:** model ispat gövdesini yerel olarak güvenilir biçimde çeviriyor; zorluk, anlamı dosya sınırının ötesinde duran nesnelerde ve
"bu dosya bütünüyle ne yapıyor" özetinde başlıyor. Bir sonraki iyileştirme, çevirmene çağrılan tanımların açık formüllerini vermek.

**Sınırlar:** yalnız bu dosya; Galois temsillerinin, Selmer sayımının ve tek Sha sınırının kendi dosyaları okunmadı. Lean çalıştırılmadı;
modeller aynı aileden; insan denetimi yok.
