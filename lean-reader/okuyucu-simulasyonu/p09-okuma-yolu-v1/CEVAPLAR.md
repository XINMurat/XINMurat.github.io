---
layout: evidence
title: "P09 okuyucu cevapları (olduğu gibi)"
lang: tr
---

# P09 okuyucu cevapları (olduğu gibi)

2026-11-29. Konuşma geçmişini görmeyen tek bir alt ajan oturumu. Metin, ajanın son raporundan aynen aktarıldı; düzeltilmedi. Kaynak: ajan çıktısı, oturum içi.

---

## A. Eski sekiz soru

**Q1 – Hedef önerme ve RH'ye geçiş.** Hedef, bir karakter ailesinin L(s, χ) fonksiyonlarının Re s > 1/2'de sıfırsız olması (`ZeroFree F θ`). Adım 7'de her β > 1/2 için θ = 1/2 + m/2 seçilir; böylece her eşik 1/2'ye yaklaştırılır. (OKUMA-YOLU §1, §2 adım 7.) Bütün karakterlerden RH'ye geçen üst zincir şudur: `riemannHypothesis → rhOfAll → allChi → everyCharacter → everyCharacter_of_row → every_character_of_literature_of_vWin` (P01 "Kısa anlatım" ve "Bütün yol"). Bu bildirimlerin iç matematiği, örneğin ζ'nin modül 1 karakterine düşmesi, belgede açıklanmıyor; belgede yok. Modül 1 durumunun ζ'/ζ'ye bağlandığı P06 K06'da var.

**Q2 – Aritmetik sınırdan sıfırsızlığa mekanizma.** OKUMA-YOLU §2'deki yedi adım ve "Bir cümlede" kısmına göre:
- VWin (kohomoloji uzunluk sınırı) bir aile girdisine (`HostExW`) çevrilir.
- Karakter dikgenliğiyle Gm ≤ x^(1/2+(eD+eL+7)ε) elde edilir (`ch_core`, P05 Kart 5).
- Bu sınır bir pencerede geçer.
- `mellin_ramp` ile bir integral koşuluna (`WindowHyp`) dönüşür (P06 K06).
- Landau yöntemi bunu sıfırsızlığa çevirir (P06 K07).
- θ, 1/2'ye yaklaştırılır.

**Q3 – Asal çifti ve yardımcı cisim.** (q, d) şu koşulları sağlar: q ≡ 3 (mod 8), d ≡ 7 (mod 16), q | d+1, küçük tek asallar d+1'i böler, bir büyüklük penceresi var ve analitik olarak "iyi"dir (`PairGood`). Çift, (ℤ/N)ˣ'in H alt grubunu belirler. Yardımcı abelyen cisim E, H'nin sabit cismidir (`IsChiField`, `hostLevel`, `hostCond`). VWin'in sayımları bu cismin çift karakterleri üzerinde yapılır. Çiftin varlığı `PairEx`/`pairEx`'ten gelir; bu bir yoğunluk argümanıdır. (P04 §1–3 ve "Okuyucu için tek paragraf"; ev-sahibi.md "Asal çifti neyi seçer".)

**Q4 – Sayılan/sınırlanan büyüklük.** Yardımcı cisim üzerindeki Galois kohomolojisi uzunlukları (`shaLen`) sayılır; VWin bunları sınırlar (OKUMA-YOLU §1; ev-sahibi.md "Sonuç"). Analitik tarafta sınırlanan nicelik Gm'dir, yani karakter değerlerinin ağırlıklı toplamı (§1, §2 adım 2). Rank t ≤ x^400 olduğundan uzunluk sınırı bu aralığın tamamını kapsamalıdır (P07 §2).

**Q5 – Galois, theta ve geometri.** Geometri tarafı kısmen açıklanıyor (P05 Kart 1–4):
- `FrameReal_at`: kafes girdi paketi.
- `JointARam`: eğim alt sınırı.
- `WordsR`: saf sayma.
- `linkGLOBAL7_min`: kütle, eğim ve Hecke varsayımları.

Galois/theta mekanizması ise açıklanmıyor. Yalnız `TLiftK` ve `GeoOne` adları biliniyor; "mekanizma açıklanmadı" (OKUMA-YOLU §6; P05 "Açık kalanlar"). SOZLUK'ta `TLiftK` ve `Row0b` için kısa tanım özetleri var. Görevlerin iş bölümü açısından: belgede yok.

