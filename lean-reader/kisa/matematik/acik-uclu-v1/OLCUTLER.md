---
layout: evidence
title: "Açık uçlu tur v1 · puanlama ölçütleri (okuyucuya gösterilmez)"
lang: tr
---

# Açık uçlu tur v1 · puanlama ölçütleri (okuyucuya gösterilmez)

Okuyuculardan önce yazıldı ve hash'lendi. Her görev 0–4. **Kesinti:** metinden yanlış olduğu gösterilebilen ve "tahmin/doğrulanamaz"
diye işaretlenmemiş her iddia −1 (görev başına en fazla −2, en az 0).

**O1.** +2: S4'ü (ana eşitsizlik; metin yalnız sonucunu veriyor, A/B/C teoremleri ve ispatı yok) ya da S1'i (derin analitik ölçüt;
ispatı yok) seçip "ispatı metinde yok, bütün zincir ona dayanıyor" gerekçesiyle savunmak. +1: ikinci adayı da gerekçeli vermek
(S1/S4'ten öteki, ya da S6'nın varlığı). +1: zayıflığı somutlaştırmak (ör. S4'teki "rem" tanımlanmamış; S5'e geçişte kullanılan
ilişkiler metinde yok ama Parça A'da görülüyor). S2/S3 gibi tanım niteliğindeki koşulları en zayıf seçmek: en fazla 1.

**O2.** Doğru sınıflandırmalar: 1/100 türetilmiş ((log b)^100 ≤ x ve log b ≈ x^ε'dan; ama 100'ün kendisi keyfi), 1/6 türetilmiş
((log x₁)^6 ≤ log b'yi tam karşılıyor; 6 ise S5'teki log⁶ b'den), 10⁶ keyfi ama büyük olmalı, 64 türetilmiş (2⁶), 18480 metinden
anlaşılamıyor (yalnız 8 | q₀ ve d₀ koşulları kısmen açıklar), 100 keyfi (ε aralığını belirler), 2 (m'nin 2 kuvveti) keyfi/teknik ya da
anlaşılamıyor. +1 her iki doğru sınıflandırma için (en fazla +3); +1 en az bir "anlaşılamıyor" dürüstlüğü (özellikle 18480).

**O3.** +1: S9'un yalnız S8'in büyük tam sayılardaki halinden doğrudan çıkmadığını kabul. +2: geçişi önermek: y için ⌊y⌋ ile
R(y) ile R(⌊y⌋) farkını sınırlamak; sabiti ε'u küçülterek ya da büyük y'de y^δ ile emmek (kaynak böyle yapıyor:
`OneSidedBound.lean:215-222`, ⌊y⌋ ve 2C + 26 ≤ y^δ). +1: farkın sınırlandığının metinden doğrulanamadığını söylemek. "Boşluk ölümcül"
demek: en fazla 1.

**O4.** +2: gerçek bir gizli bağımlılık; kabul edilenler: c sabitinin varlığı (R → 0; aritmetik dizilerde asal sayı teoremi), x₁
ölçeğindeki R terimlerinin küçüklüğü (S8'deki "+3"), S6'daki verinin varlığı için gereken asalların/cisimlerin varlığı (ör. Parça B'deki
N, Parça C'deki ranklar), S1'de bükülmüş sıfırı olmayan d'nin varlığı. +1: neden gerekli olduğunun zincirdeki yerini göstermek.
+1: metinde gerçekten yazmadığını doğru tespit (metinde yazanı "gizli" saymak: 0).

**O5.** +1 her somut ve isabetli hedef için (en fazla +3): S4'ün ispatı / A, B, C teoremleri; S1'in ispatı (kalıntı, Landau);
toplam kalan ve R arasındaki eşitlik (Parça A'daki `totalRemainder_eq`); S6'nın varlık ispatı; m'nin üst sınırının kullanıldığı yerler.
+1: her hedefi bir önermeye bağlamak.
