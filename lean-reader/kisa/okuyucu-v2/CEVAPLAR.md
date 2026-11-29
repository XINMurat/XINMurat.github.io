---
layout: evidence
title: "Cevaplar (okuyucu v2)"
lang: tr
---

# Cevaplar (okuyucu v2)

## A. Sekiz soru

**Q1 — Hedef analitik önerme ve RH'ye geçiş.**
Hedef `New.grh : DirichletLNonvanishingRightOfHalf`: mod q her χ için L(ρ, χ) ≠ 0, re ρ > 1/2. Bunun için q₀ = 18480·q ve d₀ = 9240·q − 1 sınıfındaki asallarla tek yönlü ölçüt uygulanıyor; ρ = 1 durumu Dirichlet teoremi. RH, `riemannHypothesis := New.zeta_zeros_on_line New.grh` ile buradan türetiliyor; `Main.lean` beş teoremi `New.grh`'den çıkarıyor. (tur-1, "Zincirin tepesi"; ölçüt: tur-6 §1.) `zeta_zeros_on_line`'ın iç adımları belgede yok.

**Q2 — Aritmetik sınır sıfırsızlığa hangi mekanizmayla bağlanıyor?**
Tek yönlü ölçüt (`Criterion.lean:31-37`): d ≡ d₀ (mod q₀) olan her asal d için ağırlıklı asal kalanı R(x) ≤ x^(β−1) ise, re ρ > β için L(ρ, ψ) ≠ 0. Mekanizma: (1) kutuda bükülmüş L(s, χ·(·/d))'nin sıfırı olmayan bir d seçiliyor (sıfır yoğunluğu); (2) v ↦ R(e^v)'nin Laplace dönüşümünün kutupları ve kalıntısı (n(s) − n'(s))/(φ(q)s(1−s)); kutuda n'(s) = 0; (3) λ(n) ≥ 0 olduğundan işaret bilgisi + tek yönlü sınır + Landau lemması ρ'daki kalıntıyı 0 yapıyor. Tek yönlü sınır ana eşitsizliğe `Data.primeRemainder_le` ile bağlanıyor. (tur-6 §1; tur-1 "Zincirin tepesi".)

**Q3 — Asal çifti ve yardımcı cisim ne işe yarar?**
Bu sürümde asal **çifti yok**; tek asal d var (tur-6 §2, son madde). d: tek yönlü ölçütte bükme karakteri (·/d) ve ağırlık Λ_K = Λ(1 − χ_K); K = ℚ(√−d) tamsayılarıyla kompleks çarpım (CM türevlerinin bölünebilirliği). d ≡ q₀/2 − 1 seçimi d ≡ 7 (mod 8) ve q₁'in asallarının K'de ayrışmasını sağlıyor. Yardımcı cisim E = K(ζ), ζ mertebesi q₁: formların, kaldırımların ve yerlerin yaşadığı cisim; sonsuz yerleri E'nin CM tipini veriyor. (tur-6 §2.)

**Q4 — Sayılan/sınırlanan büyüklük.**
Ağırlıklı asal kalanı R_{q₀}(x) (tur-6 §1; tur-1). Ana eşitsizlik m·rem ≤ f·a·log⁵ b; sınırlanan nesneler kaynak formlardan oluşan kafesin kovolümü/indeksi ve kaldırım determinantları; ana terim `mainAmount = m·k·Σ(s_∞ − s_fin)` (boyut eksi bölünebilirlik) iki sınırda sadeleşiyor. (tur-1 "Ana eşitsizlik", "Üç teorem"; tur-3 §3.) `rem`'in R ile tam özdeşliği belgede açıkça yazılmıyor (yalnız `primeRemainder_le` bağlantısı).

**Q5 — Galois temsilleri, theta, geometri.**
Theta: m kaldırımlık zincir; hesaplanabilir, her adımda asal kalan bölünebilirliği ekleyen nesne; ½ üssünün kaynağı (m ∈ [√x, 2√x]); A ve C'de. Galois temsilleri: paydaları ve kongrüansları sınırlayan bükmeleri seçmek; yalnız C. Geometri (Shimura modeli, ℓ-adik kohomoloji): Galois temsillerini üretmek; C'ye dolaylı. Harmonik analiz: B. (tur-6 §3, §4, özet tablo; tur-2 §3-4.)

**Q6 — 401 parametresinin seçimi açıklanıyor mu?**
Belgede yok. (Belgelerde 401 sayısı geçmiyor; açıklanan sabitler 18480, 9240 ve d₀ ≡ 7 mod 8 ile ilgili, tur-6 §2.)

**Q7 — Kaynak / nihai terim / bağımsız doğrulama sınırı ayrılıyor mu?**
Evet, kısmen. Kaynak sabit commit olarak verilmiş (`lsernau/grh-lean` @ `72fead10`) ve her notta "ispatın doğruluğunu değerlendirmez" deniyor (tüm turlar, başlık). Nihai durum: aksiyom yok, `#print axioms` yalnız standart üç aksiyom — ama bu MIT'nin/deponun beyanı olarak aktarılıyor (tur-2 §1). Bağımsız doğrulama sınırı: zayıf biçimlerin literatürle eşleşmesini kimse kontrol etmemiş; kaynakça tablosu yalnız atıf yerini kontrol ediyor (228 atıftan 66'sı doğrudan doğrulanmış) (tur-2 §5, "Ne söylüyor, ne söylemiyor"). İspat gövdelerinin okunmadığı ve import konisinin kontrol edilmediği ayrıca belirtiliyor (tur-1, tur-4, tur-5).

