---
layout: evidence
title: "Metin karşılaştırması v1 · protokol"
lang: tr
---

# Metin karşılaştırması v1 · protokol

Tarih: 2026-12-01. Soru: aynı okuyucu, aynı görevler; hangi metin sürümü daha iyi çıkarım sağlıyor?
- **Sürümler:** MATEMATIK.md (matematik metni, sürüm 2), REHBER.md (kısa rehber, sürüm 3), HAM-ONERMELER.md (aynı zincirin ham Lean
  önermeleri, docstring'leriyle; yerel, lisans nedeniyle yayımlanmaz).
- **Okuyucu:** üç sürüm için aynı model (sonnet), üç ayrı oturum; her biri yalnız kendi sürümünü görür.
- **Puanlama:** çift karşılaştırma, görev başına üç çift, toplam 15 karar. Cevaplar K, L, M diye adlandırılır; eşleme puanlamadan
  sonra açılır. İki kör puanlayıcı (opus, sonnet), ters sıralarla. Puanlayıcılar metin sürümlerini görmez; doğruluğu Lean kaynağında
  kontrol eder. (Cevaplardaki atıf biçimi sürümü ele verebilir; bu bir sınırdır.)
Görevleri metinlerin yazarı yazdı; okuyucu cevaplarından önce hash'lendi.
