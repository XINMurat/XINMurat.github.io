---
layout: evidence
title: "Cevaplar · rehber okuyucu turu"
lang: tr
---

# Cevaplar · rehber okuyucu turu

## A. Eski sekiz soru

**Q1.** Hedef analitik önerme: her Dirichlet karakteri χ için Re s > ½'de L(s, χ) ≠ 0 (aşikâr karakterde s = 1 hariç); bu `New.grh` olarak `OneSidedBound.lean:239`'da ispatlanıyor [K]. RH'ye geçiş: fonksiyonel denklem sıfırları ρ ↦ 1 − ρ̄ ile yansıtır; ½'nin solundaki bir sıfırın yansıması sağda olurdu, bu yüzden kritik şerittekiler Re s = ½'de kalır; ζ aşikâr karakterin L-fonksiyonu olduğundan RH özel durumdur [Y]; türetmenin kendisi okunmadı [O]. Dayanak: §1.

**Q2.** Tek yönlü sınır ölçütü: kalan R(x) her uygun d için x^(β−1)'i aşmıyorsa Re ρ > β'da L(ρ, ψ) ≠ 0. Mekanizma: kutuda bükülmüş sıfırı olmayan bir d seçilir, Laplace dönüşümünün kalıntısı negatif olamaz, Landau lemması ρ'daki kalıntıyı sıfıra zorlar. Önerme [K] `Criterion.lean:37`, iç ispatlar [O]. Dayanak: §2 adım 1, §3 fikir 1.

**Q3.** Kısa sürümde asal çifti (q, d) yerine tek asal d kullanılıyor; q₀ = 18480·q [K]. Görevi: kutuda bükülmüş sıfırı olmayan "iyi" bir d bulmak; kötü asal sayısı O(X^(1−δ/2)) iken sınıftaki asallarda Σ log p/p ıraksadığından iyi d vardır [K] `QuadraticTwist.lean:796`, gövde [O]. "Yardımcı cisim"in tam olarak ne olduğu (d'nin tanımladığı cisim mi) belgede açıkça yazılmıyor; belgede yok. Dayanak: §2 adım 2, §3 fikir 2, §5.

**Q4.** Sınırlanan büyüklük asal sayma kalanı R(x) (üstten). Araç olarak bir form ailesinin kovolümü iki yandan sınırlanır (ana eşitsizlik m·rem ≤ f·a·log⁵ b) [K]. Neyin tam sayıldığı (hangi asal sayma fonksiyonu) belgede tanımlanmıyor; belgede yok. Dayanak: §0, §2 adım 3–4.

**Q5.** Galois tarafı yalnız C teoremine girer; görevi C için gereken bükmelerin kongrüansları az olacak biçimde var olmasıdır [K] `LongForms.lean:139`. Zincir: bükmeler → Selmer sayımı → Ribet tipi argüman, yalnız Sha'nın tek parçası [K] `OddSha.lean:645`. Galois temsilleri zayıf biçimde (Frobenius'ların çoğunda Hecke polinomlarıyla uyum); Shimura modeli ve ℓ-adik kohomoloji (geometri) bunu üretmek için var [K] `AllRanks.lean:465`. Theta: A teoreminde her theta yükseltmesi bölünebilirliği bir kez daha ekler; θ(ϖz) için açık normal form W·exp(c_ϖ Ξ) [K] `Exponent.lean:702`, dört adımlı ispat [O]. Özet: Galois tarafı paydaları denetleyen güvencedir [Y]. Dayanak: §2 adım 5,7; §3 fikir 3; §4.

**Q6.** Hayır. "401" belgede geçmiyor; belgede yok. Ölçek seçimi (`Data/Sizes`) ayrıntısı okunmadı diye geçiyor [O]. (Özgün sürümde "x^400'e kadar" Sha uzunlukları anılıyor, §5; 401 ile bağı belgede yok.) Dayanak: §5, §6.

**Q7.** Evet, ayrılıyor: her iddia [K]/[Y]/[O] etiketli ve kaynak dosya:satır verilmiş (§ "Nasıl okunur"). Rehber ispatın doğruluğunu söylemiyor; export sorgusu, derleme ve çekirdek denetimi yapılmadı (giriş, §6). Bağımsızlık sınırı: iki sürüm bağımsız değil, biri ötekinden model yardımıyla yapıldı [Y] (§5). "Nihai terim" diye ayrı bir kavram belgede yok.

