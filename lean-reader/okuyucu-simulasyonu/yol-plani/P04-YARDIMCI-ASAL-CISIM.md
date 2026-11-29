---
layout: evidence
title: "P04: yardımcı asal çifti (q, d) ve yardımcı cisim"
lang: tr
---

# P04: yardımcı asal çifti (q, d) ve yardımcı cisim

2026-11-29 · Kaynak okuması. Lean yeniden derlemesi, export sorgusu veya okuyucu deneyi yapılmadı; eski puanlar (Q3 = 1 dahil) değişmedi. [H] işaretleri yazarın yorumudur.

## Bu belgenin yeri

Nesnenin kendisi ve sonraki kullanımı başka bir oturumun okuma notunda zaten açıklanmış ve kör denetimden geçmiş: moduller/ev-sahibi.md *(yayımlanmadı)*. Bu belge o notu tekrar etmez ve değiştirmez. Yalnız P04'ün eksik kalan parçasını ekler: **böyle bir çift neden var, hangi teoremle seçiliyor ve seçim hangi ek koşulları taşıyor?**

ev-sahibi.md'den kısa özet: `PrimePair` koşulları q ≡ 3 (mod 8) ve d ≡ 7 (mod 16). `Host` modülü N = ekok(2^(e+2), q_χ)·q·d. `H` alt grubu dört koşulun kesişimi; `IsChiField` cismi `H`'nin sabit cismi (`hostLevel`, `hostCond`). Sayımlar bu cismin çift karakterleri üzerinde, `CaseI`–`CaseV` ayrımıyla yapılıyor.

## 1. VWin bir çifti seçmiyor, her uygun çift için konuşuyor

`VWinAt ψ Ct` [S1, 49–52] şunu söyler: `WinPair eps (X^(1/J)) q d` koşulunu sağlayan **her** (q, d) için, uygun bir Y aralığında `VAt` geçer. Yani VWin bir koşullu önermedir; çiftin varlığını vermez.

`WinPair` [S1, 26–37] ev-sahibi.md'deki `PrimePair`'e büyüklük ve bölünebilirlik koşulları ekler:
- `log q`, Y^(ε/5)/2 ile Y^(ε/5) arasında,
- `log d`, Y^(ε/5)·log²Y/2 ile Y^(ε/5)·log²Y arasında,
- q | d+1,
- Y^(ε/5)'ten küçük her tek asal p için p | d+1.

[H] Son koşul d'yi çok özel bir asal yapıyor: d+1 bütün küçük tek asallara bölünüyor. Böylece d modunda karelik koşulu küçük asallarda öngörülebilir davranıyor.

## 2. Varlık: PairEx ve pairEx

`winPairs` [S2, 5–10], VWin'i kullanmak için ayrıca `PairEx` varsayımını alır. Ondan, her ölçekte bir `(Y, q, d, e)` ile `WinDatum` üretir. Varlık buradan gelir.

`PairEx` [S3, 28–30]: her M > 0, 0 < ε < 1/52 ve A ≥ 1 için, yeterince büyük her Y'de `PairGood M eps Y (Y^A) q d` sağlayan bir (q, d) vardır. `PairGood` [S3, 18–27] dört şart ister:

1. `pair`: WinPair.
2. `coprime`: M ile q·d aralarında asal.
3. `bounds`: M modlu her ξ ve Jacobi sembolleriyle bükülmüş her karakter χ = ξ·(·/q)^i·(·/d)^j için (i, j ikisi birden 0 değil), Y ≤ y ≤ X aralığında iki sınır:
   - ‖gChi χ y‖ ≤ y^(1/2 + ε/2),
   - ‖logDerivativeAtOne χ‖ ≤ 4·log y.
4. `boxes`: aynı türden gerçel bükülmüş karakterlerde, Re s > 1 − 1/400 ve |Im s| ≤ height iken L(s, χ) ≠ 0 (`ZeroBox`).

