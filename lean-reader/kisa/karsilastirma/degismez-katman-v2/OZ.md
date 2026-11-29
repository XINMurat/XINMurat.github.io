---
layout: evidence
title: "Altı fikir: bir ispatın soyut iskeleti"
lang: tr
---

# Altı fikir: bir ispatın soyut iskeleti

Bu belge, Lean ile biçimlendirilmiş bir Riemann hipotezi ispatının iki ayrı biçimlendirmesinde ortak bulunan altı fikri, hiçbir
sürüme özgü ad ya da dosya vermeden anlatır. İspatın doğruluğu hakkında bir şey söylemez.

## Fikir 1 · Tek yönlü sınır yeter

Kritik doğrunun sağında bir sıfır, asal sayma hatasını iki yönde de büyük yapar. Bu yüzden hataya yalnız bir
**üst** sınır koymak, o bölgede sıfır olmadığını gösterir. Araç: pozitif ağırlıklı bir toplamın dönüşümünde kutupların
işareti ve Landau lemması.

**Kaldırılırsa:** üst sınırdan sıfırsızlığa geçiş kalmaz; aynı sınır iki yönlü olarak istenmek zorunda kalır.

## Fikir 2 · Yardımcı kuadratik cisim ve iyi bir d seçimi

Hata, ℚ(√−d)'de asal kalan asallar üzerinden ağırlıklı bir toplama dönüştürülür. d, bükülmüş L-fonksiyonlarının
belirli bir kutuda sıfırı olmayacak şekilde seçilir; böyle d'lerin çoğunlukta olduğunu bir sıfır yoğunluğu ("adayların çoğu
iyi") argümanı verir. Bükülmüş sıfırlar ters işaretle girdiğinden, kutuda olmamaları fikir 1'deki işaret bilgisini korur.

**Kaldırılırsa:** bükülmüş sıfırlar ζ'nin sıfırının katkısını iptal edebilir; fikir 1'in işaret argümanı çöker.

## Fikir 3 · Zorunlu bölünebilirlik

K'nin tamsayılarıyla kompleks çarpımı olan theta fonksiyonlarının yüksek mertebeli türevleri, K'de asal kalan
asallarla (tek üslerde) bölünmek zorundadır. Bölünebilirlik bir asal kuvvetine değil, asal başına bir kez yuvarlanır.

**Kaldırılırsa:** boyutla karşılaştırılacak "zorunlu büyük bölünebilirlik" yoktur; fikir 4'ün alt tarafı boş kalır.

## Fikir 4 · Boyut ile bölünebilirlik çatışması (Liouville / Arakelov ilkesi)

Sıfırdan farklı, tam (integral) bir nesnenin "hacmi" aşağıdan sınırlıdır: sıfırdan farklı bir tamsayı en az 1'dir;
çok boyutlu biçimi çarpım formülü ya da kafes eğimleri. Aynı nesnenin analitik boyutu ise yukarıdan sınırlıdır. Bölünebilirlik
hacmi küçültür; iki sınırın birlikte geçerli olması, bölünebilirliği sayan asal toplamının hatasını sınırlar. Dev ana terim iki
tarafta da görünür ve sadeleşir; hiç hesaplanmaz.

**Kaldırılırsa:** asal toplamı için hiçbir eşitsizlik çıkmaz; ispatın çekirdeği budur.

## Fikir 5 · Yineleme ve ½ üssü

Nesne m kez yükseltilir (theta yükseltmeleri). Her yükseltme bölünebilirliği bir kez daha ekler: kazanç m ile
doğrusal. Biriken maliyetlerin sınırı m² ile büyür. Kazancı maliyetin önünde tutan en büyük seçim m ≈ √x; m'ye bölünce hata
x^(−1/2 + ε) mertebesine iner. ½ buradan gelir.

**Kaldırılırsa:** tek bir yükseltmeyle bir sınır çıkar ama üs ½'ye inmez; Riemann hipotezi yerine daha zayıf bir sıfırsız bölge kalır.

## Fikir 6 · Yardımcı garantiler: yeterince nesne ve kontrollü paydalar

Fikir 4'ün işlemesi için iki şey gerekir. (a) Hedef uzayı neredeyse dolduracak kadar bağımsız nesne olmalı
(harmonik analiz: ikinci moment). (b) Nesneleri tam yapmak için gereken paydalar küçük olmalı; bunu Galois temsilleri ve
Selmer/Sha uzunlukları denetler.

**Kaldırılırsa:** (a) olmadan determinant az sayıda vektöre dayanır, alt sınır işe yaramaz; (b) olmadan tamlık için ödenen bedel
kazancı yutar.
