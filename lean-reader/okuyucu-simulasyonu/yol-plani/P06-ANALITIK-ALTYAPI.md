---
layout: evidence
title: "P06: analitik altyapı — Mellin (K06) ve Landau (K07)"
lang: tr
---

# P06: analitik altyapı — Mellin (K06) ve Landau (K07)

2026-11-29 · Kaynak okuması. Lean yeniden derlemesi, export sorgusu veya okuyucu deneyi yapılmadı; eski puanlar değişmedi. Tüm dosyalar `src/Development/AutomorphicArithmetic/DedekindLFunctions/LandauTheorems/` altında.

## Bu belgenin yeri

Rotadaki iki adım bu altyapıya dayanıyor: "Kuvvet sınırından integral koşuluna" ve "İntegral koşulundan sıfırsızlığa". Geçiş kartlarında `mellin_bridge`, `residue` ve `landau_cases` alt ispatların açık kaldığını yazıyordu. Bu belge o alt ispatları açar.

## K06 · Mellin altyapısı

### MellinRamp: tek bir rampanın Mellin dönüşümü

[S1, 10–11] `mellin_ramp`: 1 ≤ n ve Re s > 1 için

∫₁^∞ max(y/n − 1, 0) · y^(−s−1) dy = n^(−s) / (s(s−1)).

Kanıt [S1, 12–51] üç adımda ilerliyor:
1. y ≤ n iken integrand sıfır. İntegral (n, ∞) üzerine daraltılıyor.
2. Orada integrand `n⁻¹·y^(−s) − y^(−s−1)` oluyor.
3. Re s > 1 olduğu için iki kuvvet de (n, ∞)'da integrallenebilir (`integrableOn_Ioi_cpow_of_lt`). Kapalı biçimleri hesaplanıp sadeleştiriliyor.

Okuyucu için anlamı: `Gchi`, karakter değerlerinin "rampalarla" ağırlıklandırılmış bir toplamı. Her rampanın Mellin dönüşümü n^(−s)/(s(s−1)) olduğundan, toplamın dönüşümü bir L-serisinin s(s−1)'e bölünmüş hâline dönüşüyor.

**Tanım bölgesi:** her yerde Re s > 1. Bu bölgede seriler mutlak yakınsak.

### Modül 1: toplam ile integralin yer değiştirmesi

[S2, 10–25] `mellin_Gchi_modOne_sum`, bir integrali "E + Σ Tₙ" biçiminde parçalara ayırır: ∫(E + Σ Tₙ) = ∫E + Σ ∫Tₙ. Koşullar:
- her Tₙ ve E integrallenebilir,
- `Σ ∫‖Tₙ‖` toplanabilir,
- her noktada `Σ Tₙ(a)` toplanabilir.

Kanıt Mathlib'in `hasSum_integral_of_summable_integral_norm`'u ile yapılıyor. Bu, normların integrallerinin toplamı sonluysa toplam ve integralin yer değiştirebileceğini söyleyen standart sonuç. Toplam/integral değişimi böylece sessizce değil, açık bir lemmayla gerekçelendiriliyor.

Diğer yardımcılar: `mellin_Gchi_modOne_int` [S2, 27] her rampanın integrallenebildiğini, `_term` [S2, 48] terim eşitliğini, `_log_int` ve `_log` [S2, 57, 85] logaritmik parçayı veriyor.

Sonuç [S2, 115–118], modül 1'de (χ = 1, zeta durumu):

