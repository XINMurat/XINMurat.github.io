---
layout: evidence
title: "Cevaplar — okuyucu v1"
lang: tr
---

# Cevaplar — okuyucu v1

## A. Sekiz soru

**Q1 — Hedef analitik önerme ve RH'ye geçiş.**
Hedef `New.grh : DirichletLNonvanishingRightOfHalf`, yani Dirichlet L-fonksiyonlarının Re s > 1/2'de sıfırsız olması. χ mod q için q₀ = 18480·q ve d₀ = 9240·q − 1 sınıfındaki asallarla tek yönlü bir ölçüt uygulanıyor. ρ = 1 durumu Dirichlet teoremine bırakılıyor. RH'ye geçiş `riemannHypothesis := New.zeta_zeros_on_line New.grh` ile yapılıyor (`src/Main.lean:5`). `Main.lean` beş teoremi `New.grh`'den türetiyor.
Dayanak: tur-1, "Zincirin tepesi". Önermenin "Re s > 1/2'de sıfırsızlık" diye okunması addan yapılmış bir yorum; belge önermenin içeriğini açıkça yazmıyor.

**Q2 — Aritmetik sınır sıfırsızlığa hangi mekanizmayla bağlanıyor?**
Tek yönlü bir asal kalan sınırıyla: `Data.primeRemainder_le` bu sınırı ana eşitsizliğe bağlıyor: R_{q₀}(x) ≤ φ(q₀) log⁶ b / m + |R_{q₀}(x₁)| + log b·|R₁(x₁)| (`OneSidedBound.lean:30-37`). Ana eşitsizlik de m·rem ≤ f·a·log⁵ b.
Dayanak: tur-1, "Zincirin tepesi" ve "Ana eşitsizlik".
Tek yönlü sınırın sıfırsızlığı hangi analitik adımla verdiği (açık formül vb.) belgede yok.

**Q3 — Asal çifti ve yardımcı cisim ne işe yarıyor?**
Belgede kısmen var. q₀ ve d₀ sınıfındaki asallar tek yönlü ölçütte kullanılıyor (tur-1, "Zincirin tepesi"). Bir CM cismi E, χ_K karakteri ve "d'nin seçimi" (`Lib/Analytic/QuadraticTwist`) geçiyor (tur-2 §3; tur-3 §2–3). Ana terimde Λ_K(ν) = Λ(ν)(1 − χ_K(ν)) ağırlığı var (tur-3 §3). Tur-3 §3'te "dallanmış çiftler" ve "asal kalan asalların tek kuvvetleri" de geçiyor.
"Asal çifti" ile yardımcı cismin rolüne dair açık bir anlatım belgede yok.

**Q4 — Sayılan ya da sınırlanan büyüklük nedir?**
- Bir form ailesinin kovolüm ve indeksi, `mainAmount` ile karşılaştırılıyor: mainAmount ≤ (V + 2δ)/dim ≤ mainAmount − (n/dim)·m·rem.
- Sonuçta sınırlanan büyüklük `rem`, yani asal kalan (m·rem ≤ f·a·log⁵ b).
- `mainAmount = m·k·Σ(s_∞ − s_fin)`, yani boyut eksi bölünebilirlik.

Dayanak: tur-1, "Ana eşitsizlik"; tur-3 §3.

**Q5 — Galois temsilleri, theta ve geometri hangi görevleri üstleniyor?**
- **Galois/Selmer tarafı** yalnız C teoremine, bükmelerin seçimi üzerinden giriyor. Zincir: bükme → Selmer/Greenberg–Wiles → Ribet → tek sınıf sınırı (tur-1, "Galois tarafı"; tur-2 §4; tur-3 §1–2).
- **Geometri ve analiz** B'yi taşıyor: ikinci moment, Poincaré serisi, Siegel formülü, Poisson toplaması, kafes sayımı (tur-4; tur-5). Seesaw da A'da kullanılıyor (tur-3 §4).
- **Theta** belgede adıyla geçmiyor; görevi belgede yok.

**Q6 — 401 parametresinin seçimi açıklanıyor mu?**
Belgede yok. 401 sayısı hiçbir notta geçmiyor.

**Q7 — Kaynak, nihai terim ve bağımsız doğrulama sınırı ayrılıyor mu?**
Evet, kısmen.
- Kaynak açıkça belirtiliyor: `lsernau/grh-lean` @ `72fead10` (her turun başı).
- Ana terimin "hiç hesaplanmadığı", iki sınırda sadeleştiği yazıyor (tur-3 §3; tur-1).
- Doğrulama sınırı ayrı belirtiliyor: notlar doğruluğu değerlendirmiyor ve ispat gövdeleri okunmadı. Eksenlerin `#print axioms` sonucu MIT beyanına dayanıyor. Kaynakçanın yalnız bir kısmı kontrol edilmiş. Zayıf biçimlerin literatürle eşleşmesini kimse kontrol etmemiş (tur-2 §1, §5, "Ne söylüyor, ne söylemiyor").

