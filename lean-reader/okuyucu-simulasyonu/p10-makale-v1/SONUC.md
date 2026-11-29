---
layout: evidence
title: "P10 sonucu: makale ve üç tabanla karşılaştırma"
lang: tr
---

# P10 sonucu: makale ve üç tabanla karşılaştırma

2026-11-29. [Makale](MAKALE-P10.html) · Makale hash'i *(yayımlanmadı)* · Karşılaştırma verisi *(yayımlanmadı)* · [TAMND](KARSILASTIRMA-TAMND.html) · [MIT](KARSILASTIRMA-MIT.html) · [XINMurat](KARSILASTIRMA-XINMURAT.html)

## Yöntem

- **Makale:** yalnız iki kaynaktan yazıldı: [tek okuma yolu](../yol-plani/OKUMA-YOLU.html) ve [P09 okuyucu cevapları](../p09-okuma-yolu-v1/CEVAPLAR.html). Yeni kaynak okuması ya da dış site bilgisi kullanılmadı. Taban karşılaştırmasından önce hash'le donduruldu.
- **Sorular:** önceki turlarla aynı sekiz soru ve aynı 0/1/2 içerik ölçeği.
- **Tabanlar:** taban seviyeleri tur 9'dan **sabit** alındı; siteler yeniden puanlanmadı. Bunun üç nedeni var:
  - karşılaştırılabilirlik,
  - TAMND sitesinin doğrudan erişimde 403 vermesi,
  - XINMurat tabanının ilk Lean vaka sayfası olması. Bu çalışmadan doğan yeni sayfa (`case-study-lean-reader`) yayında değil ve kendi kendini karşılaştırmamak için taban olarak alınmadı.
- **Puanlayan:** aynı yazar. Kör değil, nedensel değil.

## Sonuç

| Taban | Makale fazla / aynı / az (P10) | (tur 9) | Ne değişti |
|---|---|---|---|
| TAMND matematik anlatımı | 2 / 5 / 1 | 2 / 4 / 2 | Q3 artık aynı düzeyde (1 → 2, site 2). Q5'te site hâlâ önde |
| MIT doğrulama kaydı | 6 / 2 / 0 | 6 / 2 / 0 | Değişmedi. MIT sayfası mekanizma anlatmıyor; amacı farklı |
| XINMurat ilk vaka sayfası | 6 / 2 / 0 | 6 / 2 / 0 | Değişmedi. Vaka sayfası aracı anlatıyor, matematiği değil |

Makalenin içerik düzeyi `2, 2, 2, 2, 1, 2, 2, 2`. Tur 9'dan tek fark Q3. Değişim P04'ün eklediği bilgiden ve P09 okuyucusunun onu aktarmasından geliyor.

## Makalenin tabanlara göre yeni taşıdıkları

Aşağıdaki öğeler önceki makalelerde de yoktu. Taban sitelerde olup olmadıkları bu turda yeniden kontrol edilmedi.
- Asal çiftinin analitik iyilik koşulu (`PairGood`: bükülmüş karakterlerde sıfırsız kutu ve karekök toplam sınırı) ve çiftin bir yoğunluk argümanıyla var olması.
- Döngüsellik sorusunun kaynak düzeyinde ele alınışı ve sınırı.
- 401'in zorunlu olmadığı (ThmBab her Ct ≥ 1 için) ve 400'ün sayısal kaynağı.
- θ'nın 1/2'ye yaklaşabilmesinin mekanizmadaki yeri (θ ≤ 3/4 gözlemi ve "θ ≥ 0,9 olsaydı" karşı örneği).

## Makalenin hâlâ kaybettiği

- **Q5:** Galois temsilleri ve theta yükseltmesinin işlevi. TAMND sitesi burada 2, makale 1. Bu, dokuz turun ve P01–P07'nin kapatamadığı tek büyük boşluk.
- Üst zincirin (`riemannHypothesis … everyCharacter`) iç matematiği. Makale yalnız adları ve sırayı veriyor.

## Bu sonuç neyi göstermez

- Sitelerin genel kalitesini ya da bir sıralamayı göstermez. Her taban farklı bir amaçla yazılmış.
- İnsan anlama oranını ya da öğrenme artışını göstermez.
- "Fazla" bir sorunun içerik düzeyidir; bir metnin diğerinden daha doğru olduğu anlamına gelmez.
- Taban seviyeleri tur 9'da kodlandı. Sitelerin o tarihten sonra değişip değişmediği kontrol edilmedi.