**Q6 – 401'in seçimi.** Evet, açıklanıyor (P07 §3–4):
- 401 = 400 + 1'dir. Fazladan 1, ölçek değişiminde (k·x')^400 ≤ x'^401, yani k^400 ≤ x' eşitsizliğiyle k sabitini emer.
- 400, rank sınırından gelir: 377 + 22,67 = 399,67 yukarı yuvarlanır.
- 401 zorunlu değildir: `thmBab_of_lemmaK` her Ct ≥ 1 için geçer ve `of_four_alt` 401'i seçer.
- 377 ile 1/400'ün kaynağı izlenmedi.

**Q7 – Kaynak / nihai terim / doğrulama sınırı ayrılıyor mu?** Evet.
- Her P belgesi okunan satırları ve SHA-256 değerlerini veriyor.
- [H] işaretleri yazar yorumunu ayırıyor.
- "Lean yeniden derlemesi/çekirdek denetimi yapılmadı" diye açıkça yazıyor (OKUMA-YOLU başlık ve §6; P01 "Sınırlar"; P02–P07 başlıkları).
- §6 neyin bilinmediğini ayrıca listeliyor. Örneğin 13 bildirimden 12'si yalnız ad düzeyinde eşlenmiş.

**Q8 – Somut bildirime dönülebiliyor mu?** Evet. Her adımda dosya:satır var. Örnekler: `TopWin.lean:68`, `lemmaL.lean:13` (OKUMA-YOLU §2); P belgelerinin Kaynaklar bölümleri; ev-sahibi.md satır referansları; SOZLUK kaynak bağlantıları. Kısıt: pano.html ve gecisler.json bana verilen listede değildi, bu yüzden açmadım.

## B. Yeni görevler

**N1 (≤150 sözcük).**
1. Aile verisinden, karakter dikgenliğiyle Gm ≤ x^(1/2+(eD+eL+7)ε) çıkar (`ch_core`; P05 Kart 5).
2. Bu sınır yalnız yeterince büyük x'lerde, bir pencerede geçer (adım 3).
3. [Y, Y^(1+δ)] üzerinde Gm ≤ A·y^θ ise ağırlıklı integral koşulu `WindowHyp F θ δ` sağlanır. Dayanak: `mellin_ramp`. Her rampanın Mellin dönüşümü n^(−s)/(s(s−1))'dir; bu yüzden ∫Gchi·y^(−s−1), L'nin logaritmik türevine bağlanır (P06 K06, Re s > 1).
4. Landau: logaritmik türevin Taylor katsayıları yakın bir kutup varsa hızlı büyür (`landau_pole_asym`), yoksa yavaş kalır (`landau_cauchy`). İntegral koşulu hızlı büyümeyi yasaklar, dolayısıyla Re s > θ'da sıfır olamaz. Gerçel istisnai sıfır ayrı bir dalda ele alınır (`landau_dichotomy`, `landau_nearest`; P06 K07).
5. Re s = β > 1/2 olan bir sıfır için m = min(β−1/2, 1/2) ve θ = 1/2 + m/2 alınır; ε, (eD+eL+7)ε ≤ m/2 olacak kadar küçültülür. Sıfır yasak bölgeye düşer, yani çelişki çıkar (adım 7).

**N2 – Hesaplar.**

(a) Tanım: lw = log N(w)/[K:ℚ], N(w) = p^f (OKUMA-YOLU §1; P03 §1–2).
- Kontrol: Σ e·f = 3·1·2 = 6 = [K:ℚ].
- N(w) = p², dolayısıyla lw = 2·log p / 6 = **log p / 3** (her yerde).
- lw·e = log p/3 · 1 = log p/3.
- Üç yerin toplamı: Σ lw·e = 3·(log p/3) = **log p**.

(b) Adım 7 (OKUMA-YOLU §2):
- m = min(0,7 − 0,5; 0,5) = min(0,2; 0,5) = **0,2**.
- θ = 0,5 + 0,2/2 = **0,6**.
- Koşul: (1,5 + 1,5 + 7)·ε ≤ 0,2/2, yani 10ε ≤ 0,1, yani **ε ≤ 0,01**.
- Kontrol: §5'teki 0 < ε < 1/52 ≈ 0,0192 koşuluyla uyumlu. Sonuç: 0 < ε ≤ 0,01.

(c) k^400 ≤ x' koşulundan (P07 §3; OKUMA-YOLU §4): **x' ≥ 2^400** (≈ 2,58·10^120; bu yaklaşık değer belge dışı hesaptır).