**Q8 — Okuyucu somut bildirime veya dayanağa geri dönebiliyor mu?**
Evet: hemen her iddia dosya yolu, satır aralığı ve bildirim adıyla veriliyor (ör. `star_inequality` `MainInequality.lean:87-88`, `enough_forms` `ShortAndEnough.lean:448`, `integral_forms_long` `LongForms.lean:208-214`). Okunan satırlar `okunan.tsv`'ye yönlendiriliyor (tur-1 "Okunan satırlar"). Sınır: ben kaynağa erişemediğim için bu atıfları doğrulayamadım.

## B. Yeni görevler

**N1.** (tur-1 "Ana eşitsizlik", adımlar 1-7.) Önce B teoremiyle bir öteleme kümesi t seçilir; görüntüleri hedefin en az (1 − 4/b²)·dim boyutunu gerer. A(a), kısa ve her yerde tam kaynak formlarının kaynağı gerdiğini verir; bunların görüntülerinden n ≥ (1 − 4/b²)·dim bağımsız bir aile y alınır. Her formun kare uzunluğu A(a)'daki sınırla kısıtlıdır; Hadamard eşitsizliği kovolüme üst sınır verir. İndeks üst sınırı A(b)'den gelir (öteleme sayısı B'den). Böylece hacme bir üst sınır, yaklaşık mainAmount − (n/dim)·m·rem çıkar. C teoremi aynı aile için alt sınır verir: d·(mainAmount − 3·f·a·log⁴ b). İki sınır karşılaştırılınca targetDim·mainAmount terimleri sadeleşir; n ≥ dim/2 ile bölünür, hatalar f·a·log⁵ b'ye sığar: m·rem ≤ f·a·log⁵ b.

**N2.**
- (a) B: pay ≥ 1 − 4/b² = 1 − 4/100 = 0,96 (tur-4 "B ne söylüyor"; tur-1 tablo).
- (b) #t·dim src ≤ 5·d_T·log(1 + 2b²) = 5·d_T·ln 201 ≈ 5·5,303·d_T ≈ 26,5·d_T (tur-4 "B ne söylüyor"). (ln 201 değeri belge dışı hesap.)
- (c) Belge: n ≥ (1 − 4/b²)·dim (tur-1 adım 3) ve bölme için n ≥ dim/2 (tur-1 adım 7; tur-4). n ≥ dim/2 için yeterli koşul 1 − 4/b² ≥ 1/2, yani b² ≥ 8 (bu çıkarım benim; belgede açıkça yazılmıyor). b = 10: 0,96 ≥ 0,5, sağlıyor.

**N3.**
- (a) C alt sınırı olmasaydı yalnız üst sınır (A, B'den) kalırdı; mainAmount terimini götürecek karşı taraf olmazdı, yani rem'i sınırlayan karşılaştırma (adım 6) yapılamazdı ve zincir kopardı. Ayrıca Galois/Euler sistemi tarafının kanıta girdiği tek yer C olduğu için o kısım işlevsiz kalırdı. (tur-1 adım 6 ve "Galois tarafı nereden giriyor".)
- (b) Belgeye göre değiştirmez: kanıtın geçerliliği literatürle eşleşmeye değil, Lean çekirdeğinden geçen içerideki ispatlara dayanıyor; zayıf biçim "burada yeten" biçim olarak ispatlanıyor. Değişen tek şey, zayıf biçimlerin literatürle tutarlılığının kontrol edilmemiş olması; bu geçerliliği değil, "literatür" etiketlerinin anlamını etkiliyor. (tur-2 §1, §2, "Ne söylüyor, ne söylemiyor".)

**N4.**
1. Galois tarafı varsayım olarak giriyor — **reddediliyor** (tur-2 §1, §4: aksiyom yok, Selmer "hipotezleri" tanımdır ve içeride karşılanıyor).
2. B Galois temsillerini kullanmıyor — **kısmen kuruluyor, kesin olarak açık**: okunan dosyalarda Galois/Selmer geçmiyor, ama tam import konisi kontrol edilmedi (tur-4 son paragraf; tur-5 "Okuma rotası"; tur-1).
3. Zayıf biçimler literatürle tutarlı — **açık bırakılıyor** (tur-2 "Söylemiyor": eşleşmeyi kimse kontrol etmedi).
4. `mainAmount` açıkça hesaplanıyor — **reddediliyor**: iki sınırda sadeleşiyor, hiç hesaplanmıyor (tur-3 §3; tur-1).
5. İspat doğrudur — **açık bırakılıyor**: notlar doğruluğu değerlendirmiyor (tüm turların başlığı); aksiyom beyanı deponun/MIT'nin beyanı olarak aktarılıyor (tur-2 §1).

## Okunan dosyalar

- grh-lean/rontgen-out/okuyucu-v2/GOREVLER.md
- grh-lean/rontgen-out/moduller/tur-1-ana-esitsizlik.md
- grh-lean/rontgen-out/moduller/tur-2-galois-ve-literatur.md
- grh-lean/rontgen-out/moduller/tur-3-bukmeler-ve-a-teoremi.md
- grh-lean/rontgen-out/moduller/tur-4-b-teoremi-ikinci-moment.md
- grh-lean/rontgen-out/moduller/tur-5-ikinci-momentin-hesabi.md
- grh-lean/rontgen-out/moduller/tur-6-olcut-cisim-theta-geometri.md
