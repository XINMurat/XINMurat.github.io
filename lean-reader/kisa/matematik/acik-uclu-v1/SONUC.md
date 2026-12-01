---
layout: evidence
title: "Açık uçlu tur v1 · sonuç"
lang: tr
---

# Açık uçlu tur v1 · sonuç

2026-12-01. [Protokol](PROTOKOL.html) · [Görevler](GOREVLER.html) · [Ölçütler](OLCUTLER.html) · [Puanlama](PUANLAMA.html)

Beş açık uçlu görev, üç farklı model okuyucu, kör puanlayıcı (modelleri bilmeden, ölçüte göre; kimlikler puanlamadan sonra açıldı).

| Okuyucu | Model | O1 | O2 | O3 | O4 | O5 | Toplam (20) |
|---|---|---|---|---|---|---|---|
| X | sonnet | 3 | 4 | 4 | 3 | 3 | 17 |
| Y | haiku | 1 | 3 | 3 | 2 | 1 | 10 |
| Z | opus | 4 | 3 | 4 | 3 | 3 | 17 |

**Gösterdiği:** ilk kez tavana ulaşılmadı ve görevler okuyucuları ayırdı: küçük model belirgin biçimde geride. Ayrım en çok O1 (en zayıf
halka) ve O5'te (sonraki okuma), yani yargı gerektiren görevlerde. Üç okuyucu da işaretsiz yanlış iddia yapmadı (kesinti hiç
tetiklenmedi); belirsizi "tahmin" diye işaretleme alışkanlığı tutarlı. Üçü de tam sayıdan gerçele geçişi (O3) ⌊y⌋ ile kurdu; kaynak
da böyle yapıyor.

**Göstermediği / dikkat:** iki güçlü model arasında ayrım yok (17–17). Puanlayıcının uyarısı: ayrımın bir kısmı ölçütün dar kabul
listesinden geliyor. Y'nin S5→S8 ve S8→S9'u zayıf halka seçmesi yanlış değil, ölçütün beklediğinden farklı; O4'te üç okuyucunun
da seçtiği aday (f = φ(q₀)·#Φ_a ilişkisi) listede yoktu. Yani bu tur kısmen "ölçütü yazanla aynı düşünme"yi ölçüyor. Ölçütleri ve
görevleri metnin yazarı yazdı; insan okuyucu yok.

**Sonraki adım için:** ölçütü açık uçlu bırakmak (önceden yazılmış kabul listesi yerine, her iddianın kaynakta doğrulanabilirliğine
göre puan), ya da iki bağımsız puanlayıcı ve aralarındaki uyum.

## Ek: açık ölçütle yeniden puanlama (aynı cevaplar)

Kabul listesi kaldırıldı; iki bağımsız puanlayıcı (opus, sonnet) her iddiayı kaynakta kendisi denetledi, dört boyut × 0/1
([OLCUTLER-ACIK.md](OLCUTLER-ACIK.html), [P1](PUANLAMA-ACIK-P1.html), [P2](PUANLAMA-ACIK-P2.html)).

| Okuyucu | Liste ölçütü | Açık ölçüt P1 | Açık ölçüt P2 |
|---|---|---|---|
| X (sonnet) | 17 | 20 | 20 |
| Y (haiku) | 10 | 20 | 19 |
| Z (opus) | 17 | 19 | 19 |

- **Haiku ile ötekiler arasındaki 7 puanlık fark kapandı.** Liste ölçütündeki ayrım büyük ölçüde ölçütten geliyormuş: haiku farklı ama
  savunulabilir seçimler yapmıştı.
- **İki puanlayıcı neredeyse aynı** (en fazla 1 puan fark); ama ikisi de tavanda, bu yüzden uyum bilgi taşımıyor.
- **Açık ölçüt yanlılığı gideriyor ama ayırt etmiyor:** 0/1 boyutlar çok kaba. Üç okuyucu da doğru, gerekçeli, somut ve dürüst.

**Ders:** iki ölçüt iki ayrı hatayı gösterdi: liste ölçütü yanlı, açık ölçüt kaba. Ayırt etmek için ya boyutlar derecelendirilmeli
(0–3, her derece için örnek) ya da cevaplar çiftler hâlinde karşılaştırılmalı ("hangisi daha iyi, neden?").

## Ek 2: çift karşılaştırma (aynı cevaplar)

[Protokol](CIFT-PROTOKOL.html) · [P1](CIFT-P1.html) · [P2](CIFT-P2.html). Beş görev × üç çift = 15 karar; P1 (opus) çiftleri bir sırayla,
P2 (sonnet) ters sırayla gördü. Kazanma 1, eşitlik 0,5 (hiç eşitlik verilmedi).

| Okuyucu | P1 | P2 |
|---|---|---|
| Z (opus) | 8 | 8 |
| X (sonnet) | 6 | 7 |
| Y (haiku) | 1 | 0 |

- **Uyum 14/15.** Tek fark O4'te X–Y çifti (P1 Y, P2 X).
- **Sıra yanlılığı görünmüyor:** önce gösterilen cevap P1'de 6/15, P2'de 8/15 kez kazandı; kazananı sıra değil içerik belirliyor.
- **Sıralama iki puanlayıcıda aynı: opus > sonnet > haiku.** Mutlak puanlarda 17–17 berabere kalan iki güçlü model burada ayrıldı;
  opus, sonnet'e karşı beş görevin üçünde (O3, O4, O5) kazandı, sonnet ikisinde (O1, O2).

**Üç ölçümün dersi:** liste ölçütü ayırt etti ama yanlıydı; açık ölçüt yanlı değildi ama kabaydı (tavan); çift karşılaştırma hem
ayırt etti hem iki bağımsız puanlayıcıda tutarlı çıktı. Ama haiku'nun açık ölçütte 19–20 alması, çiftlerde neredeyse hep kaybetmesinin
"yanlış" değil "daha sığ" olmaktan geldiğini gösteriyor. Sınır: bu bir okuyucu-model sıralaması; rehberin ya da metnin anlaşılırlığını
değil, okuyucuların çıkarım derinliğini ölçüyor. İnsan okuyucu yok.
