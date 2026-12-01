---
layout: evidence
title: "Kısa Lean ispatına okuma rehberi (birleşik sürüm: rehber + matematik metni)"
lang: tr
---

# Kısa Lean ispatına okuma rehberi (birleşik sürüm: rehber + matematik metni)

Sürüm 3 · 2026-12-01 · Kaynak: `lsernau/grh-lean` @ `72fead10`. Kardeş belge: özgün (uzun) sürümün rehberi.

**Bu rehber neyi söylemez:** ispatın doğru olup olmadığını. Bu sürüm için export sorgusu, derleme ve çekirdek denetimi yapılmadı.
İspat gövdelerinin çoğu okunmadı; okunanlar önermeler ve dosya yorumlarıdır.

**Nasıl okunur:** her iddianın yanında üç etiketten biri var.

- **[K]** kaynakta okundu; dosya:satır verilir (yollar `src/`e göre).
- **[Y]** yorum: bizim açıklamamız, kaynakta yazılı değil.
- **[O]** okunmadı: adı ya da yeri biliniyor, içi denetlenmedi.

Sayısal örnekler yalnız mekanizmayı göstermek içindir, ispatın gerçek değerleri değildir.

---

## 0. Bir paragrafta

Kısa sürüm, özgün ispatın aynı ifadelerini daha küçük bir kodla kanıtlıyor. Teori aynı, araçlar daha sade: kafes eğimlerinin
yerine bir Gram determinantı ve çarpım formülü, bütün Sha sınırının yerine yalnız tek parça, formal grup tahminlerinin yerine açık bir
normal form. [Y] Yol: asal sayma kalanına bir **üst** sınır koymak yeter; bu sınır bir "ana eşitsizlik"ten gelir; ana eşitsizlik
üç teoremden (A, B, C) çıkar. [K] aşağıdaki kartlar

**Ad uyarısı:** burada A, B, C ana eşitsizliğin üç girdisidir. Başka anlatımlarda aynı harfler `Main.lean`'in sonuçlarını
gösterebilir; karıştırmayın. [Y]

## 1. Ne ispatlanıyor

- `Main.lean` beş teoremi `New.grh`'den fonksiyonel denklemin simetrisiyle türetir; ifadeler özgünle bayt bayt aynı. [K] `src/Main.lean:5`

**İspatlanan beş teorem** [K] `src/Main.lean:5-23`; ifadeler `Statements.lean`'de:

| Teorem | Ne der |
|---|---|
| `riemannHypothesis` | Mathlib'in RH ifadesi |
| `riemannZeta_eq_zero_re` | ζ'nin aşikâr olmayan her sıfırının gerçel kısmı ½ (−2, −4, … ve s = 1 hariç) |
| `LFunction_ne_zero_of_half_lt_re` | her Dirichlet karakteri χ için Re s > ½'de L(s, χ) ≠ 0 (aşikâr karakterde s = 1 hariç) |
| `LFunction_eq_zero_re` | 0 < Re s < 1'deki her L(s, χ) sıfırının gerçel kısmı ½ |
| `…_of_isPrimitive` | aynısı ilkel karakterler için |

**RH'ye geçiş:** asıl ispatlanan üçüncüsüdür (`New.grh`, `src/New/Reduction/OneSidedBound.lean:239`), yani **sağ yarı düzlemde sıfırsızlık**. Gerisi ondan çıkar. Fonksiyonel denklem
sıfırları ρ ↦ 1 − ρ̄ ile yansıtır; ½'nin solunda bir sıfır olsaydı yansıması sağda olurdu. Bu yüzden 0 < Re s < 1'deki sıfırlar
Re s = ½ üzerinde kalır. ζ, aşikâr karakterin L-fonksiyonudur; RH bu yüzden özel durumdur. [Y] (türetmenin kendisi okunmadı [O])

## 2. Ana yol: sekiz adım

