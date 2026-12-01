---
layout: evidence
title: "Cevaplar"
lang: tr
---

# Cevaplar

**G1.** Zincir, `grh` (OneSidedBound 236–239) hedefinden geriye doğru okunur. Bu okuma kısmen çıkarımdır, çünkü ispat gövdeleri belgede yok.

1. `grh`, L-fonksiyonlarının re s > 1/2 için sıfırlanmadığını söyler. Belgede yalnız ifade var, ispat gövdesi yok.
2. Criterion (30–42) tek yönlü ölçüt verir: β > 1/2 ve her d ≡ d₀ asalı için `primeRemainder ≤ x^(β-1)` ise re ρ > β için L ≠ 0.
3. `eventually_primeRemainder_le_rpow` (196–203) bu girdiyi sağlar: R(y) ≤ y^(-1/2+ε). β = 1/2+ε alınırsa üs tutar. Bu eşleştirme tahmindir, belgede açık yazmıyor.
4. Tam sayılarda sınır `eventually_primeRemainder_natCast_le` (118–128) ile gelir: (64φ(q₀)+3)·x^(-1/2+6ε).
5. Bu sınır `Data.primeRemainder_le` (21–35) ile çıkar: φ log⁶b/m + |R(x₁)| + log b·|R₁(x₁)|.
6. Veri, `eventually_exists_data` ve `..._scales` ile var edilir. Bu veri `star_inequality` (80–88) için gereken ölçekleri taşır.

Tamsayıdan reel y'ye geçiş ve ε → 6ε yeniden ölçekleme belgede yok, tahmin.

**G2.** ½ üssü, m'nin √x mertebesinde seçilmesinden gelir.

- `m_sq_mem_Icc` (63–65): x ≤ m² ≤ 4x.
- `eventually_exists_data`: m, √x ≤ n koşuluyla en küçük 2 kuvvetidir.
- `Data.primeRemainder_le` ilk terimi φ·log⁶b/m verir. log b ≤ 2x^ε ve m ≥ √x ile bu terim 64φ·x^(6ε)/√x olur. Bu, 64φ(q₀) sabitini ve -1/2+6ε üssünü açıklar.

m ~ x^0,4 olsaydı ilk terim ~ x^(-0,4+6ε) olurdu. Ölçüt (β-1 = -0,4+ε) ancak β ≈ 0,6 için çalışır ve sıfırsızlık yalnız re ρ > 0,6 yarım düzleminde çıkardı. 1/2'ye inilemezdi.

Bu çıkarım belgedeki yapıdan okunuyor. Daha küçük m için `star_inequality`'nin geçerli olup olmayacağı belgede yok. m'nin neden x ile ½ üssüyle bağlı olması gerektiği de belgede yok, tahmin.

**G3.** Belge bunu doğrudan açıklamıyor. Yalnız hipotez olarak yazıyor (`hε_lt`: ε < 1/100, birkaç lemmada).

Belgeden okunabilen ipucu şu. Admissible data (`logB_pow_le_x`, 58–60) için (log b)^100 ≤ x gerekir. `eventually_exists_data` ise x^ε ≤ log b verir. Bu ikisi birlikte x^(100ε) ≤ x yani ε ≤ 1/100 gerektirir. Katı eşitsizlik muhtemelen +1 payını ve sabitleri tolere etmek içindir. Bu bir tahmindir.

Eksik olanlar:
- Neden tam 100 üssünün gerektiği. Bunun `star_inequality` ispatından geldiği düşünülebilir ama belgede yok.
- `Data` yapısının alanları.
- `eventually_exists_data` ispatı.
- Küçük ε'dan her ε > 0'a geçişin neden yeterli olduğu.

**G4.** En çok ek kanıt isteyen halka `star_inequality`'dir: D.m · totalRemainder ≤ f·a·log⁵b (80–88).

- Zincirin sayısal gücü buradan geliyor. `Data.primeRemainder_le` ve onunla birlikte GRH sonucu buna yaslanıyor.
- Belgede yalnız ifade var. `Data`, `Parameters`, `totalRemainder`, `f`, `a`, `constantBound` tanımları ve ispat gövdesi yok.
- `Existence` docstring'i sayı cisimleri, seyrek sonsuz yer kümesi ve p₀p₁ = αᾱ, N = ββ̄ gibi ağır nesneler anıyor. Bunların asıl eşitsizliğe nasıl bağlandığı belgeden görünmüyor.

İkinci zayıf nokta, `Data.primeRemainder_le`'deki |R(x₁)| ve log b·|R₁(x₁)| terimlerinin x^(-1/2+6ε) altında "+3" ile nasıl sınırlandığıdır. Bu da belgede yok.

**G5.** Önem sırasıyla doğrulanamayanlar:

1. Hiçbir ispat gövdesi görünmüyor. `sorry` ya da aksiyom içermediği, derlendiği belgeden doğrulanamaz.
2. `star_inequality`'nin doğruluğu ve `Data`, `totalRemainder`, `f`, `a` tanımları belgede yok.
3. |R(x₁)| ve |R₁(x₁)| terimlerinin x^(-1/2+6ε) altında nasıl sınırlandığı belgede yok. R₁ tanımı da yok.
4. Halkaların birbirine uyduğu belgede gösterilmiyor:
   - d ≡ q₀/2-1 koşulundan d₀%8=7 ve d₀ ile q₀'ın aralarında asal olması (hd₀_cop);
   - tamsayıdan reel y'ye geçiş;
   - ε → 6ε;
   - keyfi modül ve karakterin 18480'in katı q₀'a indirgenmesi.
5. `DirichletLNonvanishingRightOfHalf` tanımının tam kapsamı belgede yok. Bu, ifadenin gerçek GRH'ye eşdeğer olup olmadığını belirler.