**Q8.** Evet: [K] iddiaların yanında `src/`e göre dosya:satır veriliyor (ör. `Criterion.lean:37`, `MainInequality.lean:87`, `OneSidedBound.lean:239`); kaynak commit `lsernau/grh-lean @ 72fead10`. Bazı [K] satırlarında yol kısaltılmış (yalnız dosya adı, §3) ve gövdeler [O]. Dayanak: başlık, §2, §3.

## B. Yeni görevler

**N1.** (Dayanak: §2 adım 1 ve 3, §3 fikir 5 oyuncak örneği.) Bir L-fonksiyonunun sağ yarı düzlemde sıfırı olsaydı, asal sayma kalanında o sıfıra karşılık gelen bir salınım görünürdü. Kalanın yalnız bir yönden, x^(β−1) ile sınırlı olduğunu bilmek yetiyor: uygun bir d ile Laplace dönüşümü alınınca kalıntı negatif olamıyor ve Landau lemması Re ρ > β'daki sıfırın katkısını sıfıra zorluyor. ½ üssü sınırın biçiminden gelir: R(x) ≤ φ(q₀)·log⁶ b / m + … ve m, √x ile 2√x arasında seçildiği için baskın terim 1/m ≈ x^(−1/2) olur, yani β − 1 = −½, β = ½. Oyuncak örnekte kazanç m ile doğrusal, maliyet m²/x olduğundan en iyi m = √x çıkar [Y]; maliyetin neden m² ölçekli olduğu belgede açıklanmıyor (belgede yok).

**N2.**
- (a) (Dayanak: §2 adım 3.) √x = √10⁶ = 10³ = 1000, 2√x = 2000; dolayısıyla m ∈ [1000, 2000]. m'ye bağlı pay φ(q₀)·log⁶ b / m; 1/m ∈ [1/2000, 1/1000] = [5·10⁻⁴, 10⁻³], yani kabaca 10⁻³ ≈ x^(−1/2) ölçeği, φ(q₀)·log⁶ b çarpanıyla. b'nin ve "…" terimlerinin ne olduğu belgede yok, bu yüzden çarpanın sayısal değeri verilemez. Belge sayısal örneklerin yalnız mekanizma için olduğunu söylüyor.
- (b) (Dayanak: §3 fikir 2.) q₀ = 18480·q = 18480·7 = 129360.

**N3.** (Dayanak: §2 adım 4, 7, 8; §4.) Bükmeler olmasaydı C teoremi (tam formlar uzundur; çarpım formülüyle hacmin alttan sınırı) kurulamazdı; çünkü bükmeler → Selmer → tek Sha zinciri paydaları denetliyor. C olmadan ana eşitsizlik m·rem ≤ f·a·log⁵ b'nin üç girdisinden biri eksik kalır, ana eşitsizlik çıkmaz; ondan R(x) sınırı, ondan da ölçüt (adım 1) ile `grh` ve beş teorem çıkmaz. Bükmeler var olsa ama kongrüansları çok olsaydı paydaların büyüyüp sınırın bozulacağı [Y] yorumdur; ayrıntısı belgede yok.

**N4.**
1. "Galois tarafı A teoremine girer." → (ii) reddediyor: Galois tarafı **yalnız** C'de girer. [K] §2 adım 7 (`LongForms.lean:214`); §4.
2. "Zayıf Galois temsillerinin yayımlanmış teoremlerle tutarlı olduğu denetlendi." → (ii) reddediyor / (iii) açık bırakıyor: "kimse tarafından denetlenmedi", açık konu. [O] §4, §6.
3. "m ∈ [√x, 2√x] seçiliyor." → (i) kuruyor. [K] `OneSidedBound.lean:27-33` (§2 adım 3; §3 fikir 5 `:27-31`).
4. "Kısa ve uzun sürümdeki değişen parçaların denkliği ispatlandı." → (ii) reddediyor: "Eşleşmeler kavram düzeyinde; denklik ispatlanmadı." [Y] §5.
5. "İspat doğrudur." → (iii) açık bırakıyor: rehber bunu söylemiyor; derleme, export, çekirdek denetimi yapılmadı. Etiket yok (rehberin kapsam beyanı); giriş ve §6.

Okunan dosyalar:
- grh-lean/rontgen-out/rehber/KISA-REHBER.md
- grh-lean/rontgen-out/okuyucu-rehber-v2/GOREVLER.md