1. **Tek yönlü sınırdan sıfırsızlığa.** Kalan R(x) her uygun d için x^(β−1)'i aşmıyorsa, Re ρ > β'da L(ρ, ψ) ≠ 0. Kutuda bükülmüş sıfırı olmayan bir d seçilir, Laplace dönüşümünün kalıntısı negatif olamaz, Landau lemması ρ'daki kalıntıyı sıfıra zorlar. [K] `src/New/Reduction/Zeros/Criterion.lean:37`; iç ispatlar [O]
2. **d'nin seçimi.** Kötü asal sayısı O(X^(1−δ/2)); sınıftaki asallarda Σ log p/p ıraksadığından iyi bir d vardır. [K] `src/Lib/Analytic/QuadraticTwist.lean:796`; gövde [O]
3. **Kalanın sınırı.** m ∈ [√x, 2√x] ile R(x) ≤ φ(q₀)·log⁶ b / m + … ; m ≈ √x olduğundan ½ üssü çıkar. [K] `src/New/Reduction/OneSidedBound.lean:27-33`
4. **Ana eşitsizlik:** m·rem ≤ f·a·log⁵ b. Bir form ailesinin kovolümü iki yandan sınırlanır; dev ana terim iki tarafta sadeleşir, hiç hesaplanmaz. [K] `src/New/Reduction/MainInequality.lean:87`
5. **Teorem A, kısa formlar.** Türevin boyutu eksi asal kalanlardaki zorunlu bölünebilirlik; her theta yükseltmesi bölünebilirliği bir kez daha ekler. [K] `src/New/Reduction/ShortAndEnough.lean:254`
6. **Teorem B, yeterince form.** Küçük ikinci moment, az sayıda ötelemenin hedefi gerdiğini verir. [K] `src/New/Reduction/ShortAndEnough.lean:448`; ikinci moment `src/New/Spanning/SecondMoment/SpanningTheorem.lean:270`, gövdeler [O]
7. **Teorem C, tam formlar uzundur.** Tam bir ailenin hacmi aşağıdan sınırlı (çarpım formülü). Galois tarafı **yalnız burada** girer. [K] `src/New/Determinant/Twist/LongForms.lean:214`
8. **Beş teorem.** Adım 1'deki ölçüt `grh`'de bu sınırla uygulanır. [K] `src/New/Reduction/OneSidedBound.lean` (satır 239)


## 2b. Ana zincir, matematik notasyonunda

Aşağıdaki on önerme Lean'deki önermelerin çevirisidir (ispatları değil); ayrı bir model kaynağa karşı denetledi (7 uyuşuyor, 3 küçük fark, düzeltildi). Ölçek koşulları (S2) ve seçimler (S6, S7) rehberin geri kalanında yok; hesap soruları için buraya bakın.

### Gösterim

- q₀: 18480'in pozitif bir katı; d: d ≡ q₀/2 − 1 (mod q₀) olan bir asal; φ: Euler fonksiyonu.
- λ(n) = Λ(n)·(1 − (n/d)), n ≡ 1 (mod q₀) ise; aksi hâlde 0. (n/d) Legendre sembolü, Λ von Mangoldt fonksiyonu.
- Kalan: $R_{q_0}(y) = \sum_{n \le y} \lambda(n)\left(\frac1n - \frac1y\right) - \frac{\log y}{\varphi(q_0)} - c$, burada c, $R \to 0$ yapan sabit.
- Veri D: tam sayı ölçekleri x, x₁, b; a = x·b; tam sayı m (bir 2 kuvveti); f = E cisminin sonsuz yer sayısı.

### Önermeler S1–S10 [K]

**S1 · Tek yönlü ölçüt** (`New/Reduction/Zeros/Criterion.lean:37`).
8 | q₀, d₀ ≡ 7 (mod 8), (d₀, q₀) = 1, β > ½ olsun. Her d ≡ d₀ (mod q₀) asalı için yeterince büyük x'lerde
$R_{q_0}^{(d)}(x) \le x^{\beta-1}$ ise, her ψ mod q₀ ve Re ρ > β, ρ ≠ 1 için $L(\rho,\psi) \neq 0$.

**S2 · Ölçek koşulları** (`New/Reduction/MainInequality.lean:80-85`, `New/Reduction/Data/Sizes.lean:44-63`).
$(\log b)^{100} \le x,\quad x^{10^6} \le x_1,\quad x_1^{10^6} \le b,\quad (\log x_1)^6 \le \log b,\quad \log\log b \ge 10^{12}\,C_P$.

