---
layout: evidence
title: "Cevaplar · Rehber okuyucu turu v1"
lang: tr
---

# Cevaplar · Rehber okuyucu turu v1

## A. Eski sekiz soru

**Q1.** Hedef: `New.grh`. `Main.lean` beş teoremi bundan fonksiyonel denklemin simetrisiyle türetiyor; ifadeleri özgünle bayt bayt aynı (§1, [K] `src/Main.lean:5`). Analitik çekirdek, Adım 1'deki ölçüt: R(x) her uygun d için x^(β−1)'i aşmıyorsa Re ρ > β'da L(ρ, ψ) ≠ 0 (§2 adım 1, adım 8). "Beş teorem" RH'yi içeriyor mu, RH'ye geçiş tam olarak nasıl: belgede yok (beş teorem tek tek adlandırılmamış). GRH'nin RH'yi kapsadığı bilgisi belge dışı.

**Q2.** Tek yönlü sınır yoluyla. Kutuda bükülmüş sıfırı olmayan bir d seçiliyor. Laplace dönüşümünün kalıntısı negatif olamaz, Landau lemması da ρ'daki kalıntıyı sıfıra zorluyor (§2 adım 1, [K] `Criterion.lean:37`; iç ispatlar [O]). Sınırın kendisi ana eşitsizlikten geliyor: m·rem ≤ f·a·log⁵ b (§2 adım 3–4).

**Q3.** Kısa sürümde asal çifti (q, d) yerine tek bir asal d var (§5). d yardımcı cismi ya da bükmeyi belirliyor. Kötü asalların sayısı O(X^(1−δ/2)); sınıftaki asallarda Σ log p/p ıraksadığı için iyi bir d bulunuyor (§2 adım 2, §3 fikir 2). q₀ = 18480·q (§3). Yardımcı cismin ayrıntılı rolü: belgede yok.

**Q4.** Asal sayma kalanı R(x) üstten sınırlanıyor (§2 adım 3). Ana eşitsizlikte bir form ailesinin kovolümü iki yandan sınırlanıyor: kısa formlar (A), yeterince form (B) ve tam formların uzunluğu (C), Gram determinantı ve çarpım formülüyle (§2 adım 4–7, §3 fikir 4). C tarafında Selmer sayımı ve tek Sha sınıfları var (§4).

**Q5.** Galois tarafı yalnız C teoremine giriyor. Görevi, C için gereken bükmelerin kongrüansları az olacak biçimde var olmasını sağlamak. Zincir şöyle: bükmeler → Selmer sayımı → Ribet tipi argüman → yalnız tek Sha sınıfları (§4, [K]). Galois temsilleri zayıf biçimde kullanılıyor: Hecke polinomlarıyla yalnız Frobenius'ların çoğunda uyum var. Shimura modeli ve ℓ-adik kohomoloji bunu üretmek için kullanılıyor (§4 [K] `AllRanks.lean:465`). Theta: θ(ϖz) için açık bir normal form var; her theta yükseltmesi bölünebilirliği bir kez daha ekliyor (A teoremi, zorunlu bölünebilirlik; §2 adım 5, §3 fikir 3). Geometrinin buradaki rolü Shimura modeli ve kohomoloji; daha fazlası belgede yok. Yorum [Y]: Galois tarafı paydaları denetleyen bir güvence.

**Q6.** Hayır. 401 sayısı belgede geçmiyor; yalnız özgünde "x^400'e kadar" Sha uzunlukları var (§5). Ölçek seçimi (`Data/Sizes`) okunmamış (§6). Belgede yok.

**Q7.** Kısmen ayrılıyor. [K]/[Y]/[O] etiketleri kaynakta okunanı, yorumu ve okunmayanı ayırıyor (giriş). Derleme ve çekirdek denetimi yapılmamış; doğruluk rehberin konusu değil (giriş, §6). İki sürüm bağımsız değil (§5). "Nihai terim" diye ayrı bir kavram: belgede yok.

**Q8.** Evet. Her [K] iddiası dosya:satır veriyor (ör. `Criterion.lean:37`, `MainInequality.lean:87`, `LongForms.lean:214`). Ancak gövdelerin çoğu [O] (§2, §6).

## B. Yeni görevler

**N1.** (§2 adım 1, 3; §3 fikir 5) Kalan R(x) bir üst sınırla bastırılıyor: R(x) ≤ φ(q₀)·log⁶ b / m + … Burada m ∈ [√x, 2√x], yani m ≈ √x. Bu yüzden ana katkı yaklaşık x^(−1/2) boyutunda. Bu da x^(β−1) biçiminde β = ½ demek. Adım 1'deki ölçüte göre R(x) her uygun d için x^(β−1)'i aşmıyorsa Re ρ > β'da L ≠ 0. Mekanizma: bükülmüş sıfırı olmayan bir d seçiliyor. Laplace dönüşümünün kalıntısı negatif olamıyor ve Landau lemması, olası bir sıfırdaki kalıntıyı sıfıra zorluyor. Yani tek yönlü sınır yetiyor. ½ üssü yinelemedeki dengeden geliyor: kazanç m ile doğrusal, maliyet m²/x olunca en iyi m = √x çıkıyor (oyuncak örnek, [Y]).

**N2 (a).** (§2 adım 3) √(10⁶) = 1000, dolayısıyla m ∈ [1000, 2000]. m'ye bağlı pay φ(q₀)·log⁶ b / m. 1/m ise 1/2000 ile 1/1000 arasında, yani ~10⁻³ = x^(−1/2) ölçeğinde. φ(q₀)·log⁶ b çarpanı ve b'nin değeri: belgede yok. Belge de sayısal örneklerin gerçek değer olmadığını söylüyor.

**N2 (b).** (§3 fikir 2) q₀ = 18480·q = 18480·7 = 129360.

**N3.** (§2 adım 7, §4) Bükmeler olmasaydı ilk olarak C teoremi (tam formlar uzundur, hacmin aşağıdan sınırı) düşerdi. Galois zinciri bükmelerden başlıyor (bükmeler → Selmer → tek Sha) ve paydaları denetliyor. Bu olmadan ana eşitsizliğin (adım 4) bir tarafı, yani kovolümün sınırı kurulamaz. Dolayısıyla m·rem sınırı, R(x)'in üst sınırı, ölçüt ve beş teorem de düşerdi. A ve B doğrudan Galois'ya dayanmıyor ("yalnız burada girer").

**N4.**
1. Reddediyor: Galois tarafı yalnız C'ye giriyor (§2 adım 7, [K]).
2. Açık bırakıyor: "kimse tarafından denetlenmedi" (§4 [O], §6).
3. Kuruyor: [K] `OneSidedBound.lean:27-33` (§2 adım 3, §3).
4. Reddediyor: "denklik ispatlanmadı"; eşleşmeler kavram düzeyinde (§5 [Y]). İspatlanmış olduğu reddediliyor; denkliğin kendisi açık.
5. Açık bırakıyor: doğruluk rehberin konusu değil; derleme ve çekirdek denetimi yok (giriş, §6).

## Okunan dosyalar:
- grh-lean/rontgen-out/rehber/KISA-REHBER.md
- grh-lean/rontgen-out/okuyucu-rehber-v1/GOREVLER.md
