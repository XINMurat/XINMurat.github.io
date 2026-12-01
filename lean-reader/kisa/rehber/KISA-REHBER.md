---
layout: evidence
title: "Kısa Lean ispatına okuma rehberi"
lang: tr
---

# Kısa Lean ispatına okuma rehberi

Sürüm 4 · 2026-12-01 · Kaynak: `lsernau/grh-lean` @ `72fead10`. Kardeş belge: özgün (uzun) sürümün rehberi.

**Bu rehber neyi söylemez:** ispatın doğru olup olmadığını. Bu sürüm için export sorgusu, derleme ve çekirdek denetimi yapılmadı.
İspat gövdelerinin çoğu okunmadı; okunanlar önermeler ve dosya yorumlarıdır. İstisna: dört dosyanın gövdesi matematik diline çevrildi ve kör denetlendi (OneSidedBound, MainInequality, LongForms, FitTwistsExist; `matematik/ispatlar/`).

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
| İspat gövdeleri | çoğu okunmadı; dördü çevrildi ve denetlendi (`matematik/ispatlar/`) |
| Zayıf biçimlerin literatürle tutarlılığı | denetlenmedi |
| Ölçek seçimi (`Data/Sizes`) | ayrıntısı okunmadı |
| İnsan okuyucu | bu rehberi henüz kimse denemedi |

## 7. Bu rehber nasıl yapıldı

Kısa sürümün kendi yolunda altı tur kaynak okuması (yaklaşık 1.500 satır), iki okuyucu turu ve 8 adımlı rotanın özetidir. Model
okuyucularda Q5 2 puana ulaştı. Bu rehber iki okuyucu turunda (okuyucu-rehber-v1, -v2) ve zor görevli bir turda (rehber-v3) sınandı.