**S3 · m'nin aralığı** (`New/Reduction/Data/AdmissibleData.lean:113-114`, `Sizes.lean:69`).
$\sqrt{x} \le m \le 2\sqrt{x}$, yani $x \le m^2 \le 4x$.

**S4 · Ana eşitsizlik** (`New/Reduction/MainInequality.lean:87-88`).
$m \cdot \mathrm{rem} \le f \cdot a \cdot \log^5 b$.

**S5 · Kalanın sınırı** (`New/Reduction/OneSidedBound.lean:33-35`).
$R_{q_0}(x) \le \dfrac{\varphi(q_0)\,\log^6 b}{m} + |R_{q_0}(x_1)| + \log b\cdot|R_1(x_1)|$.

**S6 · Verinin varlığı ve ölçekler** (`New/Reduction/OneSidedBound.lean:68-76`).
Sabit P = (q₀, d) ve 0 < ε < 1/100 için yeterince büyük her **tam sayı** x'te bir D vardır: $D.x = x$, $\log b \le 2x^{\varepsilon}$, $\sqrt{x} \le m$, $x^{\varepsilon/12} \le \log x_1$.

**S7 · m ve b'nin seçimi** (`New/Reduction/Data/Existence.lean:898-906`, docstring 890-897). Yeterince büyük her tam sayı x için:
m, √x'ten büyük ya da eşit en küçük 2 kuvveti; $x_1 = \lfloor \exp(x^{\varepsilon/6}) \rfloor$; b, $\exp(x^{\varepsilon})$'u aşan, $q_1 x_1$'in en küçük katı;
$x^{\varepsilon} \le \log b \le x^{\varepsilon}+1$.

**S8 · Tam sayılarda tek yönlü sınır** (`New/Reduction/OneSidedBound.lean:123-128`).
0 < ε < 1/100 için yeterince büyük tam sayı x'lerde $R_{q_0}(x) \le (64\,\varphi(q_0) + 3)\, x^{-1/2 + 6\varepsilon}$.

**S9 · Gerçel sayılarda** (`New/Reduction/OneSidedBound.lean:198-203`).
18480 | q₀, d asal ve d ≡ q₀/2 − 1 (mod q₀) ve her ε > 0 için yeterince büyük y'lerde $R_{q_0}(y) \le y^{-1/2+\varepsilon}$.

**S10 · Sonuç** (`New/Reduction/OneSidedBound.lean:239`).
Her Dirichlet karakteri χ ve Re s > ½ için $L(s,\chi) \ne 0$ (aşikâr karakterde s = 1 hariç). İspat: q₀ = 18480·q, d₀ = q₀/2 − 1
ve ½ < β < Re ρ ile S1, S9'la uygulanır.

### Zincir

S6/S7 → S2, S3 sağlanır → S4 → S5 → (S7'deki log b ≈ x^ε ve S3'teki m ≥ √x ile) S8 → S9 → S1 → S10.

**Üç seçimin nedeni, hesapla** [Y: kaynaktaki önermelerden hesap, kaynakta yorum olarak yazmıyor]:
- ε < 1/100: S2'deki (log b)^100 ≤ x ile S7'deki log b ≥ x^ε birlikte x^(100ε) ≤ x verir.
- x₁ = exp(x^(ε/6)): S2'deki (log x₁)^6 ≤ log b bu seçimle tam sınırda sağlanır.
- 64 sabiti: log b ≤ 2x^ε ve m ≥ √x ile log⁶ b / m ≤ 64·x^(6ε−1/2).

## 3. Altı fikir, kısa sürümde

| Fikir | Kısa sürümdeki karşılığı | Etiket |
|---|---|---|
| 1 · Tek yönlü sınır yeter | `LFunction_ne_zero_of_primeRemainder_le`, `Criterion.lean:37` | [K] |
| 2 · Yardımcı cisim, iyi d | tek asal d, q₀ = 18480·q; `QuadraticTwist.lean:796` | [K] |
| 3 · Zorunlu bölünebilirlik | θ(ϖz) için açık normal form W·exp(c_ϖ Ξ), `src/New/Derivatives/FormalGroup/Exponent.lean:702` | [K]; dört adımlı ispat [O] |
| 4 · Boyut–bölünebilirlik çatışması | `star_inequality`; Gram determinantı, `src/New/Reduction/Lattices/TwistedLattice.lean:477` | [K] |
| 5 · Yineleme ve ½ | m ∈ [√x, 2√x], `OneSidedBound.lean:27-31` | [K] |
| 6 · Yeterince nesne, küçük paydalar | ikinci moment (B); bükmeler → Selmer → tek Sha (C) | [K] |

