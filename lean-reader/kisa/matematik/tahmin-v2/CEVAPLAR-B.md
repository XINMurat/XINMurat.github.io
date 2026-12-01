---
layout: evidence
title: "Tahmin turu v2 · Cevaplar (okuyucu B)"
lang: tr
---

# Tahmin turu v2 · Cevaplar (okuyucu B)

## H1 · Parça A

**(a)** S5'in ispatı. Son `calc` satırı tam olarak S5'in sağ tarafı: φ(q₀)·log⁶b/m + |R_{q₀}(x₁)| + log b·|R₁(x₁)|.

**(b)** Kullanılan önerme S4 (`star_inequality D`: m·rem ≤ f·a·log⁵b). Bu, `h_main` içinde m'ye bölünerek rem ≤ f·a·log⁵b/m biçimine getiriliyor.
İki yardımcı ilişki:
1. f = φ(q₀)·#Φ_a (`f_eq_card_aPlaces_mul`),
2. #Φ_a ≤ #Φ_b·log b (`towerDeg_le_card_bPlaces_mul`). Bundan #Φ_a/#Φ_b ≤ log b (`h_ratio`) çıkıyor.

Bunlara ek olarak bir özdeşlik de kullanılıyor (`totalRemainder_eq`): R_{q₀}(x) = rem/(a·#Φ_b) + R_{q₀}(x₁) − (#Φ_a/#Φ_b)·R₁(x₁).

**(c)** S4'ten log⁵b geliyor. f = φ(q₀)#Φ_a yazıp #Φ_b'ye bölünce φ(q₀)·(#Φ_a/#Φ_b)·log⁵b/m çıkıyor. Ardından #Φ_a/#Φ_b ≤ log b uygulanıyor; altıncı çarpan bu oran sınırından geliyor (`pow_succ'`).

**(d)** a sadeleşiyor. Özdeşlikte rem, a·#Φ_b'ye bölünüyor. Böylece f·a·log⁵b/m/(a·#Φ_b) içindeki a gidiyor.

## H2 · Parça B

**(a)** m·log b ≤ log N ≤ 30·m·log b ve √x ≤ m ≤ 2√x (S3) birleştirilince:
√x·log b ≤ log N ≤ 60·√x·log b ≤ e³²·√x·log b.
Logaritma ölçeğinde log log N, ½log x + log log b ile ½log x + log log b + 32 arasında kalıyor. Kısaca log N ≍ √x·log b.

**(b)** İki yarı da kullanılıyor. Alt sınır m ≥ √x yarısından geliyor (u = false). Üst sınır m ≤ 2√x yarısından geliyor (u = true; 60 ≤ e³²).

**(c)** m ≈ x seçilseydi log N, x·log b ile 30·x·log b arasında olurdu. Yani log log N ≈ log x + log log b olurdu: √x yerine x, üs iki katına çıkardı.
Tahmin: S5 ve S8 için yalnız m ≥ √x gerekiyor (bölendeki m büyüdükçe iyi). Üst sınır m ≤ 2√x ise N'nin (ve ona bağlı büyüklüklerin) √x·log b ölçeğinde kalmasını sağlamak için duruyor. m'yi büyütmek kalanı küçültür ama N'yi patlatır; ölçek koşulları (S2 türü) bu durumda tutmayabilir.

## H3 · Parça C

**(a)** S7'deki m seçimi (√x'ten büyük ya da eşit en küçük 2 kuvveti) ve S3'ün iki yarısı (√x ≤ m tanımdan, m ≤ 2√x bu lemmadan). Ayrıca m = 2^(e+1) ile tanımlanan s = 22(e+1) ≤ 32 log x sınırını veriyor.
r (x⁵'ten büyük ya da eşit en küçük 3 kuvveti) metinde yok. Tahmin: başka bir ölçek için (belki q₁ veya b'nin kuruluşu).

**(b)** m = 2^j en küçük olduğu için 2^(j−1) < √x, buradan m = 2·2^(j−1) < 2√x. Burada j ≥ 1 olmalı. Bu da sağlanıyor: y ≥ 2 iken √x = e^{y/2} ≥ e > 1 = 2⁰.

**(c)** x = e¹⁰⁰ için √x = e⁵⁰. log₂(e⁵⁰) = 50/ln 2 = 50·1,4427 ≈ 72,13. Buradan:
- m = 2⁷³, yani e + 1 = 73,
- s = 22·73 = 1606,
- 32·log x = 3200.

1606 ≤ 3200, sağlanıyor.
Genel olarak 2^(e+1) ≤ 2e^{y/2} ⇒ e+1 ≤ 1 + y/(2 ln 2) ≈ 1 + 0,721y ⇒ s ≤ 22 + 15,87y ≤ 32y (y ≥ 2 için).

## H4 · S1 + S10

18480 = 2⁴·3·5·7·11, dolayısıyla q₀ = 18480q.
- **8 | q₀:** 2⁴ | 18480 olduğundan.
- **d₀ ≡ 7 (mod 8):** d₀ = q₀/2 − 1 = 9240q − 1. 9240 = 8·1155 olduğundan d₀ ≡ −1 ≡ 7 (mod 8).
- **(d₀, q₀) = 1:** q₀ = 2(d₀ + 1). g hem d₀'ı hem q₀'ı bölsün. O zaman g | 2d₀ + 2 − 2d₀ = 2. d₀ tek olduğundan g = 1.

## H5 · S4 yerine m²·rem ≤ f·a·log⁵b

**(a)** S5'in ilk terimi φ(q₀)·log⁶b/m² olur. Sınırlar şunlar:
- m² ≥ x (S3),
- log b ≤ 2x^ε (S6), dolayısıyla log⁶b ≤ 64x^{6ε}.

Bu terim 64φ(q₀)·x^{−1+6ε} olur. x₁ terimleri x₁ ≈ exp(x^{ε/6}) çok büyük olduğundan x'in her kuvvetinden hızlı küçülür (tahmin: S8'deki +3 bunları karşılıyor). Sonuç: üs **−1 + 6ε**.

