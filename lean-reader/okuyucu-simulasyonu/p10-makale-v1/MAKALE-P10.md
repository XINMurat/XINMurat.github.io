---
layout: evidence
title: "Bir Lean ispatında aritmetikten sıfırsızlığa: okuma yolundan ve bir okuyucunun cevaplarından"
lang: tr
---

# Bir Lean ispatında aritmetikten sıfırsızlığa: okuma yolundan ve bir okuyucunun cevaplarından

2026-11-29 · P10 makalesi. Dayanak yalnız iki kaynak: [tek okuma yolu](../yol-plani/OKUMA-YOLU.html) ve onu okuyan ayrı bağlamlı model okuyucunun [P09 cevapları](../p09-okuma-yolu-v1/CEVAPLAR.html). Yeni bir kaynak okuması, export sorgusu ya da dış site bilgisi kullanılmadı. Makale yazıldıktan sonra hash'lenip donduruldu; taban karşılaştırmaları ondan sonra yapıldı.

**Bu makale ispatın doğru olup olmadığı hakkında bir şey söylemez.** Lean çekirdeğiyle yeniden denetim yapılmadı.

## 1. Ne kanıtlanmak isteniyor

Hedef bir sıfırsızlık önermesi: bir Dirichlet karakteri ailesinin L-fonksiyonları Re s > 1/2 bölgesinde sıfır almıyor (`ZeroFree`). Riemann hipotezine giden üst zincir kaynakta şöyle: `riemannHypothesis → rhOfAll → allChi → everyCharacter → everyCharacter_of_row → every_character_of_literature_of_vWin`. Modül 1 durumu Mellin dönüşümünde ζ'/ζ olarak görünüyor. Bu üst bildirimlerin iç matematiği bu yolda açılmadı.

## 2. Mekanizma: yedi adım

1. **Aritmetik girdi.** VWin, yardımcı cisimlerdeki Galois kohomolojisi uzunluklarının küçük olduğunu söyler. Bu bilgi bir karakter ailesinin girdisine çevrilir.
2. **Büyüme sınırı.** Karakter dikgenliği Gm'yi karekök ölçeğinde bir ana terime ve ayrıca sınırlanan bir kalana ayırır. Sonuç: Gm(x) ≤ x^(1/2 + (eD+eL+7)ε).
3. **Pencere.** Sınır her x için değil, yeterince büyük x'lerin bir penceresinde geçer.
4. **Eşleştirme.** Seviye verisi ile karakter ailesi aynı Gm'yi ve aynı sıfırsızlık önermesini taşır.
5. **İntegral koşulu.** Her rampanın Mellin dönüşümü n^(−s)/(s(s−1)). Bu yüzden Gm'nin integrali L'nin logaritmik türevine bağlanır (Re s > 1). Toplam ile integralin yer değiştirmesi, normların integrallerinin toplamının sonlu olmasıyla gerekçelendirilir.
6. **Landau.** Logaritmik türevin Taylor katsayıları, yakın bir kutup varsa `c/(z−ρ)^(k+1)` hızında büyür, yoksa Cauchy hızında kalır. İntegral koşulu hızlı büyümeyi yasaklar. Gerçel istisnai sıfır ayrı bir dalda ele alınır.
7. **Kritik doğru.** Re s = β > 1/2 olan bir sıfır için m = min(β − 1/2, 1/2) ve θ = 1/2 + m/2 seçilir. ε, (eD+eL+7)ε ≤ m/2 olacak kadar küçültülür. Örneğin β = 0,7 ve eD = eL = 1,5 için m = 0,2, θ = 0,6 ve ε ≤ 0,01. Sıfır yasak bölgeye düşer.

Okuyucu bir yan sonucu da kendisi türetti: m ≤ 1/2 olduğundan θ ≤ 3/4. İntegral koşulu yalnız θ ≥ 0,9 için elde edilebilseydi, yöntem en fazla Re s > 0,9'da sıfırsızlık verirdi; Re s > 1/2 elde edilemezdi. θ'nın 1/2'ye yaklaşabilmesi mekanizmanın özü.

## 3. Asal çifti ve yardımcı cisim

