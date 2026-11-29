---
layout: evidence
title: "Tur 5 — ikinci momentin hesabı (`New/Spanning`)"
lang: tr
---

# Tur 5 — ikinci momentin hesabı (`New/Spanning`)

Kaynak: `lsernau/grh-lean` @ `72fead10`, `grh/`. Yalnız kısa sürüm. Bu notlar ispatın doğruluğunu değerlendirmez.
Yalnız dosya başlıkları ve iki tanım okundu; 86 dosyanın ispat gövdeleri okunmadı. Klasör düzeni `CONTENTS.md`'den.

## Soru

Tur 4'te B teoremi şu sınıra indi: Σ_s ‖P* s P‖²_HS ≤ (1 + 9/b⁴) · 𝒟_main, 𝒟_main = D_X² / (deg · mass_r).
Bu sınır nasıl elde ediliyor?

## Toplam yapı: "doldurma teoremi" (filling theorem)

`src/New/Spanning/Unfolding/Moments.lean` (başlık, satır 1-35) üç sonucu veriyor; hepsi `HasAmplitudeBlocks`
(P_s'nin blokları, genlik toplamlarının eşlenikleri bölü kovolüm) varsayımından:

| Sonuç | Sınır |
|---|---|
| Bessel alt grubu yakınında | Σ ‖P_s − r_ψ(s)‖² ≤ b⁻¹² 𝒟_id |
| İzometriye yakınlık | ‖P*P − 1‖² ≤ b⁻¹² D_X |
| Tüm grup üzerinde (B'nin kullandığı) | Σ ‖P_s‖² ≤ (1 + 9b⁻⁴) 𝒟_main |
| Hedefe izdüşüm | e₀P ortalama karede neredeyse izometri, hata 5b⁻⁴ |

𝒟_id = #R̄₀ · D_X, 𝒟_main = D_X²/(deg · mass). Kütle `mass l` (`src/Lib/Adelic/Unitary/Defs.lean:555-557`):
O_E^l cinsinin kütlesi, sınıflar üzerinden 1/#(Γ ∩ gK₀g⁻¹) toplamı. (Tur 4'teki "mass_r nereden" sorusu: tanım burada;
Siegel formülü ana terimde ayrıca giriyor, aşağıda.)

## Üç parça

**1. Açılım (Unfolding, 19 dosya).** Poincaré dönüşümü Bessel fonksiyonunun bir Poincaré serisi olarak yazılıyor
(`SeriesPeriod`), kareler açılıyor (`src/New/Spanning/Unfolding/SquareExpansion.lean`, başlık): Bessel alt grubundaki
terimler r_ψ(s) operatörünü, dışındakiler P_s − r_ψ(s) farkını veriyor. Hücre rangı 0 olan terimler ve birim köklerine
karşılık gelen kosetler ayrıca ele alınıyor (Kronecker teoremi).

**2. Ana terim (MainTerm, 10 dosya).**
- `src/New/Spanning/MainTerm/EnergyEstimate.lean` (başlık): açık indirgemeler üzerinde ana terim kestirimi.
  "Siegel adımı" sınıf toplamlarının kare normlarını sonlu yerlerdeki yoğunluklarla sınırlıyor; sonuç
  (1 + b⁻⁴) · b^(−6k|Sg|) · 𝒟_main · kovolüm².
- `src/New/Spanning/MainTerm/SiegelTopBound.lean` (başlık): **Siegel formülü bir üst sınır olarak** — rasyonel noktalar
  üzerindeki toplam, kürenin üzerindeki integralin bir sabit katıyla sınırlanıyor.
- `src/New/Spanning/MainTerm/GlobalSieve.lean` (başlık): sonsuz yerler ve sonlu bir T kümesi üzerinde **tek yönlü Poisson
  toplaması** ve elek; yoğunluk toplamları giriş giriş çıkarılıyor. Sonlu yerlerdeki yörünge integrali bir Kloosterman
  toplamı (`KloostermanSum`).

**3. Kalan terimler (RemainingTerms, 23 dosya).** `src/New/Spanning/RemainingTerms/Sum.lean` (başlık): boyut, kazanç ve
sayım birleştiriliyor. Farklı bağ sınıfındaki terim çiftleri en fazla b^(−kf) 𝒟_id katkı veriyor; aynı bağ sınıfındakiler,
bloğun buluştuğu yerlerin normu kadar kazanıyor: (b^(2f)/z)^k 𝒟_main. Araçlar: Siegel lemması, alt kafeslerin
diskriminantları, Schur testi.

Kalan iki klasör: `Bessel` (12 dosya; gerçek yerlerde Bessel sistemleri, Schur sınırı, kesme) ve `Frames` (22 dosya;
çerçeveler, kuadrikler üzerinde hacim ve Plancherel, sonlu ve karmaşık yerlerde ölçüler).

## Rubinstein özetiyle bağlantı

Özetin "arka plan" paragrafı kısa sürümde "elek kestirimini Poisson toplamasının sağladığını" söylüyor; `GlobalSieve`
bunun yeri. Adım 13 ("Poincaré serisi neredeyse bir izometri, ötelemeleri eşit dağılıyor") Moments.lean'in dört sonucuna
karşılık geliyor.

## Okuma rotası için

B tarafı artık üç katmanlı bir harita olarak okunabilir: soyut lemma (tur 4) → dört moment sınırı (Moments) →
açılım + ana terim (Siegel, Poisson) + kalan terimler (kafes sayımı). Galois tarafı bu klasörde geçmiyor; tümü
analitik ve geometrik sayma.

## Açık sorular

1. `HasAmplitudeBlocks` varsayımı nerede karşılanıyor (`hasAmplitudeBlocks_scaledPoincare`, tur 4)?
2. Siegel formülünün kullanılan biçimi `Lib/SiegelWeil`'deki teoremle aynı mı, yoksa yalnız üst sınır mı? (Başlık
   "üst sınır olarak" diyor; tur 2'deki zayıf biçim örüntüsüyle uyumlu.)