**(b)** S9'un karşılığı R ≤ y^{−1+ε} olur. Ancak S1 yalnız β > ½ için ifade edilmiş. R ≤ x^{β−1} koşulu her β > ½ için zaten sağlanır, ama β ½'nin altına inemez. S1 yine **Re ρ > ½** bölgesini verir, yani GRH'nin aynısı; bölge genişlemez.
Tahmin/gerekçe: β < ½ ile bir sonuç kritik doğrudaki bilinen sıfırlarla çelişirdi. Bu yüzden ölçütün kendisi ½'de duruyor ve daha güçlü kalan sınırı daha geniş bölgeye çevrilemez.

## H6 · S2 + S7, x^(10⁹) ≤ x₁, ε = 0,005

S7'ye göre log x₁ ≈ x^{ε/6}; taban fonksiyonu ihmal edilebilir. L = log x olsun. Koşul 10⁹·L ≤ x^{ε/6} = e^{L/1200} olur (ε/6 = 1/1200), yani:

L/1200 − ln L ≥ 9 ln 10 ≈ 20,72.

Elle deneme:

| L | L/1200 | ln L | fark |
|---|---|---|---|
| 35000 | 29,17 | 10,46 | 18,70 (yetmez) |
| 37000 | 30,83 | 10,52 | 20,32 (yetmez) |
| 37500 | 31,25 | 10,53 | 20,72 (sınır) |
| 38000 | 31,67 | 10,55 | 21,12 (sağlar) |

**Cevap: log x ≈ 3,75·10⁴** (kabaca 37 500).
Karşılaştırma: aslı olan 10⁶ için eşik 13,82 olur ve L ≈ 2,9·10⁴'te sağlanır (29000: 24,17 − 10,28 = 13,89).

---

Okunan dosyalar:
1. grh-lean/rontgen-out/matematik/MATEMATIK-METNI.md
2. grh-lean/rontgen-out/matematik/tahmin-v2/EK-KAYNAK.md
3. grh-lean/rontgen-out/matematik/tahmin-v2/GOREVLER.md
