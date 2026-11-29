---
layout: evidence
title: "Cevaplar"
lang: tr
---

# Cevaplar

## Parça başına atamalar

| Parça | Fikir | Gerekçe | Güven |
|---|---|---|---|
| H1 | 6 | `Sha` ve onun `Module.length` ile uzunluğu (`shaLen`) tanımlanıyor; OZ'da Sha uzunlukları 6(b)'de paydaları denetleyen öğe olarak geçiyor. | yüksek |
| H2 | 5 | `m` tamsayısı `[√x, 2√x]` aralığında seçiliyor ve kalan için sınır `/ m` içeriyor; bu, fikir 5'teki m ≈ √x seçimi ve m'ye bölme. | yüksek |
| H3 | 4 | Hermitsel, kendine dual bir kafesin en büyük eğiminin `≤ 0` olması (`muMaxDual ≤ 0`); OZ fikir 4'te "kafes eğimleri"ni hacim alt sınırının çok boyutlu biçimi olarak sayıyor. | orta |
| H4 | 6 | `shaOdd` uzunluğu için açık büyüklükte bir tamsayıyla üst sınır (`length ≤ addVal O X`); fikir 6(b)'deki Galois/Selmer–Sha uzunluk denetimi. (Iwasawa/Mazur–Wiles anması belgenin kendi yorumunda geçiyor.) | yüksek |
| H5 | 2 | `ZeroBox` (L-fonksiyonunun bir kutuda sıfırı olmaması) ve iyi `(q, d)` çifti için `boxes` koşulu, bükülmüş karakterler `tw … q d`; fikir 2'deki kutuda sıfır olmayacak şekilde d seçimi. | yüksek |
| H6 | 6 | "Few translates" tarafından gerilen boyutun `(1 - 4/b²) d_T`'den büyük olması; fikir 6(a)'daki hedef uzayı neredeyse dolduracak kadar nesne. | yüksek |
| H7 | 3 | Toplamlar yalnız tek üsler `p^(2e+1)` üzerinden ve `IsOddPos` süzgeciyle, `min(al/p^(2e+1), cap)` gibi yuvarlanmış bölünebilirlik sayımı; fikir 3'teki "tek üslerde, asal başına yuvarlanan" bölünebilirliğe benziyor. Bağlam az, tahmin payı var. | orta |
| H8 | 5 | Ana eşitsizlik `m · totalRemainder ≤ f · a · log⁵ b`: kalanın m ile çarpılmış hali sınırlanıyor (kazanç m ile doğrusal); fikir 4'ün çıktısı da olabilir, ama m çarpanı 5'i öne çıkardı. | orta |
| H9 | 2 | Kötü asalların (`IsBadPrime`: bükülmüş L'nin `re s ≥ β`, `|im s| ≤ H` bölgesinde sıfırı var) sayısı `O(X^(1-δ/2))`; fikir 2'deki sıfır yoğunluğu "adayların çoğu iyi" argümanı. | yüksek |
| H10 | 3 | ℚ(√−d) tamsayılarıyla CM'li kafesin theta fonksiyonunun p-adik açılımı, bölünmeyen p, tek üsler (`partnerExponents`), inert p'de birim katsayılar; fikir 3'teki CM theta ve K'de asal kalan asallar. | yüksek |
| H11 | 4 | `c + 2δ + n'(b_short + b_denom) + b_volume ≥ 0`: kovolüm/indeks (hacim) ile kısalık (analitik boyut), paydalar ve hacim yükseklikleri arasında eşitsizlik; fikir 4'ün boyut–tamlık çatışması. | yüksek |
| H12 | 1 | `LandauZeroFreeCriterion`: `GmLevel j y ≤ y^θ` yalnız üst sınırından ζ ve çift karakterlerin L-fonksiyonlarının `re s > θ`'da sıfırsızlığı çıkıyor; fikir 1'deki tek yönlü sınır + Landau lemması. | yüksek |

## P1. İki biçimlendirme

(Tahmin; yalnız üslup ipuçlarına dayanıyor.)

- **Grup A:** H2, H4, H6, H8, H9, H10, H11. Dayanak: uzun, matematiksel düzyazı biçiminde belge yorumları (`/-- **Başlık.** ... -/`), kalın teorem adları ("Main inequality", "Theorem B", "Bad primes are rare", "A twist for each prime"), `D : Data P`, `D.logB`, `D.b` gibi ortak bir veri yapısı. H2 ve H8 aynı ölçek koşullarını (`(log b)^100 ≤ x`, `x^10⁶ ≤ x₁` ...) paylaşıyor; H6 da `D.logB`/`b` kullanıyor.
- **Grup B:** H1, H3, H5, H7, H12. Dayanak: yorumsuz, kısa, sıkıştırılmış `def`/`structure` tanımları; kısaltılmış adlar (`gB`, `gA`, `dSet`, `al`, `cap`, `tw`, `qzTw`, `locFam`); H3'ün tek satırlık uzun `theorem` ifadesi ve `Formalism.`, `GlobalTheory.` gibi ad alanları; H12'de `end Deduction` ile biten dosya kuyruğu.
- En belirsizler: H4 (yorumlu ama `New.` ad alanı ve `addVal`; A'ya koydum) ve H1 (Sha uzunluğu, H4 ile aynı konu ama üslup B'ye benziyor).

## P2. Aynı fikirde farklı görünen çiftler

- **H1 ve H4 (fikir 6b):** H1 sadece Sha modülünü ve uzunluğunu tanımlıyor; H4 ise CM cisim ve tek kısım için uzunluğa açık büyüklükte bir tamsayıyla üst sınır veriyor.
- **H6 ve H1/H4 (fikir 6):** H6 harmonik analizle "yeterince nesne" (boyut doldurma, 6a), H1/H4 ise payda denetimi (Sha uzunluğu, 6b); aynı fikrin iki ayrı ayağı.
- **H3 ve H11 (fikir 4):** H3 hermitsel kafeslerin eğimiyle soyut bir Arakelov ifadesi; H11 ise kovolüm, indeks, kısalık ve yükseklik sabitleriyle açık bir sayısal eşitsizlik.
- **H5 ve H9 (fikir 2):** H5 iyi çiftin tanımı (kutularda sıfır yok, karakter sınırları); H9 kötü asalların seyrek olduğunu söyleyen asimptotik yoğunluk sonucu.
- **H7 ve H10 (fikir 3):** H7 tek üsler üzerinden kombinatoryal bir bölünebilirlik sayımı (gerçek sayı fonksiyonları); H10 CM theta fonksiyonunun p-adik seri açılımı.
- **H2 ve H8 (fikir 5):** H2 kalanı `/m` biçiminde sınırlıyor, H8 `m · kalan` biçiminde; aynı ilişkinin iki yazımı gibi görünüyor (tahmin).

Belge dışı bilgi kullanılmadı; Lean sözdizimini okuma becerisi dışında (ör. `Module.length`, `=O[atTop]` anlamları genel Lean/Mathlib bilgisi: belge dışı).

## Okunan dosyalar

- lean-karsilastirma/degismez-katman-v2/GOREVLER.md
- lean-karsilastirma/degismez-katman-v2/OZ.md
- lean-karsilastirma/degismez-katman-v2/HAM.md