**Q8 — Okuyucu somut bildirime veya dayanağa geri dönebiliyor mu?**
Evet. Notlar her iddia için dosya ve satır veriyor; örneğin `MainInequality.lean:87-88` ve `ShortAndEnough.lean:448`. Okunan satırlar `okunan.tsv` dosyasına yönlendiriliyor (tur-1, "Okunan satırlar"). Ben kaynak dosyaları açmadım; dönüşün mümkün olduğunu yalnız atıfların varlığına bakarak söylüyorum.

## B. Yeni görevler

**N1.** (Dayanak: tur-1, "Ana eşitsizlik — star_inequality" ve "Üç teorem".)
1. **B:** Hedefin en az (1 − 4/b²)·dim boyutunu geren bir öteleme kümesi t seçilir.
2. **A(a):** Kısa ve her yerde tam kaynak formlar kaynağı gerer. Bu formların görüntülerinden doğrusal bağımsız bir aile y alınır; n ≥ (1 − 4/b²)·dim olur (B ile A(a) birlikte).
3. **A(a) normları ve Hadamard:** Kovolüm yukarıdan sınırlanır.
4. **A(b):** İndeks yukarıdan sınırlanır.
5. **C:** Aynı büyüklük aşağıdan sınırlanır. İki sınır karşılaştırılınca `targetDim·mainAmount` terimleri sadeleşir.
6. **Bölme:** n ≥ dim/2 olduğundan (B) bölünür. Hatalar f·a·log⁵ b'nin altında kalır ve m·rem ≤ f·a·log⁵ b elde edilir.

**N2.** (Dayanak: tur-4, "B ne söylüyor"; tur-1, "Üç teorem".)
- **(a)** 1 − 4/b² = 1 − 4/100 = 0,96. Ötelemeler hedefin en az %96'sını geriyor.
- **(b)** #t·dim src ≤ 5·d_T·ln(1 + 2·100) = 5·ln 201·d_T ≈ 5·5,303·d_T ≈ 26,5·d_T.
- **(c)** B'den n ≥ (1 − 4/b²)·d_T geliyor (tur-1 adım 3; tur-4). n ≥ d_T/2 için 1 − 4/b² ≥ 1/2, yani b² ≥ 8 gerekiyor. Bu koşulu belgedeki ifadelerden ben türettim; belge koşulu açıkça yazmıyor. b = 10 için b² = 100 ≥ 8, yani koşul sağlanıyor.

**N3.**
- **(a)** C, `mainAmount` için alt sınırı veriyor: c + 2δ ≥ d·(mainAmount − 3·f·a·log⁴ b). C olmasaydı yalnız üst sınır (A, B) kalırdı. Ana terimin sadeleşeceği karşılaştırma yapılamazdı ve rem için bir sınır çıkmazdı. Galois tarafının tek giriş noktası da ortadan kalkardı.
  Dayanak: tur-1, "Ana eşitsizlik" (başlık ve adım 6) ve "Galois tarafı".
- **(b)** Değiştirmiyor. Belgeye göre kanıtın geçerliliği literatürle eşleşmeye değil çekirdeğe dayanıyor. Zayıf biçimler içeride ispatlanmış ve "burada yeten" biçimler; hipotez olarak alınan bir şey yok. Belge ayrıca, eşleşmeyi kimsenin kontrol etmediğini söylüyor.
  Dayanak: tur-2 §1, §2, "Ne söylüyor, ne söylemiyor".

**N4.**
1. **Galois tarafı kanıta bir varsayım olarak giriyor: (ii) reddediliyor.** Belgeye göre axiom bildirimi yok, beş teoremin hipotezi yok ve "hypotheses" sözcüğü tanımları anlatıyor. Ancak `#print axioms` sonucu MIT beyanına dayanıyor (tur-2 §1, §4).
2. **B teoremi Galois temsillerini kullanmıyor: (iii) açık bırakılıyor**, gözlem olarak destekleniyor. Okunan dosyalarda Galois temsilleri geçmiyor, ama tam import konisi kontrol edilmemiş (tur-4, son paragraf; tur-1; tur-5).
3. **`Lib`'deki zayıf biçimler literatürdeki teoremlerle tutarlı: (iii) açık bırakılıyor.** Belge bu tutarlılığı söylemediğini ve kimsenin kontrol etmediğini açıkça yazıyor (tur-2, "Ne söylüyor, ne söylemiyor").
4. **`mainAmount` ispat sırasında açıkça hesaplanıyor: (ii) reddediliyor.** Belgeye göre ana terim "sadeleşiyor; hiç hesaplanmıyor" (tur-3 §3; tur-1).
5. **İspat doğrudur: (iii) açık bırakılıyor.** Notlar doğruluğu değerlendirmiyor (her turun başı; okuma-sirasi.md).

## Okunan dosyalar
- grh-lean/rontgen-out/okuyucu-v1/GOREVLER.md
- grh-lean/rontgen-out/okuma-sirasi.md
- grh-lean/rontgen-out/moduller/tur-1-ana-esitsizlik.md
- grh-lean/rontgen-out/moduller/tur-2-galois-ve-literatur.md
- grh-lean/rontgen-out/moduller/tur-3-bukmeler-ve-a-teoremi.md
- grh-lean/rontgen-out/moduller/tur-4-b-teoremi-ikinci-moment.md
- grh-lean/rontgen-out/moduller/tur-5-ikinci-momentin-hesabi.md
