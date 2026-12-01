---
layout: evidence
title: "Tahmin turu v2 · Cevaplar (okuyucu A)"
lang: tr
---

# Tahmin turu v2 · Cevaplar (okuyucu A)

## H1 · Parça A
(a) **S5**'in ispatı: Parçanın vardığı son satır `φ(q₀)·log⁶b/m + |R_{q₀}(x₁)| + log b·|R₁(x₁)|`, S5'in sağ tarafının aynısı.

(b) **S4**'ü kullanıyor (`star_inequality`: m·rem ≤ f·a·log⁵b, buradan `h_main`: rem ≤ f·a·log⁵b/m). İki yardımcı ilişki şunlar:
1. f = φ(q₀)·#Φ_a (`f_eq_card_aPlaces_mul`),
2. #Φ_a ≤ #Φ_b·log b (`towerDeg_le_card_bPlaces_mul`), bu da `h_ratio`: #Φ_a/#Φ_b ≤ log b demek.

Bunlara ek olarak R_{q₀}(x)'i toplam kalan cinsinden yazan `totalRemainder_eq` eşitliği de kullanılıyor.

(c) Birinci terim önce φ(q₀)·(#Φ_a/#Φ_b)·log⁵b/m biçimine geliyor. Sonra `h_ratio` ile #Φ_a/#Φ_b ≤ log b konuyor, `pow_succ'` ile de log b·log⁵b = log⁶b yazılıyor. Yani altıncı çarpan #Φ_a/#Φ_b oranından geliyor.

(d) a sadeleşip gidiyor. Toplam kalan a·#Φ_b'ye bölünüyor: f·a·log⁵b/m/(a·#Φ_b) = f·log⁵b/(m·#Φ_b). Ardından f = φ(q₀)#Φ_a yazılınca #Φ_a/#Φ_b oranı kalıyor.

## H2 · Parça B
(a) log N ∈ [m log b, 30 m log b] ve √x ≤ m ≤ 2√x olduğundan:
√x·log b ≤ log N ≤ 60·√x·log b ≤ e³²·√x·log b.
Logaritma alınca log log N, log x/2 + log log b ile bunun +32 fazlası arasında kalıyor (log 60 ≈ 4,09 ≤ 32). Kısacası **log N ≍ √x·log b**.

(b) Bu sınır S3'ün iki yarısını da kullanıyor, her biri bir yönde. Alt sınır (u = false) √x ≤ m'den, üst sınır (u = true) m ≤ 2√x'ten geliyor. "Üst sınır" sorusu için cevap: m ≤ 2√x yarısı.

(c) m ≈ x olsaydı log N ≈ x·log b ile 30·x·log b arasında olurdu. Bu, √x·log b yerine x mertebesinde bir büyüklük demek; N, exp(√x) kat daha büyük üstelden büyürdü. **Tahmin:** Metin m'nin üst sınırını, N'nin (dolayısıyla log N'nin) √x·log b ölçeğinde kalması gerektiği için tutuyor. Sonraki ölçek ve hata tahminleri bu kontrollü ölçeğe dayanıyor. Alt sınır m ≥ √x ise S8'deki x^{-1/2} kazancını sağlıyor.

## H3 · Parça C
(a) S3'ü (√x ≤ m ≤ 2√x) ve S7'nin "m, √x'ten büyük ya da eşit en küçük 2 kuvveti" kısmını sağlıyor (x = e^y, √x = e^{y/2}). Ayrıca 3 kuvveti r ≥ x⁵ için r ≤ 3x⁵ veriyor ve s = 22(e+1) ≤ 32 log x üssünü sağlıyor. Metinde r ve s görünmüyor; Parça B'deki e³² ile ilişkili olabilir (**tahmin**).

(b) m = 2^j, en küçük 2 kuvveti olduğu için j ≥ 1 durumunda 2^{j−1} < √x olur, yani m < 2√x. j = 0 olamaz, çünkü o zaman 1 ≥ √x = e^{y/2} ≥ e olması gerekirdi, bu da yanlış. Dolayısıyla üs pozitif.

(c) x = e¹⁰⁰ için √x = e⁵⁰ olur ve log₂ e⁵⁰ = 50/ln 2 = 50/0,6931 ≈ 72,13 bulunur. Buradan m = 2⁷³ (e + 1 = 73) ve s = 73·22 = **1606** çıkıyor. 32·log x = 3200 olduğundan **1606 ≤ 3200, koşul sağlanıyor.** Kontrol: 2⁷³ ≈ e^{50,6} ≤ 2e⁵⁰ ≈ e^{50,69}.

## H4 · S1 + S10
18480 = 2⁴·3·5·7·11 = 16·1155.
- **8 | q₀:** q₀ = 16·1155·q.
- **d₀ ≡ 7 (mod 8):** d₀ = 9240q − 1 ve 9240 = 8·1155 olduğundan d₀ ≡ −1 ≡ 7 (mod 8).
- **(d₀, q₀) = 1:** g ortak bölen olsun. q₀ − 2d₀ = 2 olduğundan g | 2. d₀ tek olduğu için g = 1.

## H5 · S4'te m yerine m²
(a) S5'in birinci terimi φ(q₀)log⁶b/m² olurdu. S3'ten m² ≥ x, S6'dan log b ≤ 2x^ε gelir. Buradan terim ≤ 64φ(q₀)·x^{−1+6ε} olur. x₁ terimleri x₁ ≥ x^{10⁶} sayesinde ihmal edilebilir (S8'in +3'ü gibi). Üs **−1 + 6ε** olurdu.

(b) R ≤ x^{β−1} koşulu β > 6ε için sağlanır. Ama S1 zaten β > ½ hipotezini istiyor, bu yüzden en iyi ihtimalle yine **Re s > ½** bölgesi çıkar; bölge genişlemez. Kazanç S1'in β > ½ şartında kayboluyor. Not (**tahmin**): β ≤ ½'ye izin verilseydi bu Re s > 0 demek olurdu, ki bu kritik doğrudaki bilinen sıfırlarla çelişir. Demek ki böyle bir m² eşitsizliği ya yanlış olurdu ya da ölçütün tek yönlülüğü buna izin vermezdi.

## H6 · S2 + S7, x^{10⁹} ≤ x₁
S7'ye göre log x₁ ≈ x^{ε/6}. L = log x olsun; koşul 10⁹·L ≤ e^{εL/6} haline gelir. ε = 0,005 için ε/6 = 1/1200, logaritma alınca:
20,72 + ln L ≤ L/1200 (ln 10⁹ ≈ 20,72).
- L = 35000: sol 31,19 > sağ 29,17 (sağlanmıyor)
- L = 37500: sol 31,26, sağ 31,25 (sınırda)
- L = 38000: sol 31,27 < sağ 31,67 (sağlanıyor)

Sonuç: **log x ≈ 3,75·10⁴** civarında sağlanır. Karşılaştırma: 10⁶ ile yaklaşık 2,9·10⁴ bulunuyor (13,82 + ln L ≤ L/1200).

Okunan dosyalar:
- grh-lean/rontgen-out/matematik/MATEMATIK-METNI.md
- grh-lean/rontgen-out/matematik/tahmin-v2/EK-KAYNAK.md
- grh-lean/rontgen-out/matematik/tahmin-v2/GOREVLER.md