**N3 – Kaldırılan varsayım.**

(a) Zincir yazıldığı biçimiyle bozulur, ama yalnız seçilen sabit düzeyinde:
- `of_four_alt`, ThmBab'ı `hB 401 (by norm_num)` ile çağırıyor (P07 §4).
- `jointWin_of_counts`, `ThmBab K 401` kullanıyor (ev-sahibi.md "Sayımlardan VWin'e").
- VWin tanımı 401'i sabit yazıyor (SOZLUK "VWin").
- Ct ≥ 402 şartında 1 ≤ 401 sağlanmaz, bu çağrı geçmez.

Yine de mekanizma bozulmaz. P07'ye göre 401'in tek işi 400'ün üstünde pay bırakmaktır. Ct = 402 seçilip VWin buna göre yeniden tanımlansa (k·x')^400 ≤ x'^402 gerekir, yani k^400 ≤ x'²; bu, k^400 ≤ x'den daha kolay sağlanır. Bu onarımın Lean'de gerçekten geçtiği bir çıkarımdır, belgede doğrulanmamıştır (yorumum).

(b) Adım 7'de m ≤ 1/2 olduğundan θ = 1/2 + m/2 ≤ 3/4 (OKUMA-YOLU §2 adım 7). θ ≥ 0,9 şartında adım 7'nin seçimi hiçbir β için işlemez. Adım 6 doğrudan uygulanabildiği ölçüde en fazla Re s > 0,9'da sıfırsızlık verir; Re s > 1/2 elde edilemez. Bu, belgedeki adımlardan yaptığım çıkarımdır.

**N4 – Bilinmeyeni ayırın.**
- **"400 mümkün olan en küçük üstür."** Reddediyor. P07 öz kontrol 1: "Hayır", 399,67'nin yukarı yuvarlanmış hâli ve "yeterli" bir üs. §4'te daha iyi rank sınırlarıyla daha küçük bir üs yeterli olabilir deniyor. Gerçek optimum (K09) ise açık ve kapsam dışı.
- **"Sıfırsız kutu RH benzeri bir varsayımla kanıtlanıyor."** Reddediyor, kayıtla. P04 "Döngüsellik sorusu": `pairEx` bir teorem; `stage` ortalama kare, PNT ve istisnai sıfır sınırı (`excBound`) kullanıyor; RH benzeri bir varsayım görünmüyor. Ancak bu "güçlü bir kaynak işareti, satır düzeyinde kanıt değil". İç kanıtlar okunmadı (OKUMA-YOLU §6).
- **"`fills` her noktada yeniden ispatlanıyor."** Reddediyor. P01 öz kontrol 1: `exists_refill`'de kuruluyor ve `fills_tr` ile kayıt dönüşümleriyle taşınıyor. Ayrıca P01 ikinci inceleme: `ExistsFamPOfKits.lean:132`.
- **"Galois/theta mekanizması belgede açıklanıyor."** Reddediyor; mekanizmanın kendisi açık kalıyor. OKUMA-YOLU §6: "mekanizma açıklanmadı". P05 de Q5'in Galois/theta tarafını açık kalanlar arasında sayıyor.
- **"İspat doğrudur."** Açık bırakıyor. OKUMA-YOLU başlıktaki "Bu belge neyi söylemez" ve §6'ya göre bu çalışmanın konusu değil ve çekirdek denetimi yapılmadı.

## Açtığım dosyalar (okuyucunun beyanı)

- p09-okuma-yolu-v1\GOREVLER.md
- yol-plani\OKUMA-YOLU.md
- yol-plani\P01-KAPANIS.md ile P01* glob'unun eşleştirdiği iki ek P01 dosyası. Kabuk komutu `P0{1..7}*.md` beklenenden fazlasını eşleştirdi; P01'in ikinci, üçüncü ve başlangıç inceleme içerikleri de çıktıya girdi. Dosya adlarını görmedim. Bu ek P01 metinleri listede değildi; cevaplarımda "P01 ikinci inceleme" diye andığım yer onlardan biri.
- P02-GAIN-TAU-GIRDILERI.md, P03-LW-NORMALIZASYON.md, P04-YARDIMCI-ASAL-CISIM.md, P05-GEOMETRI-KARAKTER-KARTLARI.md, P06-ANALITIK-ALTYAPI.md, P07-USS-400.md
- moduller\ev-sahibi.md
- lean-export\SOZLUK.md
