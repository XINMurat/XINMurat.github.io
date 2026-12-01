---
layout: evidence
title: "Pilot: ispat gövdelerinin matematik diline çevirisi (P5, P8, P9)"
lang: tr
---

# Pilot: ispat gövdelerinin matematik diline çevirisi (P5, P8, P9)

2026-12-01. [Çeviri](ISPAT-METNI.html) · [Lean adımları](LEAN-ADIMLARI.html) · [Adım kapsamı](ADIM-KAPSAMI.html) · [Adım denetimi](ADIM-DENETIMI.html)

Üç ispat (`New/Reduction/OneSidedBound.lean`): kalanın sınırı (S5), tam sayılarda x^(−1/2+6ε) (S8), gerçele geçiş (S9, iki yardımcı
lemmayla). Lean bu ispatları zaten denetledi; burada ölçülen yalnız açıklamanın sadakati.

**1. Çeviri:** 54 adım; 16'sı [tahmin] (otomatik taktiğin ara hedefi kaynakta yazmıyor), geri kalanı [kaynak] (have tipi, calc satırı).

**2. Kör adım kapsamı:** çeviriyi görmeyen bir model önce Lean'deki adımları listeledi (60), sonra çeviride aradı:
**54 korunmuş, 0 kısmen, 0 yanlış, 6 yok.** Altı "yok"un hepsi tek bir yardımcı lemmaya (`dvd_two_mul_succ_and_not_dvd_succ`,
satır 183–196) ait; o lemma çevirmene verilen kapsamda adıyla anılmamıştı. Kapsamdaki adımlarda kayıp yok.

**3. Tahminlerin denetimi:** 16 tahmin edilmiş ara hedeften 15'i Lean'deki gerçek hedefle uyuşuyor, 1'i kısmen (P9'da `gcongr`'in
y⁻¹ ≤ y^t yan hedefini nasıl kapattığı kaynakta görünmüyor), uyuşmayan yok.

**4. Cebirsel denetim (sympy ve sayısal örnekleme):** sınanabilir sekiz iddianın sekizi geçti. Yan bulgu: iki sabitin kaynağı
artık açık: 64φ(q₀) + 3'teki 3 = 1 + 2 (x₁ ölçeğindeki iki terim), 2C + 26'daki 26 = 13·2 (⌊y⌋ ≥ y/2'den).

## Ne gösteriyor
Bu ispatlar için, otomatik taktiklere rağmen, ispat gövdeleri yüksek sadakatle çevrilebiliyor: kapsamdaki adımların tamamı ve
tahminlerin 15/16'sı doğru. Otomatik taktiklerin yaptığı işler çoğunlukla basit (doğrusal aritmetik, üs karşılaştırması) ve bağlamdan
yeniden kurulabiliyor.

## Göstermediği
- Seçilen ispatlar ana zincirin en "elementer" kısmı: eşitsizlik zincirleri. Asıl zor ispatlar (ana eşitsizliğin, A/B/C teoremlerinin,
  ölçütün ispatı) yüzlerce satır, derin kütüphane lemmaları ve çok daha fazla otomasyon içeriyor; oradaki oran bilinmiyor.
- Lean çalıştırılmadı; ara hedefler kaynaktan ve bağlamdan kuruldu. "Uyuşuyor" kararları da bir modelin.
- Çeviri, kapsam ve tahmin denetimi aynı model ailesinden ayrı oturumlar; insan denetimi yok.
