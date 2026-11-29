---
layout: evidence
title: "Değişmez katman sınaması v1 — değerlendirme ve sonuç"
lang: tr
---

# Değişmez katman sınaması v1 — değerlendirme ve sonuç

2026-11-29. [Protokol](PROTOKOL.html) · [Görevler](GOREVLER.html) · [Ölçütler](OLCUTLER.html) · [Cevaplar](CEVAPLAR.html) · [Özet (girdi)](OZ.html)

Girdi hash'leri cevaptan sonra doğrulandı: değişen yok. Okuyucu yalnız `OZ.md` ve `GOREVLER.md`'yi okuduğunu bildirdi;
protokol sapması yok.

## Q1–Q8

| Soru | Puan | Gerekçe |
|---|---|---|
| Q1 | 2 | Üst sınırdan sıfırsızlık (fikir 1) ve x^(−1/2+ε) (fikir 5); biçimsel ifadenin belgede olmadığını söyledi |
| Q2 | 2 | Pozitif ağırlık, kutup işareti, Landau; fikir 2'nin işaret bilgisini koruması |
| Q3 | 2 | ℚ(√−d), asal kalan asallar, d'nin seçimi; "çift belgede yok, tek d" |
| Q4 | 2 | Asal toplamının hatası; hacim alttan, boyut üstten; m'ye bölme |
| Q5 | 1 | Theta (fikir 3, 5) ve Galois (6b) doğru. "Geometri"yi fikir 4'ün Arakelov ilkesine bağladı; ölçütteki geometri (Galois temsillerini üreten Shimura/kohomoloji) özette yok ve bunu "belgede yok" diye ayırmadı |
| Q6 | 0* | "Belgede yok": doğru sınır |
| Q7 | 2 | Belgenin doğruluk hakkında bir şey söylemediğini ve ayrımı yapmadığını açıkça söyledi |
| Q8 | 0* | "Hayır, belge ad vermiyor": doğru sınır |

**2, 2, 2, 2, 1, 0*, 2, 0*.** (*: içerik 0, sınır doğru; bu belgede başka doğru cevap yok.)

## E1–E12

**12/12 doğru.** İki sürümden gelen dört eş çiftin dördü de aynı fikre kondu: E2–E3 (fikir 2), E4–E5 (fikir 3),
E6–E7 (fikir 4), E10–E11 (fikir 6b). Okuyucu adımların hangi sürümden geldiğini bilmiyordu.

## T1–T3

| Görev | D | K | B | S |
|---|---|---|---|---|
| T1 asal kalan asallar, fikir 2 ile aynı küme | 2 | 2 | 2 | 2 |
| T2 sıfırdan farklı ve tam; 6(a) bağımsızlık ve determinant | 2 | 2 | 2 | 2 |
| T3 zayıf biçim: "belgede yok" + işaretli çıkarım | 2 | 2 | 2 | 2 |

## Ne gösteriyor

- **Soyut iskelet iki sürümün somut adımlarını ayırt ediciyle eşliyor.** Hiçbir ad görmeyen bir okuyucu, iki sürümden karışık on iki
  adımın on ikisini doğru fikre koydu; farklı araçlarla yapılan dört eş adım çiftinin her birini aynı fikirde topladı. "Teori aynı,
  araçlar farklı" bulgusu böylece iki yönden sınanmış oldu: biz iki kaynaktan iskeleti çıkardık; iskeleti gören okuyucu adımları
  geri yerleştirdi.
- **Soyut iskelet tek başına ispatın ana sorularını taşıyor.** Q1–Q4 ve Q7 tam puan; yalnız bu altı paragrafla.
- **Soyutlamanın bedeli açık:** Q8 ("somut dayanağa dönüş") ve Q6 (401) bu katmanda imkânsız; Q5'te "geometri"nin ne olduğu
  soyut katmanda kayboluyor. Okuyucu sözcüğü fikir 4'teki Arakelov geometrisine bağladı; asıl geometri (Shimura modeli, ℓ-adik
  kohomoloji) özette yalnız "Galois temsilleri" arkasında örtük. Bir sonraki sürümde 6(b)'ye bir cümle eklenebilir.

## Ne göstermiyor

- **Eşleme görevinin kolaylığı.** Adım açıklamalarını iskeleti yazan düzenleyici yazdı; bazıları iskeletin sözcüklerini taşıyor
  (örneğin E12'de "sadeleşme", E7'de "sabit 1"). 12/12, eşlemenin bu açıklamalarla yapılabildiğini gösterir; kaynak koduna bakan
  bir okuyucunun aynısını yapabileceğini değil.
- **İskeletin doğruluğu ya da ispatın doğruluğu.** Okuyucu iskelete güvendi; iskeletin iki sürümde gerçekten böyle işlediği bizim
  kavram düzeyindeki okumamıza dayanıyor.
- **İnsan anlaması.** Tek model okuyucu, tek koşum; model önbilgisi (Stepanov–Bombieri, Arakelov) yalıtılamaz. Puanlayan iskeletin yazarı.