VWin'in sayımları belirli bir yardımcı abelyen cisim üzerinde yapılır. Cismi bir asal çifti (q, d) seçer. Çiftin üç tür koşulu sağlaması gerekir:
- **kalan sınıfları:** q ≡ 3 (mod 8), d ≡ 7 (mod 16), q | d+1 ve küçük tek asallar d+1'i böler;
- **büyüklük pencereleri:** log q ≈ Y^(ε/5), log d ≈ Y^(ε/5)·log²Y;
- **analitik iyilik** (`PairGood`): q ve d'nin Jacobi sembolleriyle bükülen yardımcı karakterlerde, Re s > 1 − 1/400'e kadar sınırlı yükseklikte sıfırsız bir kutu ve karakter toplamlarında karekök sınırı.

Çift, (ℤ/N)ˣ'in bir H alt grubunu belirler. Yardımcı cisim, H'nin sabit cismidir. Böyle çiftlerin varlığı bir yoğunluk argümanıyla (`pairEx`) kanıtlanır.

**Döngüsellik sorusu.** Sıfırsızlık kanıtlarken başka bir sıfırsız kutu kullanmak döngüsel mi? Kaynak buna üç işaret veriyor:
- Lean'de bir teorem kendi kanıtında kendini kullanamaz.
- İstenen kutu ana sonuçtan çok daha zayıf.
- Kutu, kötü adayların az olduğunu gösteren bir çoğunluk argümanıyla elde ediliyor. Kullanılan araçlar ortalama kare tahmini, aritmetik dizilerde asal sayı teoremi ve istisnai sıfır sınırı. RH benzeri bir varsayım görünmüyor.

Ama bu araçların iç kanıtları okunmadı. Durum "güçlü bir kaynak işareti"dir, satır düzeyinde bir kanıt değil. Okuyucu bu maddeyi "reddediyor" diye sınıflandırdı; doğru sınıf "açık".

## 4. Sayılan büyüklük ve ağırlıklar

Sayılan nicelik, yardımcı cisim üzerindeki Galois kohomolojisi uzunluklarıdır. Analitik tarafta buna Gm karşılık gelir.

Yerlerden gelen katkılar `lw(w) = log N(w) / [K:ℚ]` ağırlığıyla toplanır. N(w) = p^f ve Σ e·f = [K:ℚ] olduğundan, bir asalın üstündeki yerlerde Σ lw·e = log p. Okuyucunun yeni sayılarla yaptığı kontrol: [K:ℚ] = 6 ve p, e = 1, f = 2 olan üç yere ayrılıyorsa her yerde lw = log p / 3, toplam log p. Ağırlık, ayrışmadan bağımsız olarak her asalı aynı log p birimine getirir.

## 5. 400 ve 401

- **400:** rank t'nin bir üst sınırından geliyor. En büyük terimin üssü 377 + 22,67 = 399,67; bu 400'e yuvarlanıyor. Yeterli bir üs, en küçüğü değil.
- **401 = 400 + 1:** bir ölçek değişimi payı. VWin'i x' ölçeğinde kanıtlayıp k·x'e taşımak için (k·x')^400 ≤ x'^401, yani k^400 ≤ x' gerekiyor. k = 2 için x' ≥ 2^400.
- **401 zorunlu değil:** ThmBab her Ct ≥ 1 için veriliyor. Okuyucunun gözlemi: yalnız Ct ≥ 402 verilseydi, yazıldığı biçimdeki 401 çağrısı geçmezdi. Ama mekanizma 402 ile de sürer, çünkü k^400 ≤ x'² daha da kolay sağlanır.
- **1/400:** sıfırsız kutudaki 1/400 ayrı bir sabit; rank üssüyle bağı bulunmadı.

## 6. Galois ve geometri: bilinmeyen

Geometri tarafının kafes katmanı kısmen açık:
- bir kafes girdi paketi,
- dallanmış durumda bir eğim alt sınırı,
- saf bir kelime sayımı,
- kütle, eğim ve Hecke seviyesi varsayımları alan bir aile bağlantısı.

Galois temsillerinin ve theta yükseltmesinin mekanizma olarak ne iş gördüğü bu yolda açıklanmıyor. Yalnız adları biliniyor (`TLiftK`, `GeoOne`).

## 7. Sınırlar

- **İspatın doğruluğu:** bu çalışmanın konusu değil.
- **Kaynak eşleşmesi:** her adımın kaynak dosyası, satırı ve hash'i var. Sorgulanan 13 bildirimden 12'si yalnız ad düzeyinde eşlendi.
- **Okunmayanlar:** Landau lemmalarının, sıfırsız kutunun araçlarının ve aile bağlantısının on bir geometri varsayımının iç kanıtları okunmadı.
- **Okuyucu ölçümü:** bu makalenin dayandığı okuyucu tek bir model oturumu; hiçbir insan okuyucu bu yolu henüz denemedi.