**Fikir 5, kaynaktan hesap** [K] (ayrıntı: `moduller/yarim-uss-turetimi.md`):
- m, √x'ten büyük ya da eşit en küçük 2 kuvveti (`src/New/Reduction/Data/Existence.lean:378`); log b ≈ x^ε (`:892-897`).
- R(x) ≤ φ(q₀)·log⁶ b / m + … ≤ (64 φ(q₀) + 3)·x^(−1/2 + 6ε) (`src/New/Reduction/OneSidedBound.lean:123-152`).
- ½, m ≥ √x seçiminden; 6ε kaybı log⁶ b'den geliyor.
- m'nin neden daha büyük seçilmediği kaynakta bir yorum olarak yazmıyor; üst sınır yalnız ölçek tablosunu besliyor. [O]

**Fikir 5 için oyuncak örnek** (gerçek değer değil): kazanç m ile doğrusal, maliyet m²/x ise en iyi m = √x ve hata x^(−1/2)
ölçeğinde. Maliyet m³ olsaydı üs −⅓ olurdu. [Y] (sieve-to-spectrum'da sınandı.)

## 4. Galois tarafı ne yapıyor (Q5)

- **Görevi:** C teoremi için gereken bükmelerin, kongrüansları az olacak biçimde var olması. [K] `src/New/Determinant/Twist/LongForms.lean:139`
- **Zincir:** bükmeler → Selmer sayımı → Ribet tipi argüman; bütün Sha değil, **yalnız tek sınıflar**. [K] `src/Lib/Cyclotomic/OddSha.lean:645`
- **Galois temsilleri zayıf biçimde:** Hecke polinomlarıyla yalnız Frobenius'ların çoğunda uyum. Shimura modeli ve ℓ-adik kohomoloji bunu üretmek için var. [K] `src/Lib/GaloisRep/Main/AllRanks.lean:465`
- **Özet:** Galois tarafı paydaları denetler; ana fikir değil, bedeli küçük tutan güvence. [Y]
- Zayıf biçimlerin yayımlanmış teoremlerle tutarlılığı: kimse tarafından denetlenmedi. [O]

## 5. Özgünden ne değişti

| Özgün | Kısa | Ne kaldı |
|---|---|---|
| kafes eğimleri, eğim eşitsizliği | Gram determinantı + çarpım formülü | boyut–bölünebilirlik çatışması (fikir 4) |
| bütün Sha uzunlukları, x^400'e kadar | yalnız tek parça | paydaların denetimi (fikir 6) |
| formal grup tahminleri, gam(p) | açık normal form | zorunlu bölünebilirlik (fikir 3) |
| asal çifti (q, d) | tek asal d | yardımcı cisim (fikir 2) |

Eşleşmeler kavram düzeyinde; denklik ispatlanmadı. İki sürüm bağımsız değil: biri ötekinden, model yardımıyla yapıldı. [Y]

## 6. Açık kalanlar

| Konu | Durum |
|---|---|
| İspatın doğruluğu | bu rehberin konusu değil; derleme yok |
| İspat gövdeleri | çoğu okunmadı |
| Zayıf biçimlerin literatürle tutarlılığı | denetlenmedi |
| Ölçek seçimi (`Data/Sizes`) | ayrıntısı okunmadı |
| İnsan okuyucu | bu rehberi henüz kimse denemedi |

## 7. Bu rehber nasıl yapıldı

Kısa sürümün kendi yolunda altı tur kaynak okuması (yaklaşık 1.500 satır), iki okuyucu turu ve 8 adımlı rotanın özetidir. Model
okuyucularda Q5 2 puana ulaştı. Bu rehber henüz bir okuyucu turunda sınanmadı.
