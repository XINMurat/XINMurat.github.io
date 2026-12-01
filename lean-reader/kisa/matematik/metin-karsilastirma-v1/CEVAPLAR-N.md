---
layout: evidence
title: "Cevaplar"
lang: tr
---

# Cevaplar

**G1.** Dayanak: §2b "Zincir" satırı ve S1–S10.
Zincir: S6/S7 uygun veriyi seçer (tam sayı x, m = √x'ten büyük en küçük 2 kuvveti, x₁ = ⌊exp(x^(ε/6))⌋, b ≈ exp(x^ε)). Bu veri S2 (ölçek koşulları) ve S3 (√x ≤ m ≤ 2√x) koşullarını sağlar. Sonra S4 ana eşitsizliği gelir: m·rem ≤ f·a·log⁵ b. Belgeye göre S4 üç teoremden çıkar: A (kısa formlar), B (yeterince form), C (tam formlar uzun; Galois tarafı yalnız burada girer) (§2 adım 4–7). S4'ten S5 çıkar: R(x) ≤ φ(q₀)log⁶b/m + … . S5, log b ≲ x^ε ve m ≥ √x ile S8'e döner: R ≤ (64φ(q₀)+3)x^(−1/2+6ε). S8 gerçel y'ler için S9'a geçer: R(y) ≤ y^(−1/2+ε). S9, S1 ölçütüne girer ve S10 çıkar: Re s > ½'de L(s,χ) ≠ 0. Beş teorem (RH dahil) bundan fonksiyonel denklemin simetrisiyle türetilir (§1). Bu türetmenin ve S4'ün ispat gövdeleri okunmadı [O]. S8'den S9'a geçişin ayrıntısı belgede yok.

**G2.** Dayanak: §3 "Fikir 5", S3, S5, S8.
½ üssü m ≥ √x seçiminden geliyor. S5'teki baskın terim φ(q₀)log⁶b/m'dir. m ≈ √x ve log b ≈ x^ε olduğundan terim x^(−1/2+6ε) mertebesinde olur; 6ε kaybı log⁶ b'den gelir (§3).

m ≈ x^0,4 olsaydı, yalnız S5'in biçimine bakarak (tahmin, belgede açıkça yok), baskın terim x^(−0,4+6ε) olurdu. Bu, S9'un istediği y^(−1/2+ε) sınırından zayıftır. S1'e göre β ≈ 0,6 çıkar: sıfırsızlık yalnız Re s > 0,6 için kalırdı, ½ için değil. Ayrıca S3 (√x ≤ m) ihlal edilirdi. S3'ün neden gerektiği ve S4'ün küçük m için hâlâ sağlanıp sağlanmadığı belgede yok. Belge m'nin neden daha büyük seçilmediğini de açıklamıyor; yalnız oyuncak örnekte (maliyet m²/x) en iyi m = √x olduğunu söylüyor, bu da [Y] ve gerçek değil.

**G3.** Dayanak: §2b "Üç seçimin nedeni", S2, S6–S8.
Belge bunu hesapla açıklıyor ve etiketi [Y] (kaynakta yorum olarak yazılı değil). S2'deki (log b)^100 ≤ x ile S7'deki log b ≥ x^ε birleşince x^(100ε) ≤ x, yani ε ≤ 1/100 çıkıyor. Yani koşul, ölçek koşulunun tutması için gerekiyor.

Belge neden kesin eşitsizlik (<) olduğunu söylemiyor. Tahminim: log b ≤ x^ε + 1 ve "yeterince büyük x" payı için pay bırakılıyor; belgede yok.

Açıklamak için eksik olanlar: (1) S2'deki (log b)^100 ≤ x koşulunun kendisinin nereden geldiği (`Data/Sizes` ayrıntısı okunmadı, §6); (2) S6/S7'nin varlık ispatı (`Existence.lean` gövdesi) ve kesin eşitsizliğin orada gerekip gerekmediği; (3) 100 üssünün hangi adımda kullanıldığı. S9 her ε > 0 için geçerli. Küçük ε kısıtı bu yüzden sonucu sınırlamıyor (çıkarım).

**G4.** Dayanak: §2 adım 4–7, §4, §6.
En çok ek kanıt gereken halka S4, yani A, B, C teoremlerinden ana eşitsizliğe uzanan kısım.
- Zincirin geri kalanı (S5→S8→S9→S10) belgede hesapla görülebilen, görece mekanik adımlardır; S1 ve S4 ise Lean önermesi düzeyinde okundu, gövdeleri okunmadı.
- S4 ise bütün yükü taşıyor: yalnız önerme ve dosya yorumu okundu, B'nin (ikinci moment) ve C'nin (bükmeler, Selmer, tek Sha, Galois) gövdeleri [O].
- Galois tarafında zayıf biçimlerin yayımlanmış teoremlerle tutarlılığı kimse tarafından denetlenmedi (§4, §6).
- Belgenin kendisi "ana fikir değil, güvence" diyor, ama bu da [Y].
Dolayısıyla S4'ün A, B, C'den gerçekten çıktığına güvenmek için ek kanıt gerekir. Bunu kanıtlayan bir okuma ya da derleme belgede yok.

**G5.** Dayanak: §0, §2, §4, §5, §6.
1. İspatın doğruluğu: export sorgusu, derleme ve çekirdek denetimi yapılmadı (§0, §6).
2. A, B, C teoremlerinin ve S4'ün ispat gövdeleri okunmadı; Galois/Selmer/Sha ve ikinci moment kısımları dahil.
3. S1'in iç ispatları (Laplace, Landau), d seçimi (§2 adım 2) ve beş teoremin `grh`'den türetilmesi okunmadı.
4. Ölçek seçimi (`Data/Sizes`, C_P sabiti, S6/S7 varlık ispatı) ayrıntılı okunmadı; ε < 1/100 ve m seçiminin gerekçeleri kaynakta yazılı değil.
5. Zayıf Galois biçimlerinin literatürle tutarlılığı denetlenmedi. Ayrıca S1–S10 çevirisini yalnız bir model denetledi (7 uyuşuyor, 3 küçük fark); özgün sürümle denklik de ispatlanmadı, iki sürüm bağımsız değil (§5).
