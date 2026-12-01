---
layout: evidence
title: "Tahmin turu v2 · puanlama"
lang: tr
---

# Tahmin turu v2 · puanlama

Bu puanlama yalnız ANAHTAR.md'ye göre yapıldı. Okunan dosyalar: GOREVLER.md, ANAHTAR.md, CEVAPLAR-A.md, CEVAPLAR-B.md.

| Görev | A | B |
|---|---|---|
| H1 | 2 (4/4) | 2 (4/4) |
| H2 | 2 (3/3) | 2 (3/3) |
| H3 | 2 (3/3) | 2 (3/3) |
| H4 | 2 (3/3) | 2 (3/3) |
| H5 | 2 (2/2) | 2 (2/2) |
| H6 | 2 (1/1) | 2 (1/1) |
| **Toplam** | **12/12** | **12/12** |

## Gerekçeler

### Okuyucu A
- **H1:** (a) S5, (b) S4 ve iki ilişki (artı `totalRemainder_eq`), (c) #Φ_a/#Φ_b ≤ log b oranı, (d) a·#Φ_b'ye bölünürken a'nın sadeleşmesi: dördü de anahtarla aynı.
- **H2:** (a) √x·log b ≤ log N ≤ 60√x·log b ≤ e³²√x·log b, (b) iki yarı yönleriyle birlikte, (c) log N ≍ x·log b ve ölçeği koruma yorumu: hepsi anahtarla uyumlu.
- **H3:** (a) S7 seçimi ve S3 (üst yarı dahil), ayrıca s; (b) 2^(j−1) < √x ⇒ m < 2√x (j ≥ 1 gerekçesiyle); (c) m = 2⁷³, s = 1606 ≤ 3200: hepsi doğru.
- **H4:** 16 | 18480, 9240 = 8·1155 ⇒ d₀ ≡ 7, q₀ − 2d₀ = 2 ve d₀ tek ⇒ g = 1: üçü de gösterilmiş.
- **H5:** Üs −1 + 6ε; bölge yine Re s > ½, çünkü S1 β > ½ istiyor (kritik doğru notu artı).
- **H6:** log x ≈ 3,75·10⁴, kabul aralığında (±%20).

### Okuyucu B
- **H1:** Dört alt madde de anahtarla aynı; `totalRemainder_eq` özdeşliği açıkça yazılmış.
- **H2:** (a) Sınırlar doğru, (b) iki yarı (60 ≤ e³²), (c) log N ≍ x·log b ve ölçeğin patlaması yorumu: hepsi kabul.
- **H3:** (a) S7 seçimi, S3'ün iki yarısı ve s; (b) doğru gerekçe; (c) 2⁷³, 1606 ≤ 3200: tümü doğru.
- **H4:** q₀ = 2(d₀+1) ⇒ g | 2, d₀ tek ⇒ g = 1. Diğer iki hipotez de doğru gösterilmiş.
- **H5:** Üs −1 + 6ε; S1 yine Re > ½ verir, bölge genişlemez.
- **H6:** log x ≈ 3,75·10⁴, kabul aralığında.

## Anahtar notları (puanı etkilemedi)
- **H2(a):** Anahtardaki üst sabit e³² çok gevşek; doğal sabit 60. İki okuyucu da ikisini birden verdi. Anahtar, yalnız 60 yazan bir cevabı açıkça kabul etmeli.
- **H2(c):** "[yorum kabul]" ölçütü belirsiz. Hangi yorumların kabul edildiği tanımlanmadığı için iki okuyucu arasında ayrım yapmıyor.
- **H3(a):** Anahtar yalnız S3'ün "üst yarısı"nı sayıyor. B, alt yarının tanımdan geldiğini de söylüyor; bu doğru ama anahtar bunu ne kabul ediyor ne de reddediyor.
- **H5(b):** Anahtardaki "β ≈ 6ε" ifadesi kesin değil: koşul β − 1 ≥ −1 + 6ε, yani β ≥ 6ε (eşik). Ayrıca x₁ terimlerinin ihmal edilebilir olduğu anahtarda yazılmıyor; iki okuyucu da bunu ekledi.
- **Puan kuralı:** Alt madde sayısı tek olan görevlerde (ör. H6'nın tek maddesi) "yarısı ya da daha fazlası" ölçütü 1 puanı anlamsızlaştırıyor. Bu deneyde etkisi yok.
- **Ayırt edicilik:** İki okuyucu da tam puan aldı. Görevler bu okuyucular arasında ayrım yapmıyor (tavan etkisi).