∫₁^∞ Gchi χ y · y^(−s−1) dy = −(ζ'/ζ(s) + 1/(s−1) + 1 − (1+γ)·s) / (s(s−1)).

Burada γ Euler–Mascheroni sabiti. Kanıt χ = 1'i `level_one` ile kuruyor.

[H] Bu formülün önemi: sağ tarafta ζ'nin logaritmik türevi var. Sol taraf `Gchi` cinsinden. Gchi için kuvvet sınırları biliniyorsa, sağ tarafın s = 1 dışındaki tekillikleri, yani ζ'nin sıfırları, kontrol altına alınabiliyor.

## K07 · Landau altyapısı: dört lemma

`landauWindow.lean` bu dört lemmayı birleştiriyor [S7, 90, 92, 113–114, 153]. Rotadaki "Landau: iki kutup dalı" kartının iç yapısı bu.

| Lemma | Ne söylüyor | Rolü |
|---|---|---|
| `landau_cauchy` [S3] | Φ, z merkezli r yarıçaplı diskte türevlenebilirse, her r' < r için `‖Φ⁽ᵏ⁾(z)/k!‖ ≤ M/r'ᵏ` | Kutup yoksa Taylor katsayıları geometrik hızla küçülür (Cauchy tahmini) |
| `landau_dichotomy` [S4] | Z ayrık bir küme, her elemanı Re < σ ve θ'dan sağda bir eleman varken iki seçenekten biri geçer: (a) σ çevresinde Z'den boş bir disk ve σ'ya D'den yakın bir ρ₁ var; (b) θ'dan büyük gerçel bir β ∈ Z, bir diskte Z'nin tek elemanı | İki dal: gerçel bir istisnai sıfır var ya da yok |
| `landau_nearest` [S5] | (a) dalında σ + iγ noktası, Z'nin tam bir elemanı ρ'nun en yakın ve diskte tek eleman olacağı biçimde seçilebilir | Tek bir en yakın sıfır yalıtılır; `landau_nearest_equi` eşit uzaklık durumunu yalnız tek bir γ'ya indirir |
| `landau_pole_asym` [S6] | Φ'nin ρ'da `c/(s−ρ)` kutbu varsa ve başka tekilliği yoksa, `(−1)ᵏ·Φ⁽ᵏ⁾(z)/k! − c/(z−ρ)^(k+1)` farkı `M/r'ᵏ` ile sınırlı | Kutup katsayıları `c/(z−ρ)^(k+1)` gibi büyür; geri kalan Cauchy hızında küçülür |

[H] Birleşik okuma: Landau'nun klasik yöntemi. Logaritmik türevin Taylor katsayıları incelenir. En yakın kutup varsa katsayılar `|z−ρ|^(−k)` hızında büyür (`pole_asym`). Kutup yoksa daha yavaş büyür (`cauchy`). Kuvvet sınırından gelen integral koşulu bu büyümeyi yasaklıyor. Dolayısıyla en yakın kutup belirli bir bölgede olamaz. Dikotomi, gerçel istisnai sıfır dalını ayrıca ele almak için var.

**Tanım bölgeleri:** `hiso`, sıfırların Re > 0'da yalıtılmış olduğunu ister. `hle`, bütün elemanların Re < σ olmasını ister. Diskler σ ya da σ + iγ merkezli ve yarıçapları σ − θ ile sınırlı.

## Kabul ölçütü

P06 ölçütü: MellinRamp ve modül 1 ile Landau girdileri, tanım bölgeleri, toplam/integral değişimi ve kutup adımları. **Karşılandı.**

Okuma derinliği:
- `mellin_ramp` kanıtıyla tam okundu.
- Modül 1'de önermeler ve toplam değişimi lemmasının kanıtı okundu.
- Landau'da dört önerme ve `landauWindow` içindeki çağrı yerleri okundu; dört lemmanın iç kanıtları okunmadı.

Açık kalanlar:
- Modül 1 dışındaki karakterler (`mellinGchiOfNeOne`) için aynı formülün kanıtı,
- `poleData_char` içindeki analitiklik alt ispatları,
- `landauWindow`'un sonucunun tam ifadesi ve rotadaki "büyüme oranı" kartına bağlanışı.

## Öz kontrol soruları

1. MellinRamp neden Re s > 1 istiyor? (n, ∞)'daki iki kuvvet integralinin yakınsaması için.
2. Toplam ve integral neden yer değiştirebiliyor? Normların integrallerinin toplamı sonlu olduğu için (`hasSum_integral_of_summable_integral_norm`).
3. Landau'da Cauchy ile kutup asimptotiği neden birlikte gerekiyor? Biri kutup yokken katsayıların küçük kaldığını, diğeri kutup varken büyüdüğünü söyler; çelişki ikisinin farkından çıkar.

Bu cevaplar yazarın öz kontrolüdür.

## Kaynaklar (SHA-256)

- [S1] `MellinRamp.lean` — 1–55 · `b3a4ff30ab74518685987e24c0617626b0ef698f1bae8ffa73dab3bc6944e948`
- [S2] `mellinGchiModOne.lean` — 10–30, 115–125 · `57054bee6a57d89958d6a4d862f74083e68afea8ce0af701b49881e2043767c5`
- [S3] `LandauCauchy.lean` — önerme · `fdd3d3cdebfe075a825bd3249713b362daef806e79e4a10341cdc1104a023b39`
- [S4] `LandauDichotomy.lean` — önermeler · `f358ff8aecbe34019afe20224ae9a5890c99d55f6b6f7d838c1277e3b1d255ad`
- [S5] `LandauNearest.lean` — önermeler · `ae084dbb3f161d2dd369ff224f2117b818243b501ca596d3da2c92d83b65a67c`
- [S6] `LandauPoleAsym.lean` — önermeler · `c70dba4115698a4ee22654f0aaf213b886afe28a2d1d44a8e4370aec72fc3944`
- [S7] `landauWindow.lean` — çağrı satırları 90, 92, 113–114, 153 · `57f49606e6ffd8cab45672d8d4b9c7ded6c0b6b0d140821cc51b5baeb4f67ab5`
