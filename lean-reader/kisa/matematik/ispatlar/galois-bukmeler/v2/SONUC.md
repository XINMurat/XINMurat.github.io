---
layout: evidence
title: "İyileştirme deneyi: Galois/Selmer dosyası, tanımlar verilerek yeniden çeviri"
lang: tr
---

# İyileştirme deneyi: Galois/Selmer dosyası, tanımlar verilerek yeniden çeviri

2026-12-01. [Çeviri v2](ISPAT-METNI.html) · [Kör değerlendirme v2](ADIM-KAPSAMI.html) · [Sürüm 1](../SONUC.html)

Değişiklik: çevirmene dosyanın çağırdığı 11 tanımın açık formülleri verildi (yerel bağlam paketi, Lean'den kopya; yayımlanmaz);
her dış lemmanın önermesini bulmak zorunlu kılındı; özetin her iddiası lemma ve satırla desteklenecekti. Çevirmen ve değerlendirici
taze oturumlar; önceki sürümü görmediler. Lean adım listesi (102 adım) iki sürümde aynı.

| Ölçüm | Sürüm 1 | **Sürüm 2 (tanımlarla)** |
|---|---|---|
| Çeviri adımı / [tahmin] | 101 / 13 | 122 / 33 |
| Kör adım kapsamı (102) | 99 K, 3 Ks, 0 H | **101 K, 1 Ks, 0 H** |
| Tahminler | 9 uyuşuyor, 2 kısmen, 2 anlaşılamıyor (13) | 25 uyuşuyor, 6 kısmen, 2 anlaşılamıyor (33) |
| Dış lemma önermeleri | 8 uyuşuyor, 2 küçük fark, 5 verilmemiş | **30 uyuşuyor, 1 yanlış "bulunamadı", 1 Mathlib** (32) |
| Bütünsel özet | 7 iddia: 4 doğru, 2 kısmen, 1 doğrulanamaz | **8 iddia: 7 doğru, 1 kısmen** |
| Tanım formülleri | — (verilmemişti) | **9/9 doğru** |

**Düşüş büyük ölçüde kapandı.** Tanımlar verilince kısmen adımlar 3'ten 1'e indi, verilmemiş dış lemmalar kalmadı (30/32 uyuşuyor), özet
4/7'den 7/8'e çıktı. Tahmin sayısı arttı (13 → 33) çünkü çevirmen tanımları açarak daha çok iç adım yazdı; oran olarak isabet
benzer (%69 → %76 tam uyuşma), "anlaşılamıyor" sayısı değişmedi (2).

**Tek hata:** çevirmen bir dış lemmayı (`denominatorError_eq_natCast`) "bulunamadı" diye işaretledi; değerlendirici onu
`TraceRelations.lean:113`'te buldu. Grep sınırı, uydurma değil.

**Okuma:** sadakatteki düşüşün nedeni çevirmenin yeteneği değil bağlam eksikliğiydi. Röntgen'in bildirim haritası her dosyanın çağırdığı
tanımları ve lemmaları zaten biliyor; bu bağlam paketi otomatik üretilebilir.

**Sınırlar:** iki sürüm farklı oturumlarca çevrildi ve değerlendirildi; farkın bir kısmı oturum farkı olabilir. Tek dosya. Modeller aynı
aileden; insan denetimi yok; Lean çalıştırılmadı.
