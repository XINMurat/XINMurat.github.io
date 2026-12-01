---
layout: evidence
title: "Teorem C dosyası (`New/Determinant/Twist/LongForms.lean`)"
lang: tr
---

# Teorem C dosyası (`New/Determinant/Twist/LongForms.lean`)

2026-12-01. [Çeviri](ISPAT-METNI.html) · [Lean adımları](LEAN-ADIMLARI.html) · [Adım kapsamı](ADIM-KAPSAMI.html) · [Adım denetimi](ADIM-DENETIMI.html)

Dosyadaki yedi lemma/teorem: Teorem C (`integral_forms_long`), Galois tarafının bükmeleri sağladığı lemma
(`exists_hasSmallRatios_heightLe_liftDeterminant_div`) ve beş yardımcı. Protokol öncekilerle aynı; dış lemmaların gövdeleri kapsam dışı.

| Ölçüm | Elementer (P5, P8, P9) | Ana eşitsizlik | Teorem C dosyası |
|---|---|---|---|
| Çeviri adımı / [tahmin] | 54 / 16 | 34 / 4 | 65 / 12 |
| Kör adım kapsamı | 54 K, 0 H | 40 K, 1 Ks, 0 H | **49 K, 0 Ks, 0 Y, 0 H** |
| Tahminlerin uyuşması | 15/16 + 1 kısmen | 3/4 + 1 kısmen | **12/12** |
| Dış lemma önermeleri | — | 8/9 + 1 küçük fark | 16/19 + 1 küçük fark, 2 doğrulanamadı |
| Cebirsel denetim | 8/8 | 5/5 + 1 elle | 4/4 + 1 elle |

**Okuma:** üç ölçümde de adım düzeyinde yanlış çeviri yok. Teorem C dosyası da bir "montaj": ağır iş Galois tarafında (bükmelerin
varlığı) ve kafes lemmalarında. Dosyanın kendi gövdeleri yükseklik ve hacim hesaplarından oluşuyor. Sembolik denetimde mainAmount = m·k·dirAmt
teriminin m kaldırım üzerinden toplanarak kurulduğu görüldü; ana eşitsizlikte sadeleşen ana terimin kaynağı bu.

**Sınırlar:** iki dış lemmanın (`IsRegularFamily.toHasSmallRatios`, `HeightLe.mono/mul/pow/prod`) bildirimi grep ile bulunamadı;
önerme karşılıkları doğrulanmadı. Adım sayıları farklı (çevirmen 65, kör sayım 49): çevirmen bazı taktik bloklarını birden çok adıma
böldü. Galois tarafının iç ispatları (Selmer, tek Sha, Galois temsilleri) okunmadı. Lean çalıştırılmadı; modeller aynı aileden;
insan denetimi yok.
