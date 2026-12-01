---
layout: evidence
title: "Açık uçlu tur v1 · cevaplar (Z)"
lang: tr
---

# Açık uçlu tur v1 · cevaplar (Z)

## O1 · En zayıf halka

**Birinci aday: S4 (ana eşitsizlik, $m\cdot\mathrm{rem} \le f\,a\log^5 b$).** Zincirin bütün analitik yükü burada. S5, S4'ün cebirsel bir sonucu (Parça A, `star_inequality` S4'ü kullanıyor ve kalan adımlar bölme ve `grw`'den ibaret). S8 de S5'e S3 ve S7'yi yerleştirmekle elde ediliyor. Metin S4'ün yalnız ifadesini veriyor: "rem" tanımlanmamış, E cismi ve "sonsuz yer" kavramı açıklanmamış, ispatın ne üzerine kurulduğu da görünmüyor. Bu yüzden S4 metinden doğrulanamaz. Halkalar arasında en az şeffaf olanı ve en derin içeriği taşıyan da bu (tahmin: GRH'nin özü burada).

**İkinci aday: S1 (ölçüt).** Tek yönlü bir kalan sınırından sıfır olmamaya geçiyor; bu, klasik bir açıklık fikriyle (Landau tipi) yapılır diye tahmin ediyorum. Burada d'nin bütün bir kalan sınıfında değişmesi gerekiyor. Metin ispatı vermiyor. Bir de S1 "d₀ ≡ 7 (mod 8)" istiyor; S10'daki d₀ = q₀/2 − 1'in bunu sağlaması 16 | q₀'a dayanıyor. Bu kontrol edilebiliyor: 18480 = 16·1155, dolayısıyla q₀/2 ≡ 0 (mod 8) olur.

## O2 · Keyfi mi, zorunlu mu?

- **64: türetilmiş.** S5'in ilk terimi $\varphi\log^6 b/m$. S6'daki $\log b \le 2x^\varepsilon$ ve S3'teki $m \ge \sqrt x$ yerine konunca $2^6\varphi\,x^{6\varepsilon-1/2} = 64\varphi\,x^{-1/2+6\varepsilon}$ çıkıyor. Bu türetme S8 ile birebir örtüşüyor.
- **+3: tahmin.** Kalan iki terimin ($|R(x_1)|$ ile $\log b\,|R_1(x_1)|$) toplam katkısına verilen bir pay gibi duruyor. Neden tam 3 olduğu metinden anlaşılamıyor.
- **2 (m ≤ 2√x): türetilmiş.** m, 2'nin kuvveti olarak seçiliyor ve en küçük böyle kuvvet bir önceki kuvvetin iki katı. Parça C bunu açıkça yazıyor.
- **1/6 (x₁ = ⌊exp(x^{ε/6})⌋): keyfi ama uyumlu olmalı.** S6 yalnız $x^{\varepsilon/12} \le \log x_1$ istiyor; 1/6 bu koşulu bol payla sağlıyor (tahmin).
- **10⁶ ve 100 (S2): keyfi ama yeterince büyük olmalı.** Ölçeklerin birbirinden çok ayrık olması için konmuş görünüyorlar. Kesin değerleri metinden anlaşılamıyor.
- **1/100: keyfi ama yeterince küçük olmalı** (tahmin). Bu durumda 6ε < 1/2 olur ve S8 anlamlı kalır, ancak gereken sınır daha gevşek görünüyor.
- **18480: metinden anlaşılamıyor.** 18480 = 2⁴·3·5·7·11 = 16·1155. Gerekçesi metinde yok; 16 çarpanı O1'deki mod 8 koşulunu sağlıyor.

## O3 · Eleştiri

**Eleştirmen kısmen haklı.** Metin, S8'den S9'a geçişi yalnız zincirdeki bir okla gösteriyor. Satır aralığı (OneSidedBound.lean:128 → 198) arada ara bir sonuç olabileceğini düşündürüyor (tahmin). Ancak geçiş kolay görünüyor ve boşluk derin bir boşluk değil.

**Önerdiğim geçiş (tahmin):** Gerçel bir y için x = ⌊y⌋ alınır.

1. $\sum_{n\le y}\lambda(n)(1/n-1/y) - \sum_{n\le x}\lambda(n)(1/n-1/x)$ farkı $\sum_{n\le x}\lambda(n)(1/x-1/y)$'ye eşit. Burada λ ≥ 0 ve λ ≤ 2Λ olduğundan, Chebyshev sınırıyla bu fark $O(1/x)$ olur.
2. $-\log y/\varphi$ terimi $-\log x/\varphi$'den küçük, yani sınırı yalnız iyileştirir.
3. Böylece $R(y) \le R(x) + O(1/x) \le (64\varphi+3+o(1))\,x^{-1/2+6\varepsilon}$ elde edilir.
4. S8, ε/7 ile uygulanırsa sabit ve x⁻¹ farkı küçük bir üs payının içinde kaybolur.

**Metinden doğrulanabilenler:** λ'nın tanımı (λ ≥ 0, λ ≤ 2Λ) ve S8'in "her ε" biçimi doğrulanabiliyor. **Doğrulanamayanlar:** Chebyshev sınırının kaynakta bulunduğu, S9'daki 18480 | q₀ hipotezinin S8'deki sabit P'yle nasıl eşleştiği ve geçişin gerçekten bu yolla yapıldığı.

## O4 · Gizli bağımlılık

**Bağımlılık: $f = \varphi(q_0)\cdot\#\Phi_a$ ve $\#\Phi_a \le \#\Phi_b \log b$ (Parça A).** S4'ten S5'e geçiş bu iki eşitliğe/eşitsizliğe dayanıyor. Parça A'da `D.f_eq_card_aPlaces_mul` ve `towerDeg_le_card_bPlaces_mul` olarak kullanılıyorlar; metinde ise hiç geçmiyorlar. Metinde f yalnız "E'nin sonsuz yer sayısı" olarak tanımlı.

**Neden gerekli:** S5'teki $\varphi(q_0)$ çarpanı ve bir fazla $\log b$ kuvveti (5 yerine 6) tam olarak bu iki olgudan geliyor. Bir de $R(x)$'i "toplam kalan" üzerinden yazan özdeşlik var (`totalRemainder_eq`); o da metinde yok. Bunlar olmadan S4 → S5 oku doğrulanamaz.

**Diğer adaylar:**
- c sabitinin varlığı (R → 0). Bu, aritmetik dizilerde asal sayı teoremine dayanır (tahmin).
- C_P ve q₁ metinde tanımsız.

## O5 · Sonraki okuma

1. **`star_inequality` / MainInequality.lean'deki S4 ispatı.** Beklenti: "rem"in tanımını, E cisminin kuruluşunu ve log⁵ b'nin nereden geldiğini öğrenmek. Güçlendirdiği önerme: S4, dolayısıyla bütün zincir.
2. **OneSidedBound.lean:129–197.** Beklenti: tam sayıdan gerçel sayıya geçişin nasıl yapıldığını ve +3 sabitinin kaynağını öğrenmek. Güçlendirdiği önermeler: S8 → S9 ve O3.
3. **Criterion.lean ispatı ile `totalRemainder_eq` / `f_eq_card_aPlaces_mul` tanımları.** Beklenti: kalandan sıfır olmamaya geçişin yöntemini, f ile φ(q₀)'ın sayma ilişkisini ve 18480/mod 8 koşullarının rolünü öğrenmek. Güçlendirdiği önermeler: S1 ve S4 → S5.

---

Okunan dosyalar:
- grh-lean/rontgen-out/matematik/MATEMATIK-METNI.md
- grh-lean/rontgen-out/matematik/acik-uclu-v1/EK-KAYNAK.md
- grh-lean/rontgen-out/matematik/acik-uclu-v1/GOREVLER.md
