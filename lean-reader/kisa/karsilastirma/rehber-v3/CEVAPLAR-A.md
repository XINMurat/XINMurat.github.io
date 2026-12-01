---
layout: evidence
title: "Rehber turu v3 · cevaplar (okuyucu A)"
lang: tr
---

# Rehber turu v3 · cevaplar (okuyucu A)

## T1 · Kayıp nereden

Dayanak: KISA-REHBER §3 "Fikir 5, kaynaktan hesap" [K]; §2 adım 3.

(a) Kalanın ilk terimi φ(q₀)·log⁶ b / m. Kaynakta log b ≈ x^ε seçiliyor, dolayısıyla
- log⁶ b ≈ (x^ε)⁶ = x^(6ε),
- m ≥ √x = x^(1/2) olduğundan 1/m ≤ x^(−1/2),
- çarpım: x^(6ε) · x^(−1/2) = x^(−1/2 + 6ε).

Rehber de açıkça yazıyor: "½, m ≥ √x seçiminden; 6ε kaybı log⁶ b'den geliyor." 6ε, log b'nin altıncı kuvvetinden geliyor.

(b) log b ≈ x^(2ε) olsaydı: log⁶ b ≈ (x^(2ε))⁶ = x^(12ε), 1/m ≤ x^(−1/2), yani üs −1/2 + 12ε olurdu.
(Bu hesabı ben yaptım; rehberde yalnız x^ε durumu var. Öteki terimlerin ("…") ve sabitin (64 φ(q₀) + 3) aynı kaldığı varsayımı belge dışı.)

## T2 · Başka bir m

Dayanak: KISA-REHBER §2 adım 1 (ölçüt, `Criterion.lean:37`) ve adım 3; §3 fikir 5.

(a) Yalnız m ≥ x^0,4 olsaydı: 1/m ≤ x^(−0,4) ve log⁶ b ≈ x^(6ε), dolayısıyla ilk terim ≤ φ(q₀)·x^(6ε)·x^(−0,4) = x^(−0,4 + 6ε) (sabit çarpanıyla). Üs: −0,4 + 6ε. Burada log b ≈ x^ε seçiminin değişmediği ve "…" terimlerinin baskın çıkmadığı varsayılıyor; bu varsayım belge dışı.

(b) Ölçüte göre R(x) ≤ x^(β−1) ise Re ρ > β'da L(ρ, ψ) ≠ 0.
- β − 1 = −0,4 + 6ε ⇒ β = 0,6 + 6ε.
- Sıfırsızlık bölgesi: Re s > 0,6 + 6ε. ε → 0 alındığında en fazla Re s > 0,6 çıkar. Re s > ½'ye ulaşılmaz; aradaki ½ < Re s ≤ 0,6 şeridi açık kalır.
(Hesap benim yorumum [Y]. Mekanizma ise KISA-REHBER §2 adım 1 ve §3'teki oyuncak örnekte var: üs m seçiminden gelir.)

## T3 · Sürümler arası eşleştirme

Dayanak: KISA-REHBER §5 tablosu (a–d) ve §3 tablosu (e, f); UZUN-REHBER §3 (fikir başlıkları). KISA §5'e göre eşleşmeler kavram düzeyinde, denklik ispatlanmadı [Y].

| Uzun sürüm öğesi | Kısa sürümdeki karşılığı | Fikir |
|---|---|---|
| (a) kafes eğimleri, eğim eşitsizliği | Gram determinantı + çarpım formülü (`star_inequality`, `TwistedLattice.lean:477`) | 4 · boyut–bölünebilirlik çatışması |
| (b) bütün Sha uzunlukları, x^400'e kadar | yalnız tek parça (tek Sha sınıfları, `OddSha.lean:645`) | 6 · yeterince nesne, küçük paydalar |
| (c) gam(p) ile formal grup tahminleri | açık normal form W·exp(c_ϖ Ξ) (`Exponent.lean:702`) | 3 · zorunlu bölünebilirlik |
| (d) asal çifti (q, d) | tek asal d, q₀ = 18480·q (`QuadraticTwist.lean:796`) | 2 · yardımcı cisim |
| (e) Landau penceresi `landauWindow` | `LFunction_ne_zero_of_primeRemainder_le`, `Criterion.lean:37` (Landau lemması burada) | 1 · tek yönlü sınır yeter |
| (f) m ∈ [x^(1/2−ε/16), 2x^(1/2−ε/16)] | m ∈ [√x, 2√x], `OneSidedBound.lean:27-31` | 5 · yineleme ve ½ |

Not: (e) ile (f) KISA §5'teki "özgünden ne değişti" tablosunda yok. Onları KISA §3'teki fikir tablosundan eşledim.

## T4 · Ne okundu, ne okunmadı

1. **[K].** KISA §3 fikir 5: `Existence.lean:378`.
2. **[O].** KISA §3 fikir 5'e göre nedeni kaynakta yorum olarak yazmıyor. Yani önerme rehberle çelişiyor: rehber bunu açıklanmış olarak değil, okunmamış/yazılmamış olarak sunuyor.
3. **[K].** UZUN §3 fikir 6: `HypV` → `DIVinN` → `LinkDIV`, `DivinNOfHypV.lean:10-11`.
4. **[Y].** Hem UZUN §3 fikir 6 "Özet" hem KISA §4 "Özet".
5. **[Y].** UZUN §3 fikir 3. Toplam özdeşliği yorum; gam(p) = p/(p² − 1) tanımı ise [K] (`FormalGroupSystem.lean:51`).
6. **[O].** KISA §4 ve §6: zayıf biçimlerin literatürle tutarlılığını kimse denetlemedi.

## T5 · Neden yalnız üst sınır

Dayanak: UZUN §3 fikir 1 ve fikir 2; KISA §2 adım 1.

Sağ yarı düzlemde bir sıfır olsaydı hata iki yönde de büyük olurdu. Bu yüzden hatanın x^(β−1)'i yukarıdan aşmadığını göstermek, Re ρ > β'daki sıfırı dışlar [Y]. Mekanizma şöyle: Laplace dönüşümünün kalıntısı negatif olamaz, Landau lemması da ρ'daki kalıntıyı sıfıra zorlar [K, iç ispat O]. Pozitif ağırlıklar tek başına yetmez, çünkü kalıntıların işareti de denetlenmeli. Ağırlıklı toplamda bükülmüş L-fonksiyonlarının sıfırları ters işaretle girer. Kutuda bükülmüş bir sıfır olsaydı, aradığımız sıfırın katkısını iptal edebilirdi. Bu yüzden sıfırsız kutulu bir d (ya da (q, d) çifti) seçilir [Y]. UZUN'a göre bu durum Lean dışında küçük bir deneyde gösterildi (KS-07) [Y].

---

Okunan dosyalar:
1. riemann-lean/rontgen-out/rehber/UZUN-REHBER.md
2. grh-lean/rontgen-out/rehber/KISA-REHBER.md
3. lean-karsilastirma/rehber-v3/GOREVLER.md
