---
layout: evidence
title: "Kısa sürüm — okuma turu 1: ana eşitsizlik → A, B, C"
lang: tr
---

# Kısa sürüm — okuma turu 1: ana eşitsizlik → A, B, C

Kaynak: `lsernau/grh-lean` @ `72fead10`, okunabilir baskı (`grh/src`). Bu yol **yalnız kısa sürüme** aittir; özgün
sürümün notları (`riemann-lean/rontgen-out`) burada kullanılmadı. Karşılaştırmalar
`lean-karsilastirma/` altında. Bu notlar ispatın doğruluğunu değerlendirmez.

Harita: 805 dosya, 477.151 satır; `Main.lean`'den her dosyaya ulaşılıyor, en uzak 22 adım (`../yapi.md`).

## Zincirin tepesi

- `Main.lean` beş teoremi `New.grh`'den türetir; `riemannHypothesis := New.zeta_zeros_on_line New.grh` (`src/Main.lean:5`).
- `New.grh : DirichletLNonvanishingRightOfHalf` (`New/Reduction/OneSidedBound.lean:239`): χ mod q için q₀ = 18480·q
  ve d₀ = 9240·q − 1 sınıfındaki asallarla tek yönlü ölçüt uygulanır; ρ = 1 durumu Dirichlet teoremidir.
- Tek yönlü sınır `Data.primeRemainder_le` ile ana eşitsizliğe bağlanır (`OneSidedBound.lean:30-37`):
  R_{q₀}(x) ≤ φ(q₀) log⁶ b / m + |R_{q₀}(x₁)| + log b · |R₁(x₁)|.

## Ana eşitsizlik — `star_inequality`

`New/Reduction/MainInequality.lean:87-88`: **m · rem ≤ f · a · log⁵ b.** Dosya başlığı (`:4-15`) yapıyı tek satırda
verir: `mainAmount ≤ (V + 2δ)/dim ≤ mainAmount − (n/dim)·m·rem`; alt sınır C, üst sınır A ve B'den; **ana terim
sadeleşir.** İspatın adımları:

1. B'den bir öteleme kümesi `t` ve hedefin en az (1 − 4/b²)·dim boyutunu geren görüntüler (`:92-95`).
2. A(a): kısa ve her yerde tam (integral) kaynak formları kaynağı gerer (`:101-104`).
3. Bu görüntülerden doğrusal bağımsız bir aile `y`, n ≥ (1 − 4/b²)·dim (`:107-115`).
4. Kovolüm üst sınırı: her formun kare uzunluğu ≤ exp(logNormSq) → Hadamard (`covolumeLe_of_normSqAt_le`) (`:118-122`).
5. İndeks üst sınırı A(b)'den (`:124-133`).
6. C ile karşılaştırma; `targetDim · mainAmount` terimleri birbirini götürür (`:136-145`).
7. n ≥ dim/2 ile bölme; hatalar f·a·log⁵ b'den küçük mertebede (`:147-157`).

Başlıktaki "ne nerede sadeleşir" listesi (`:35-51`) ve hata tablosu (`:53-62`) okuma rotası için hazır bir dizin:
boyut hatası f·a·log⁴ b (A(a)), indeks 20·log(1+2b²)·f·a·log³ b (A(b), B), kovolüm 3·f·a·log⁴ b (C).

## Üç teorem

| Teorem | Bildirim | Ne söylüyor |
|---|---|---|
| A (a) | `span_short_integralRamified_eq_top` (`New/Reduction/ShortAndEnough.lean:242-257`) | Kaynak, her asalda tam olan ve m kaldırımlık zincirin her eşleniğinde ‖Θ₁ s𝔭 φ‖² ≤ exp(main − m·rem + f·a·log⁴ b) sağlayan formlarca gerilir. `main = m·k·Σ_τ (s_∞ − s_fin)`: türev boyutu eksi bölünebilirlik asal toplamı. |
| A (b) | `indexLe_normalizedPoincare` (`:370-378`) | Öteleme ailesinin logaritmik indeksi ≤ #t · dim src · 2·f·a·log³ b. |
| B | `enough_forms` (`:443-452`) | #t · dim src ≤ 5·dim·log(1+2b²) ötelemeyle hedefin (1 − 4/b²) kadarı gerilir. |
| C | `integral_forms_long` (`New/Determinant/Twist/LongForms.lean:208-214`) | Bağımsız, hedefi neredeyse dolduran aile için c + 2δ ≥ d·(mainAmount − 3·f·a·log⁴ b). |

## Galois tarafı nereden giriyor (önceki boşluk)

- C'nin girdileri (`LongForms.lean:1-23`): tamamlayıcı formlar, her asal ve ι : ℂ ≃ ℚ̄_l için bir bükme ξ_ι,
  kaldırımların injektifliği ve Z(1)/Z(ξ_ι) oranının yüksekliği.
- O bükmeler `exists_hasSmallRatios_heightLe_liftDeterminant_div` (`:134-142`) ile gelir; dosya
  `New.Congruences.FitTwistsExist`'i import eder (`:1`).
- `New/Congruences/FitTwistsExist.lean:1-43`: "Selmer grubu argümanının sonucu". Her asal ℓ ve ι için ilk m kuvveti az
  kongrüans taşıyan bir bükme var; kaldırımlara izdüşümlerin paydaları ile Hecke değer oranlarının bölünebilirliği,
  yüksekliklerin karşılayabileceği bir toplama sığar. Literatür: Prasanna 2006, Klosin 2009, Mazur–Rubin 2010.
  Galois temsilleri `New.Selmer.IsMainSummand` üzerinden girer.

**Yani:** Galois/Euler sistemi tarafı yalnız **C teoremine**, bükmelerin seçimi üzerinden giriyor. A ve B bu
tarafı kullanmıyor (bu turda okunan import'lara göre; tam import konisi kontrol edilmedi).

## Sonraki tur için açık sorular

1. `mainAmount` içindeki `s_∞` (`jetSize`) ve `s_fin` (`primeSum`) nasıl tanımlı? CM türevlerinin zorunlu
   bölünebilirliği burada mı? → `New/UpperBound`, `New/Derivatives`.
2. Seesaw özdeşliği nerede? → `D.seesawConst` (`ShortAndEnough.lean` başlığı).
3. `New/Congruences/Selmer` ve `GaloisRepresentations`: hangi literatür teoremleri ispatsız girdi, hangileri içeride?
   (Özgün sürüm okumasında sorulan aynı soru; cevap burada ayrıca bulunmalı.)

## Okunan satırlar

`okunan.tsv` (bu klasörde).
