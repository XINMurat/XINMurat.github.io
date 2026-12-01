---
layout: evidence
title: "Otomatik bağlam paketiyle çeviri (sürüm 3)"
lang: tr
---

# Otomatik bağlam paketiyle çeviri (sürüm 3)

2026-12-01. [Çeviri v3](ISPAT-METNI.html) · [Kör değerlendirme v3](ADIM-KAPSAMI.html) · [v1](../SONUC.html) · [v2](../v2/SONUC.html)

Bağlam paketi Röntgen'in `baglam_paketi.py` betiğiyle üretildi (113 ad; Lean'den kopya, yayımlanmaz). Talimatlar v2 ile aynı.
Çevirmen ve değerlendirici taze oturumlar; aynı 102 adımlık Lean listesi.

| Ölçüm | v1 (bağlamsız) | v2 (elle paket) | **v3 (otomatik paket)** |
|---|---|---|---|
| Kör adım kapsamı (102) | 99 K, 3 Ks | 101 K, 1 Ks | **101 K, 1 Ks** |
| Yanlış adım | 0 | 0 | 0 |
| Tahminler | 9/13 uyuşuyor | 25/33 | 9/12 |
| Dış lemma önermeleri | 8 uyuşuyor, 2 küçük fark, 5 verilmemiş | 30/32 | **33 uyuşuyor, 6 küçük fark, 0 bulunamadı (39)** |
| Bütünsel özet | 4/7 doğru | 7/8 | 3/5 doğru, 2 kısmen |
| Tanım formülleri | — | 9/9 | **13/13** |

**Okuma:** otomatik paket, adım kapsamında ve tanımlarda elle paket kadar iyi; dış lemmalarda daha geniş (39 lemma, hiçbiri eksik).
Bütünsel özet daha kısa ve daha az isabetli (3/5); paket yerel bilgiyi veriyor, "bu dosya bütünüyle ne yapıyor" sorusunu değil.
Sınırlar: oturum farkları; tek dosya; aynı model ailesi; insan denetimi yok.