`pairEx` [S4, 112–140] bunu kanıtlar:
- `pair_exists` [S5, 9–20] ile `Rows`, `GoodQ` ve `GoodD` sağlayan bir (q, d) alınır. `Rows`, WinPair'in sayısal satırları. `GoodQ` ve `GoodD` ise J_q ve J_d ile bükülmüş karakterler için `BoxAll` sınırları [S6, 48–58].
- Bunlar `PairGood` alanlarına dönüştürülür.
- `pair_exists`'in kendisi `pair_share`'den gelir: [H] uygun çiftlerin pozitif bir payının iyi olduğunu söyleyen bir yoğunluk sonucu. İç kanıtı okunmadı.

## 3. Seçimin aileye taşınması

`exists_host_with_level_prime` [S7, 87–110], aile kuruluşunda kullanılan `Host` nesnesini üretir. Çıktısı arasında `UpperTheory.Top.WinPair eps s.x H.q H.d` ve `log(QS·q·d) ≤ 3·x^(ε/5)·log²x` sınırı vardır. Kanıtın ilk satırlarında `QH.pairEx 1 …` ile çift alınır [S7, 104]. Yani P01'de izlenen aile yolundaki `Host`'un q ve d'si, buradaki varlık sonucundan seçilen çifttir.

## Okuyucu için tek paragraf

Yardımcı asal çifti rastgele seçilmiyor. Üç tür koşulu birden sağlaması gerekiyor:
- **kalan sınıfı koşulları:** q ≡ 3 (mod 8), d ≡ 7 (mod 16), q | d+1 ve küçük asallar d+1'i bölüyor;
- **büyüklük pencereleri:** log q ≈ Y^(ε/5), log d ≈ Y^(ε/5)·log²Y;
- **analitik iyilik:** q ve d'nin Jacobi sembolleriyle bükülen bütün yardımcı karakterlerde 1 − 1/400'e kadar sıfırsız bölge ve karakter toplamlarında karekök sınırı.

Böyle çiftlerin var olduğu bir yoğunluk sonucuyla kanıtlanıyor. Seçilen çift, ev-sahibi.md'de anlatılan yardımcı abelyen cismi (`H`'nin sabit cismi) belirliyor. VWin'in sayımları bu cisim üzerinde yapılıyor.

## Kabul ölçütü

P04 ölçütü: seçilen q1, d ve yardımcı cisim nesnesi, varlık koşulları ve sonraki kullanım açıklanabilir. **Karşılandı.** Nesne ve kullanım ev-sahibi.md'de, varlık ve seçim koşulları bu belgede.

