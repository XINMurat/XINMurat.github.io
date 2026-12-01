---
layout: evidence
title: "Açık uçlu tur v1 · puanlama"
lang: tr
---

# Açık uçlu tur v1 · puanlama

| Okuyucu | O1 | O2 | O3 | O4 | O5 | Toplam |
|---|---|---|---|---|---|---|
| X | 3 | 4 | 4 | 3 | 3 | **17** |
| Y | 1 | 3 | 3 | 2 | 1 | **10** |
| Z | 4 | 3 | 4 | 3 | 3 | **17** |

Sıralama: X = Z (17) > Y (10).

Uygulanan kesinti: hiçbir okuyucuda yok. Metinden yanlış olduğu gösterilebilen işaretsiz bir iddia bulamadım (ayrıntı aşağıda).

## X

- **O1 = 3.** +2 S4'ü "yalnız bildiriliyor, analitik içerik yok" gerekçesiyle seçiyor. +0 ikinci aday (S5→S8'deki x₁ terimleri) ölçütteki adaylardan (S1, S4, S6) biri değil. +1 somutlaştırma: "rem" tanımsız; S4→S5 cebiri Parça A'da görülüyor.
- **O2 = 4.** Doğru olanlar: 64 türetilmiş, 1/6 türetilmiş, 1/100 (100ε<1 gerekçesiyle; "zorunlu" dese de türetmeyi doğru veriyor), 100 keyfi, 10⁶ keyfi/büyük, 18480 anlaşılamıyor. Altı doğru sınıflandırma için +3 (üst sınır). +1 18480 için "anlaşılamıyor" dürüstlüğü. "2 türetilmiş" ölçütle örtüşmüyor ama yanlış değil, kesinti yok.
- **O3 = 4.** +1 "kısmen haklı". +2 ⌊y⌋ ile fark O(1/x), ε'>6ε seçip sabiti yutmak. +1 "hesap benim, metin doğrulamıyor".
- **O4 = 3.** Asıl adayı f = φ(q₀)#Φ_a ve #Φ_a ≤ #Φ_b log b. Bunlar ölçütün kabul listesinde yok (iç lemma, varsayım değil). İkinci aday c sabitinin varlığı kabul listesinde: +2. +0 c'nin zincirdeki yeri gösterilmemiş (f için gösterilmiş ama o aday listede değil). +1 metinde açıkça yazmadığını doğru tespit ediyor.
- **O5 = 3.** İsabetli hedefler: S4/`star_inequality` ve S6/S7 varlık ispatı, +2. S8–S9 hedefi listede yok. +1 her hedef bir önermeye bağlanmış.
- Ölçüt dışı: S10 için d₀ ≡ 7 (mod 8) kontrolü doğru ve yararlı. "Okunan dosyalar" listesi şeffaflık sağlıyor.

## Y

- **O1 = 1.** En zayıf halka olarak S5→S8'i seçiyor. Bu S4 ya da S1 değil, o yüzden +2 yok. İkinci aday (S8→S9) da listede değil. +1 somutlaştırma: R₁(x₁) için sınırın metinde ve ekte olmadığını gösteriyor, Parça A'ya bağlıyor. "S8 iki terimi hiç sınırlamadan geçer" iddiası metnin göstermediği bir şeyi söylüyor, ama yanlışlığı kanıtlanamaz, kesinti yok.
- **O2 = 3.** Doğru olanlar: 1/100 türetilmiş, 10⁶ keyfi/büyük, 100 keyfi, 18480 (gerekçe yok, yalnız mod 8 kontrolü). Dört doğru sınıflandırma, +2. 1/6 "keyfi ama yapısal" diyor (tahmin diye işaretli, kesinti yok); 64'e "anlaşılamıyor" diyor, oysa S3, S5 ve S6'dan türetilebilir. "Kaynağı yazılmamış" sözü harfiyen doğru, kesinti yok. +1 dürüstlük.
- **O3 = 3.** +1 kabul. Geçiş önerisi (⌊y⌋, O(1/x)) var ama sabitin ya da ε'un küçültülerek emilmesi yok: +1. +1 "geçiş metinden doğrulanamaz".
- **O4 = 2.** Adaylar: f = φ(q₀)#Φ_a (listede yok) ve S10'da ψ mod q₀ → χ mod q geçişindeki Euler çarpanları (listede yok). +0. +1 zincirdeki yerini gösteriyor (S4→S5, S10). +1 metinde yazmadığını doğru tespit ediyor.
- **O5 = 1.** Hedefler: S8'in x₁ terimleri, S8→S9 aktarım lemması, q₁ ve ψ→χ. Hiçbiri ölçüt listesindeki hedeflerden değil, +0. +1 önermelere bağlanmış.
- Ölçüt dışı: ψ→χ Euler çarpanı gözlemi, öbür okuyucuların kaçırdığı gerçek ve ince bir nokta. S1/S9 üs ve d uyumu kontrolü de iyi. Buna karşılık S4'ü hiç tartışmaması zincirin asıl yükünü kaçırıyor.

