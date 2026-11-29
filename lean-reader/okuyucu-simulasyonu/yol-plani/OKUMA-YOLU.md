---
layout: evidence
title: "Tek okuma yolu: aritmetik bir sınırdan sıfırsızlığa"
lang: tr
---

# Tek okuma yolu: aritmetik bir sınırdan sıfırsızlığa

Sürüm 2026-11-29 · P08. P09 okuyucusu bu belgenin ilk sürümünü okudu (SHA-256 `fcbd0cc2…`, [P09 girdi hash'leri](../p09-okuma-yolu-v1/PROTOKOL.html)). Sonradan eklenen tek bölüm: §4 sonundaki "Dışarıda sınanmış dört mekanizma". Bu belge P01–P07 kaynak okumalarını ve panodaki yedi adımlık rotayı tek bir yolda toplar. Yeni bir kaynak okuması içermez; her iddia aşağıda adı geçen belgelerdeki kaynak satırlarına dayanır.

**Bu belge neyi söylemez:** ispatın doğru olup olmadığını. Lean çekirdeğiyle yeniden denetim yapılmadı. Açıklamalar yazar yorumudur; hiçbir insan okuyucu bu yolu henüz denemedi.

**Kimin için:** matematiksel gösterimi okuyabilen ama Lean uzmanı olmayan teknik okuyucu.

**Nasıl okunur:** 1. bölümü bir kez okuyun, 2. bölümü baştan sona izleyin. 3–5. bölümlere ihtiyaç duydukça dönün. 6. bölüm neyin bilinmediğini söyler.

---

## 1. Önkoşullar: altı kavram

| Kavram | Bu yolda ne demek |
|---|---|
| Dirichlet karakteri χ ve L(s, χ) | Modüler bir çarpımsal fonksiyon ve ona bağlı L-fonksiyonu. Hedef, L(s, χ)'nin Re s > 1/2'de sıfırı olmadığını göstermek. |
| Sıfırsızlık (`ZeroFree F θ`) | Bir karakter ailesi F'nin L-fonksiyonlarının Re s > θ bölgesinde sıfırı yok. |
| `Gm` | Karakter değerlerinin ağırlıklı bir toplamı (bir "Chebyshev tipi" sayım). Büyüklüğü x^(1/2+…) ise sıfırsızlık çıkıyor. |
| Yer w ve ağırlığı `lw` | Sayı cisminin bir asal ideali. `lw(w) = log N(w) / [K:ℚ]`; bir asalın üstündeki yerlerde `Σ lw·e = log p` [P03]. |
| Galois kohomolojisi uzunluğu (`shaLen`) | Yardımcı cisim üzerinde sayılan nicelik; VWin bunları sınırlar. |
| Rank verisi (`Ranks`) | Ailenin boyut parametreleri (n, f, r, t). `t ≤ x^400` [P07]. |

Daha fazlası: [SOZLUK.md](../../lean-export/SOZLUK.html).

---

## 2. Ana mekanizma: yedi adım

Her adım tek bir geçiştir. Kaynak satırları panodaki rota kartlarında (pano.html *(yayımlanmadı)*, "Okuma rotası" sekmesi) ve gecisler.json *(yayımlanmadı)* dosyasındadır.

1. **Aritmetik pencereden aile girdisine** (`SupplyChi.lean:8`). VWin, yani yardımcı cisimlerdeki kohomoloji uzunluk sınırı, bir karakter ailesi için gereken girdiye (`HostExW`) çevrilir.
2. **Aile verisinden büyüme sınırına** (`CoreGm.lean:12`). Aile verisinden `Gm(x) ≤ x^(1/2 + (eD+eL+7)ε)` çıkar. İç yapısı: karakter dikgenliği Gm'yi karekök ölçeğinde bir ana terime ve ayrıca sınırlanan `SigA`'ya ayırır (`ch_core`) [P05, Kart 5].
3. **Sınırın geçerli olduğu aralık** (`WindowInequalityOfArtinInputs.lean:17`). Sınır her x için değil, bir pencerede geçer. Üç alt eşiğin en büyüğü alınır.
4. **İki gösterimin aynı nesneyi taşıması** (`LevelFamily.lean:41`). Seviye verisi ile karakter ailesi aynı Gm'yi ve aynı sıfırsızlık önermesini taşır.
5. **Kuvvet sınırından integral koşuluna** (`WindowHypOfRpow.lean:27`). `[Y, Y^(1+δ)]` üzerinde `Gm ≤ A·y^θ` ise ağırlıklı integral koşulu `WindowHyp F θ δ` geçer. Altyapı: Gchi'nin Mellin dönüşümü bir L-serisinin logaritmik türevine bağlanır (`mellin_ramp`; modül 1'de ζ'/ζ) [P06, K06].
6. **İntegral koşulundan sıfırsızlığa** (`lemmaL.lean:13`). Landau yöntemi: logaritmik türevin Taylor katsayıları en yakın kutup varsa hızlı büyür (`landau_pole_asym`), yoksa yavaş kalır (`landau_cauchy`). İntegral koşulu hızlı büyümeyi yasaklar. Gerçel istisnai sıfır ayrı bir dalda ele alınır (`landau_dichotomy`, `landau_nearest`) [P06, K07].
7. **Kritik doğruya yaklaşma** (`TopWin.lean:68`). Re s = β > 1/2 olan bir sıfır için m = min(β − 1/2, 1/2) ve θ = 1/2 + m/2 seçilir. ε, `(eD+eL+7)ε ≤ m/2` olacak kadar küçültülür. Böylece sıfır yasak bölgeye düşer.

**Bir cümlede:** yardımcı cisimlerdeki kohomoloji uzunlukları küçükse (VWin), karakter sayımları karekök ölçeğinde kalır. Karekök ölçeğindeki sayım Mellin ve Landau ile L-fonksiyonlarının Re s > 1/2'de sıfırsız olmasına çevrilir.

---

## 3. Nesneler: kim nereden geliyor

| Nesne | Ne | Nereden geliyor | Belge |
|---|---|---|---|
| (q, d) asal çifti | q ≡ 3 (mod 8), d ≡ 7 (mod 16), büyüklük pencereleri, q \| d+1 | `pairEx`, yani yoğunluk argümanı | [P04](P04-YARDIMCI-ASAL-CISIM.html) |
| Yardımcı cisim E | `IsChiField`: H alt grubunun sabit cismi | `hostLevel`, `hostCond` | ev-sahibi.md *(yayımlanmadı)* |
| `Host` | Karakter, üs, (q, d) ve modül N | `exists_host_with_level_prime` | P04 |
| `Ga` | Yerler üzerinde `2·lw·e·(Σ gainD − tau)` toplamı | `SizeData₂.Ga` | ga-tanim-v1 *(yayımlanmadı)*, P03 |
| gain, tau | gainP ve tauP formülleri | `tieWeightData`, `exists_refill` | gain-tau-v1 *(yayımlanmadı)*, [P01](P01-KAPANIS.html) |
| g0, gU, Pr, tv | Kazanç adayları, bedel, tau terimleri | Formal grup karşılaştırması (`numeric_comparison_of_constants`) | [P02](P02-GAIN-TAU-GIRDILERI.html) |
| `FamP` (aile) | Ölçek ailesi; her noktada `fills` taşır | `classSel → … → exists_ledPart → Kit → FamP` | P01 |
| Kafes paketi | `FrameReal_at`, `JointARam`, `WordsR` | Kafes geometrisi | [P05](P05-GEOMETRI-KARAKTER-KARTLARI.html) |

---

## 4. Örnekler (gerçek ispat değerleri değil)

- **lw normalizasyonu.** [K:ℚ] = 4 ve p, e = 2, f = 1 olan iki yere ayrılsın. Her yerde lw·e = log p / 2; iki yerin toplamı log p. [P03]
- **gain ve tau.** VV tek temsilci, m = 2, ep = 1, tv = 1,2, Dp = 3: tauP = 13. gU − Pr = 4, g0 = −2, dışarıda g0 = 3: gainP = 7. Fark −6. Pozitif gain ve tau pozitif fark gerektirmez. [gain-tau-v1]
- **Kelime sayısı.** C0 = 2, Gam = 1, sg = 0,05, Dstar = 1 için 40 kelime, her biri boyut 1: RsG = 40 ≥ 20. [P05, Kart 3]
- **400 üssü.** En büyük terim x^377 · x^22,67 = x^399,67. Kalan x^0,33 sabitleri yutar: t ≤ x^400. [P07]
- **401 payı.** k sabitini emmek için (k·x')^400 ≤ x'^401, yani k^400 ≤ x'. [P07]

**Dışarıda sınanmış dört mekanizma.** sieve-to-spectrum projesinde dört küçük, önkayıtlı deney bu yoldaki dört mekanizmayı Lean dışında sınadı. Dördü de ölçütünü geçti. Hiçbiri RH'yi ya da bu ispatı sınamaz; yalnız mekanizmanın ne dediğini somutlaştırır:
- KS-05: sonlu Λχ ramp toplamının Mellin dönüşümü n^(−s)/(s(s−1)) çekirdeğiyle uyuşuyor (adım 5).
- KS-06: bir FFT tepesi frekansı bulur ama büyüme üssünü bulmaz; büyüme sınırı ayrı bir bilgidir (adım 2).
- KS-07: rezidüler zıtsa pozitif ağırlıklar da iptali önlemez; bu yüzden Lean'deki argüman ayrıca aynı kutup ve negatif olmayan çokluk ister (adım 6).
- KS-08: her iyi pencerede eşit iki fonksiyon aralarda farklı büyüyebilir; pencere koşulu küresel bir sınır değildir (adım 3 ve 5).

Raporlar: [sieve-to-spectrum, yazı 13–16](https://github.com/XINMurat/sieve-to-spectrum/tree/main/docs/tr).

---

## 5. Koşullar: bir adım ne zaman geçer

- **ε aralığı:** her yerde 0 < ε < 1/52.
- **Tanım bölgeleri:** Mellin eşitlikleri Re s > 1'de; Landau lemmaları sıfırların Re > 0'da yalıtılmış olmasını ve Re < σ'yı ister [P06].
- **Sabitler:** formal grup karşılaştırması `5 ≤ dl1`, `4 ≤ dl2` ve `1 ≤ Pr1` ister; bunlar ailenin `fixed` alanından gelir [P02].
- **Pencereler:** sonuçlar yeterince büyük x ve belirli pencerelerde geçer. Pencere dışında, x > x1 için indeks kümesi boş olabilir [P01-KAYNAK-IZI].
- **Çiftin iyiliği:** `PairGood`, bükülmüş karakterler için 1 − 1/400'e kadar sıfırsız kutu ve karekök toplam sınırı ister [P04].
- **Galois:** `factEtaMean` cismin Galois olmasını ister [P03].

---

## 6. Açık sınırlar: ne bilinmiyor

| Konu | Durum | Belge |
|---|---|---|
| İspatın doğruluğu | Bu çalışmanın konusu değil; çekirdek denetimi yok | — |
| Galois/theta tarafı (Q5) | `TLiftK` + `GeoOne` adları biliniyor; mekanizma açıklanmadı | galois-kaynaklari.md *(yayımlanmadı)* |
| `linkGLOBAL7_min`'in on bir geometri varsayımı | Sağlanışı izlenmedi | P05 |
| Sıfırsız kutunun kanıtı | `stage` → ortalama kare, PNT, istisnai sıfır; iç kanıtlar okunmadı | P04 |
| 377 ve 1/400'ün seçimi | Kaynağı izlenmedi | P07 |
| Landau lemmalarının iç kanıtları | Yalnız önermeler okundu | P06 |
| Bütün bildirimlerin anlamsal eşleşmesi | 13 bildirimden 12'si ad düzeyinde eşlendi | EXPLANATION.md *(yayımlanmadı)* |
| Okuyucu başarısı | Ölçülmedi; P09 ve P11 bekliyor | PLAN.md *(yayımlanmadı)* |

---

## Ekler (tarihsel, ana yolun parçası değil)

Bu dosyalar önceki turların kayıtlarıdır. Puanlar ve makaleler değiştirilmeden korunur; ana yol onların yerine geçmez.

- Okuyucu turları 1–9: [SONUC.md](../SONUC.html), [tur2](../tur2/SONUC-V2.html) … [tur9](../tur9/SONUC-V9.html)
- Kapanış envanteri ve soru havuzu: kapanis-envanteri *(yayımlanmadı)*
- Altı görevli A/B okuyucu deneyi: [alti-gorev-v1](../alti-gorev-v1/SONUC.html)
- Ayrıntılı matematiksel geçişler (33 kart): MATEMATIKSEL-GECIS.md *(yayımlanmadı)*
- Eski okuma rehberi: OKUMA-REHBERI.md *(yayımlanmadı)*