Açık kalanlar:
- `pair_share`'in iç kanıtı, yani yoğunluk argümanı.
- `BoxAll` tanımının ayrıntısı.
- `hostLevel` ve `hostCond` kanıtlarının içi (ev-sahibi.md'de de açık).
- Neden tam olarak 1 − 1/400 sınırının seçildiği (P07 ile bağlantılı olabilir).

## Döngüsellik sorusu (okuyucu için)

Ana sonuç bir sıfırsızlık önermesi. Ara adımda çifti seçmek için de bükülmüş L-fonksiyonlarında sıfırsız bir kutu gerekiyor. Döngüsellik sorusu bu yüzden doğal olarak akla geliyor. Kaynaktan söylenebilenler:

- **Kelimenin tam anlamıyla döngü Lean'de mümkün değil.** Bir teorem kendi kanıtında kendini kullanamaz; bildirim bağımlılık grafiği döngüsüzdür. Soru bu nedenle başka bir soruya dönüşür: kutu kanıtlanmış bir teoremden mi geliyor, yoksa dışarıdan bir varsayım olarak mı giriyor? `pairEx` bir teorem (`QH.pairEx`). Proje genelindeki güven envanteri de (`sorry`, `axiom` …) boş.
- **İstenen kutu ana sonuçtan çok daha zayıf.** Ana sonuç her yükseklikte `Re s > 1/2`. Kutu yalnız `Re s > 1 − 1/400`, sınırlı bir yükseklikte (`height`) ve yalnız seçilen q, d ile bükülen karakterler için.
- **Kutu tek tek değil, "çoğunluk" argümanıyla elde ediliyor.** `pair_share` [S8], aday asal kümelerinin en az (1 − η) payının `GoodQ` ve `GoodD` sağladığını söyler. Kanıtı `stage1`, `stage2` ve `share_of_bad` ile kötü adayların az olduğunu gösterip iyileri seçiyor. Dosyanın bulunduğu `MeanSquareBounds` klasörü ortalama kare sınırlarına işaret ediyor. [H] Bu biçim, analitik sayılar kuramında bilinen bir yola benziyor: sıfır yoğunluğu ya da büyük elek türü ortalama tahminlerle "istisnai" karakterlerin seyrek olduğunu gösterip onlardan kaçınmak. Böyle bir yol RH'yi varsaymaz.
- **P07 sırasında bir kat daha okundu (2026-11-29):** `stage1` [S1Succ] ve `stage2` [CharOf] ortak bir `stage` teoremine dayanıyor (`MeanSquareBounds/StagePow.lean:41`). `stage` önce şu dört aracı alıyor:
  - `box_of_S`: S toplamlarından kutuya geçiş,
  - `meanSqK`: karakterler üzerinde ortalama kare sınırı,
  - `bad_share` / `count_bad`: kötü adayların sayımı,
  - `count_a`: girdi olarak `pnt_progressions_relative_weak_holds` (aritmetik dizilerde asal sayı teoremi) ve `Formalism.ZeroFreeDirichlet.excBound` (istisnai sıfır sınırı).

  Dosya ayrıca `SiegelWalfiszAPOfSiegelLower` modülünü içe aktarıyor. Bunlar analitik sayılar kuramının koşulsuz araçlarına karşılık geliyor: ortalama değer tahmini, asal sayı teoremi, Siegel–Walfisz. Kanıt zincirinde RH benzeri bir varsayım görünmüyor.
- **Sınır:** bu dört aracın önermeleri ve adları okundu, iç kanıtları okunmadı. `excBound` ve `pnt_progressions_relative_weak_holds`'un kütüphane içinde kanıtlandığı adlarından ("_holds") ve güven envanterinin boş olmasından çıkarılıyor; ama çağrılan teoremlerin içi açılmadı. Döngüsellik yok hükmü bu nedenle güçlü bir kaynak işaretidir, satır düzeyinde bir kanıt değildir.

## Öz kontrol soruları

1. VWin bir çiftin var olduğunu söylüyor mu? Hayır. Her uygun çift için konuşur; varlık `PairEx` ile gelir.
2. Kalan sınıfı koşulları yeterli mi? Hayır. `PairGood` ayrıca bükülmüş karakterler için sıfırsız bölge ve toplam sınırları ister.
3. Ailedeki Host'un q ve d'si nereden geliyor? `exists_host_with_level_prime` içinde `QH.pairEx` çağrısından.

Bu cevaplar yazarın öz kontrolüdür.

## Kaynaklar (SHA-256), kök `src/Development/AutomorphicArithmetic/`

- [S1] `CharacterBoxes/ExistsPageN.lean` — 15–52 · `732c3347fb02e410cf9af8831afdbba1d230fc522c3dbbccdb4b708e5dde73db`
- [S2] `CharacterBoxes/WinPairs.lean` — 1–30 · `41c1edf737bb6e1a4791d4440488a885889209db750698359ab4d1e237dc2f6e`
- [S3] `CharacterBoxes/PairGood.lean` — 10–40 · `e5ddbc7f4573275caad502b8414dc3579ed904d1fa6c5f3848080bbd94fb3abb`
- [S4] `MeanSquareBounds/pairEx.lean` — 1–30, 112–140 · `8af18345e99c599e185472a0221b84acf33455b19ea1d77fe5bed311236f9890`
- [S5] `MeanSquareBounds/PairExists.lean` — 9–20 · `e4e59ce3542cdbde727aaef132c495d1aa20d99c42dee8cf058c3f5a407a8db7`
- [S6] `MeanSquareBounds/PrimeSetTwoBounds.lean` — 48–58
- [S7] `PrimeDiscriminants/ExistsHostWithPrimesCyclicTwoPower.lean` — 87–110 · `8f307d69f3e962f94082c05a6fc144ab07b2d3db05cfde8b4730e4a4bc070d3f`
- [S8] `MeanSquareBounds/PairShare.lean` — `pair_share` imzası ve ilk 20 kanıt satırı
- Nesne ve kullanım: moduller/ev-sahibi.md *(yayımlanmadı)*, başka bir oturumun okuma notu; kör denetimden geçmiş.