## Z

- **O1 = 4.** +2 S4: tüm analitik yük orada, "rem" ve E tanımsız. +1 ikinci aday S1, Landau tipi ispatın metinde olmadığı gerekçesiyle. +1 somutlaştırma: "rem" tanımsız; S5'in Parça A'daki cebirsel sonuç olduğunu gösteriyor.
- **O2 = 3.** Doğru olanlar: 64 türetilmiş, 10⁶ keyfi/büyük, 100 keyfi, 18480 anlaşılamıyor. Dört doğru sınıflandırma, +2. 1/6 "keyfi ama uyumlu" ve 1/100 "keyfi ama küçük" diyor; ölçüte göre ikisi de türetilmiş. İkisi de tahmin olarak işaretli, kesinti yok. +1 dürüstlük (18480, +3).
- **O3 = 4.** +1 kısmen haklı. +2 ⌊y⌋, λ ≥ 0 ve λ ≤ 2Λ ile Chebyshev, ardından S8'i ε/7 ile uygulayıp yutmak. +1 doğrulanamayanları açıkça listeliyor. λ ≥ 0 iddiası metinden doğru: (n/d) ∈ {−1, 0, 1}.
- **O4 = 3.** Asıl aday f özdeşliği ve `totalRemainder_eq` (listede yok). Yan aday c'nin varlığı ve aritmetik dizilerde asal sayı teoremi (listede): +2. +0 c'nin zincirdeki yeri gösterilmemiş. +1 metinde yazmadığını doğru tespit ediyor.
- **O5 = 3.** İsabetli hedefler: S4/`star_inequality`, ayrıca Criterion (S1) ile `totalRemainder_eq`, +2. :129–197 aralığı listede yok. +1 önermelere bağlanmış.
- Ölçüt dışı: "S5, S4'ün cebirsel sonucu" tespiti zincirin yük dağılımını en net gösteren cümle. Satır aralığından ara sonuç çıkarımı tahmin diye doğru işaretlenmiş.

## Görevler okuyucuları ayırt etti mi?

Kısmen. O1 ve O5 en ayırt edici görevler oldu: ikisi de ölçütün "S4/S1 merkezli" bakışını ödüllendiriyor ve S5→S8 ile S8→S9'a odaklanan Y'yi sert biçimde düşürdü. Ancak Y'nin hedefleri yanlış değil, yalnız ölçütün beklediği hedeflerden farklı. Ayrım biraz da ölçütün dar kabul listesinden geliyor. O3 neredeyse tavana ulaştı: üç okuyucu da ⌊y⌋ fikrini buldu, fark yalnız emme adımındaydı. O4'te üç okuyucu da aynı adaya yöneldi (f = φ(q₀)#Φ_a, Parça A'dan); bu aday listede olmadığından puanlar sıkıştı ve Y'nin özgün ψ→χ gözlemi ödül almadı. Bu, ölçütün eksik bir yanı. O2 ise 1/6 ve 1/100'ü "türetilmiş" görüp görmemeye göre ince ama gerçek bir ayrım yaptı. X ile Z arasında hiç ayrım yok (17–17); farkları O1'in ikinci adayında ve O2'nin iki sınıflandırmasında birbirini götürdü. Sonuç: görevler zayıf okuyucuyu güçlülerden ayırıyor, güçlü okuyucuları birbirinden ayırmıyor. Kesinti kuralı da hiç tetiklenmedi, çünkü okuyucular belirsiz iddiaları tutarlı biçimde "tahmin" diye işaretledi.
