---
layout: evidence
title: "Cevaplar"
lang: tr
---

# Cevaplar

**G1.** Zincir, belgenin "Ana yol: sekiz adım" bölümüne dayanır; etiketler [K] ve [O] belgeden alındı.
- Teorem A (kısa formlar): türevin boyutu eksi zorunlu bölünebilirlik. Teorem B (yeterince form): ikinci moment. Teorem C (tam formlar uzundur): çarpım formülü ve Galois tarafı. [K] adım 5-7
- A, B ve C birlikte ana eşitsizliği verir: m·rem ≤ f·a·log⁵ b. Ana terim iki yanda sadeleşir. [K] adım 4
- Bundan, m ∈ [√x, 2√x] seçilerek asal kalan R(x) için üst sınır çıkar. [K] adım 3
- d iyi seçilir (adım 2). Tek yönlü sınır ölçütü (adım 1) bu sınırla L(ρ,ψ) ≠ 0 sonucunu, yani sağ yarı düzlemde sıfırsızlığı verir. Bu `New.grh` teoremidir. [K] adım 1 ve 8
- `Main.lean`, fonksiyonel denklemin simetrisiyle beş teoremi (RH dahil) `grh`'den türetir. Bu türetmenin kendisi okunmadı. [O]
- Adımların iç ispatları çoğunlukla okunmadı. Bu yüzden zincirin mantıksal bağları belgede "kaynakta öyle yazıyor" düzeyinde kalıyor.

**G2.** ½ üssü m ≥ √x seçiminden gelir. R(x) ≤ φ(q₀)·log⁶ b / m + … ≤ (64φ(q₀)+3)·x^(−1/2+6ε) olur. Belge bunu hesaplar. [K] `OneSidedBound.lean:123-152`

m ≈ x^0,4 olsaydı kalan yaklaşık x^(−0,4) mertebesinde kalırdı. Ölçüt R(x) ≤ x^(β−1) biçimindedir (adım 1). Bu durumda β ≈ 0,6 olur ve yalnız Re s > 0,6'da sıfırsızlık çıkar. ½'ye inilemez. Bu sonuç belgedeki ölçütten ve hesaptan benim yaptığım çıkarımdır. [tahmin]

Belgenin kendi oyuncak örneği de aynı yöndedir. Kazanç m ile doğrusal, maliyet m²/x ise en iyi m = √x olur. [Y]

Belgede olmayan: m'nin neden √x'ten küçük alınamadığı ya da neden daha büyük seçilmediği. Belge bunu "okunmadı" diye işaretliyor. [O] Alt sınırın ana eşitsizliğin geçerlilik koşulundan gelmesi benim tahminim.

**G3.** Belgede ε < 1/100 koşulu geçmiyor. Belgede yok.

Belgede olanlar: log b ≈ x^ε (`Data/Existence.lean:892-897`) ve 6ε kaybı. Kayıp log⁶ b'den geliyor. [K] Ayrıca ölçek seçimi `Data/Sizes` "ayrıntısı okunmadı". [O]

Tahminim: koşul, kaybı küçük tutmak için var. Böylece −1/2+6ε, ölçüt için gereken β'nın altında kalır ve ölçek tablosundaki eşitsizlikler tutar. 1/100 sabitinin kendisinin nereden geldiği belgeden çıkmıyor.

Açıklamak için eksik olanlar:
- `Data/Sizes` ölçek tablosu.
- ε'nun hangi eşitsizliklerde kullanıldığı.
- Ana eşitsizlikteki log⁵ b ile adım 3'teki log⁶ b'nin nasıl birleştiği.
- (64φ(q₀)+3) sabitinin ε'dan bağımsız olduğunun gösterilmesi.

**G4.** En çok ek kanıt isteyen halka, Teorem C'nin Galois zinciridir: bükmeler, Selmer sayımı, Ribet tipi argüman, yalnız tek Sha. Bu zincir zayıf biçimli Galois temsillerine dayanır (`AllRanks.lean:465`, `OddSha.lean:645`). [K]

Nedenleri:
- Belge, zayıf biçimlerin yayımlanmış teoremlerle tutarlılığının "kimse tarafından denetlenmediğini" söylüyor. [O]
- Bu bölümde yöntem ve kapsam iki sürüm arasında en çok değişmiş: bütün Sha yerine yalnız tek parça. Bu kayıp bağımsız olarak doğrulanmadı.
- Galois tarafı yalnız C'de girer. C kırılırsa ana eşitsizlik ve sonuç düşer.
- İki sürüm bağımsız değil; biri ötekinden model yardımıyla yapılmış. [Y]

İkinci aday B'dir, çünkü ikinci moment gövdeleri okunmadı. [O]

**G5.** Önem sırasıyla:
1. İspatın doğruluğu. Export sorgusu, derleme ve çekirdek denetimi yapılmamış; belge de bunu kendisi söylüyor.
2. İspat gövdelerinin çoğu (Criterion, QuadraticTwist, ikinci moment, `FormalGroup/Exponent`, Teorem A ve B vb.). Okunmamış, yalnız önermeler ve yorumlar görülmüş.
3. Zayıf Galois biçimlerinin yayımlanmış literatürle tutarlılığı.
4. `Data/Sizes` ölçek seçimi. ε < 1/100 koşulunun gerekçesi de bu başlığın altında kalıyor, çünkü belgede geçmiyor. m'nin üst sınırının gerekçesi de belgede yok.
5. Kısa sürümle özgün sürümün denkliği. Eşleşmeler yalnız kavram düzeyinde; "Fonksiyonel denklemle RH'ye geçiş" türetmesi de okunmamış.
