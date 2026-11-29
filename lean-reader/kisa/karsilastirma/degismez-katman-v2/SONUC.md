---
layout: evidence
title: "Değişmez katman sınaması v2 (ham önermeler) — değerlendirme ve sonuç"
lang: tr
---

# Değişmez katman sınaması v2 (ham önermeler) — değerlendirme ve sonuç

2026-11-29. [Protokol](PROTOKOL.html) · [Görevler](GOREVLER.html) · [Ölçütler](OLCUTLER.html) · [Cevaplar](CEVAPLAR.html) ·
Ham parçalar *(yayımlanmadı)* · [Anahtar](ANAHTAR.json) · [Özet](OZ.html)

Girdi hash'leri cevaptan sonra doğrulandı: değişen yok. `OZ.md` v1 ile bayt bayt aynı. Okuyucu yalnız üç izinli dosyayı okuduğunu
bildirdi; protokol sapması yok.

## Sonuç

| | Doğru | |
|---|---|---|
| Toplam | **11/12** | v1 (özetlerle): 12/12 |
| Uzun sürümün parçaları (belge yorumu yok) | **5/5** | |
| Kısa sürümün parçaları (belge yorumlu) | 6/7 | |
| Eş çiftler aynı fikirde | **4/4** | (H5, H9) 2 · (H7, H10) 3 · (H3, H11) 4 · (H1, H4) 6 |
| Yüksek güvenle verilmiş yanlış | 0 | |

**Tek yanlış:** H8, kısa sürümün `star_inequality`'si (m·rem ≤ f·a·log⁵ b). Anahtar: fikir 4 (ana eşitsizlik). Okuyucu: fikir 5,
**orta** güvenle; gerekçesi "m çarpanı" ve fikir 4'ün de olabileceğini kendisi yazdı. Ana eşitsizlik iki fikrin kesişiminde duruyor
(4'ün çıktısı, 5'in girdisi); ölçütte ikinci seçenek olarak öngörülmemişti, bu yüzden yanlış sayıldı.

**P1 (sürümleri ayırma), puansız:** okuyucu iki grubu kusursuz ayırdı: belge yorumlu, `D : Data P` yapılı parçalar (kısa) ve yorumsuz,
kısaltılmış adlı, `Formalism.`/`GlobalTheory.` ad alanlı parçalar (uzun). Hangi grubun hangi sürüm olduğunu söylemedi; sorulmadı.

## Ne gösteriyor

- **v1'in zayıf noktası kapandı.** Düzenleyicinin özetleri yerine kaynak kodun kendisi verildiğinde eşleme 12/12'den 11/12'ye indi;
  tek kayıp iki fikrin sınırında ve orta güvenle.
- **Belge yorumu olmadan da işliyor.** Uzun sürümün parçalarında tek satır açıklama yok (çıplak `def`/`structure`/`theorem`). Bunların
  beşi de doğru fikre kondu. Okuyucunun gerekçeleri tanımlardaki öğelere dayanıyor: `ZeroBox` ve `1 − 1/400`, `IsOddPos` ve
  `p^(2e+1)`, `muMaxDual ≤ 0`, `shaLen`, `GmLevel j y ≤ y^θ ⇒ ZeroFreeAbove`.
- **İki biçimlendirmenin farklı araçları aynı fikre gidiyor.** Dört eş çiftin dördü de aynı fikre kondu, okuyucu çiftlerin
  birbirinden "çok farklı göründüğünü" de kendisi not etti (P2). "Teori aynı, araçlar farklı" bulgusu böylece ham kaynak düzeyinde
  de sınanmış oldu.

## Ne göstermiyor

- **Seçimin tarafsızlığı.** Hangi bildirimin, hangi satır aralığıyla alınacağını düzenleyici seçti; seçilen satırlar ayırt edici olanlar
  olabilir. Rastgele seçilmiş bildirimlerle aynı oran beklenmemeli.
- **İskeletin doğruluğu.** Okuyucu iskeleti verili kabul etti; iskeletin her iki sürümde gerçekten böyle işlediği bizim kavram düzeyindeki
  okumamıza dayanıyor.
- **İnsan anlaması ya da ispatın doğruluğu.** Tek model okuyucu, tek koşum; model önbilgisi (Lean/Mathlib, Arakelov, Iwasawa) yalıtılamaz;
  seçen ve puanlayan aynı düzenleyici.
