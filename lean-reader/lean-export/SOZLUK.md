---
layout: evidence
title: "Kavram sözlüğü"
lang: tr
---

# Kavram sözlüğü

Tanım temelli kısa açıklamalar; yazar yorumu [H], ikinci okuyucu denetimi yapılmadı. Kaynak commit’i ortak bildirim verisindedir.

## Row0b

Düzenli cebirsel ve polarized-pair koşullarını sağlayan girdilerden, PropsB özelliklerini taşıyan bir Galois temsili ile wt ve HT verilerinin varlığını isteyen önerme. PropsB alanlarının tamamı burada açıklanmış değildir.

Kaynak: src/Development/AutomorphicArithmetic/Foundations/GaloisRepresentations/TypeConditions/WeightsConjBis.lean:69 *(yayımlanmadı)*.

```lean
def Row0b : Prop :=
```

## VWin

Her ψ : PChar için VWinAt ψ 401 isteyen önerme. 401 parametresi tanımda açıkça yer alır; VWinAt içindeki bütün niceliklerin açıklaması ayrı okumadır.

Kaynak: src/Development/AutomorphicArithmetic/CharacterBoxes/ExistsPageN.lean:49 *(yayımlanmadı)*.

```lean
def VWin : Prop := ∀ ψ : PChar, VWinAt ψ 401
```

## TLiftK

CM cisim, uzay, karakter ve ağırlık koşulları altında yeterince büyük boyutlarda IsLift sağlayan U′ varlığını isteyen önerme. Bu özet uzun tanımdaki tüm koşulların yerini tutmaz.

Kaynak: src/Development/AutomorphicArithmetic/Foundations/GaloisRepresentations/ThetaParseval/HalfIndexLattices/TLiftK.lean:12 *(yayımlanmadı)*.

```lean
def TLiftK : Prop :=
```

## OpenImageCondition

Bu kaynakta tek alanı galoisRepOfPolarizedPairLit : RowT olan bir Prop yapısı. Adından hareketle ek koşullar varsayılmamalı.

Kaynak: src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/ThresholdArguments/DenseThresholdCases/TemperedProductOfSquareIntegrable.lean:207 *(yayımlanmadı)*.

```lean
structure UpperTheory.LiteratureTheorems.OpenImageCondition : Prop where
```

## Module.IsTorsionFree

Üretilmiş _proof_1 tipinin sonuç yüklemi. Buradaki E ve Ω cisimleri, Algebra E Ω yapısıyla modül ilişkisine girer. Sonucun tam uygulama argümanları generated-proof-type.json içinde korunur; Mathlib tanımı bu turda ayrıca açılmadı.

Dayanak: tip ağacı *(yayımlanmadı)*, tip ifade kimliği 7683672.
