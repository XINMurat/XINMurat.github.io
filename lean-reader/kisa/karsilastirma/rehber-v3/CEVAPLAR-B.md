---
layout: evidence
title: "Cevaplar (okuyucu B)"
lang: tr
---

# Cevaplar (okuyucu B)

## T1 · Kayıp nereden

Dayanak: KISA-REHBER §3, "Fikir 5, kaynaktan hesap" [K]; §2 adım 3.

(a) Sınır R(x) ≤ φ(q₀)·log⁶ b / m + … biçiminde. Rehbere göre log b ≈ x^ε. Bu durumda:
- log⁶ b ≈ (x^ε)⁶ = x^(6ε)
- m ≥ √x olduğundan 1/m ≤ x^(−1/2)
- çarpınca x^(6ε) · x^(−1/2) = x^(−1/2 + 6ε)

Yani ½ üssü m ≥ √x seçiminden, 6ε kaybı ise log⁶ b'deki altıncı kuvvetten geliyor. Rehber de bunu açıkça yazıyor: "6ε kaybı log⁶ b'den geliyor".

(b) Bu bir varsayımsal hesap; rehber yalnız mekanizmayı veriyor, sonucu belge dışı:
- log b ≈ x^(2ε) ise log⁶ b ≈ (x^(2ε))⁶ = x^(12ε)
- x^(12ε) · x^(−1/2) = x^(−1/2 + 12ε)

Bu yüzden üs −1/2 + 12ε olurdu. "…" ile geçilen öteki terimler ve sabit (64 φ(q₀) + 3) bu kayıptan etkilenmediği sürece sonuç budur. Bu terimlerin içeriği belgede yok.

## T2 · Başka bir m

Dayanak: KISA-REHBER §2 adım 1 (ölçüt, Criterion.lean:37) ve adım 3; §3 Fikir 5. Hesap belge dışı.

(a) İlk terim φ(q₀)·log⁶ b / m. m ≥ x^0,4 ve log⁶ b ≈ x^(6ε) ile:
- 1/m ≤ x^(−0,4)
- x^(6ε) · x^(−0,4) = x^(−0,4 + 6ε)

İlk terim x^(−0,4 + 6ε) ile sınırlanırdı.

(b) Ölçüte göre R(x) ≤ x^(β−1) ise Re ρ > β'da L ≠ 0 olur. Eşitlersek:
- β − 1 = −0,4 + 6ε
- β = 0,6 + 6ε

Sıfırsızlık en fazla Re s > 0,6 + 6ε bölgesinde çıkardı. ε küçültüldükçe bu bölge Re s > 0,6'ya yaklaşır, ama ½'ye inmez. Kalanın "…" terimlerinin bundan kötü olmadığı varsayılıyor; o terimler belgede yok.

## T3 · Sürümler arası eşleştirme

Dayanak: KISA-REHBER §5 tablosu (a–d) ve §3 tablosu (e, f); UZUN-REHBER §3.

| Uzun sürüm öğesi | Kısa sürümdeki karşılığı | Fikir |
|---|---|---|
| (a) kafes eğimleri, eğim eşitsizliği | Gram determinantı + çarpım formülü (`star_inequality`, TwistedLattice.lean:477) | 4 |
| (b) bütün Sha uzunlukları, x^400'e kadar | yalnız tek parça, yani tek Sha sınıfları (OddSha.lean:645) | 6 |
| (c) gam(p) ile formal grup tahminleri | θ(ϖz) için açık normal form W·exp(c_ϖ Ξ) (Exponent.lean:702) | 3 |
| (d) asal çifti (q, d) | tek asal d, q₀ = 18480·q (QuadraticTwist.lean:796) | 2 |
| (e) Landau penceresi `landauWindow` | `LFunction_ne_zero_of_primeRemainder_le`, Criterion.lean:37 | 1 |
| (f) m ∈ [x^(1/2−ε/16), 2x^(1/2−ε/16)] | m ∈ [√x, 2√x] (OneSidedBound.lean:27-31) | 5 |

Not: (e) ve (f) §5'teki "Özgünden ne değişti" tablosunda yok. Bu ikisini fikir tablosunun (§3) aynı satırına düşmelerinden eşledim. KISA-REHBER §5'e göre eşleşmeler kavram düzeyindedir ve denklik ispatlanmamıştır [Y].

## T4 · Ne okundu, ne okunmadı

1. **[K]**. KISA-REHBER §3, Fikir 5 hesabı (Existence.lean:378).
2. **[O]**. KISA-REHBER §3: nedenin kaynakta yorum olarak yazmadığı söylenir; satır [O] etiketlidir. Yani önerme rehberce desteklenmiyor.
3. **[K]**. UZUN-REHBER §3, Fikir 6 (`HypV` → `DIVinN` → `LinkDIV`, DivinNOfHypV.lean:10-11).
4. **[Y]**. İki rehberde de "Özet" satırı [Y] etiketli (UZUN §3 Fikir 6; KISA §4).
5. **[Y]**. UZUN-REHBER §3, Fikir 3: cebirsel özdeşlik; kaynakta yazmıyor. Kaynakta okunan [K] biçim gam(p) = p/(p² − 1)'dir.
6. **[O]**. KISA-REHBER §4 ve §6: literatürle tutarlılık kimse tarafından denetlenmedi. Önerme rehberce desteklenmiyor.

## T5 · Neden yalnız üst sınır

Dayanak: UZUN-REHBER §3 Fikir 1 ve Fikir 2 [Y]; KISA-REHBER §2 adım 1 [K].

Sağ yarı düzlemdeki bir sıfır, hatayı iki yönde de büyütür. Bu yüzden hatanın x^(β−1)'i aşmadığını gösteren bir üst sınır, Re s > β'da sıfır olmadığını vermeye yeter. Mekanizma şöyle işler: Laplace dönüşümünün kalıntısı negatif olamaz, Landau lemması da ρ'daki kalıntıyı sıfıra zorlar. Pozitif ağırlıklar tek başına yetmez, çünkü kalıntıların işareti de gerekir. Bükülmüş L-fonksiyonlarının sıfırları toplama ters işaretle girer ve aranan sıfırın katkısını iptal edebilir. Bu nedenle kutusunda bükülmüş sıfır olmayan bir d seçilir. Kutu boşsa işaret bilgisi korunur. (Pozitif ağırlığın yetmediğini Lean dışında küçük bir deney gösterdi [Y].)

---

Okunan dosyalar:
1. riemann-lean/rontgen-out/rehber/UZUN-REHBER.md
2. grh-lean/rontgen-out/rehber/KISA-REHBER.md
3. lean-karsilastirma/rehber-v3/GOREVLER.md
