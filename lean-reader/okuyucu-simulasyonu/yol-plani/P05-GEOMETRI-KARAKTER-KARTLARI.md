---
layout: evidence
title: "P05: geometri ve karakter sınırı — beş yerel kart (K03–K05)"
lang: tr
---

# P05: geometri ve karakter sınırı — beş yerel kart (K03–K05)

2026-11-29 · Kaynak okuması: imzalar ve doğrudan kanıt satırları. Lean yeniden derlemesi, export sorgusu veya okuyucu deneyi yapılmadı. Eski puanlar (Q5 = 1 dahil) değişmedi. [H] işaretleri yazarın yorumudur.

## Ne yapıldı, ne yapılmadı

Plan bu adım için beş ayrı yerel kart istiyor. Her kart şunu söyler: hedef ne diyor, nasıl kanıtlanıyor ya da hangi varsayımları alıyor, ve sonraki açık ne. Bu kartlar Q5'in ("Galois temsilleri, theta ve geometri hangi görevleri üstlenir?") tamamını açıklamaz. Galois satırının kaynakları başka bir oturumun notunda: moduller/galois-kaynaklari.md *(yayımlanmadı)* (`TLiftK` + `GeoOne`). Bu kartlar, o satırın altındaki **kafes geometrisi ve karakter toplamı** katmanını açar.

## Kart 1 · `FrameReal_at` — kafes geometrisinin girdi paketi

[S1, 519–532] `FrameReal_at D sg de eB` bir varlık önermesi. Bir sonsuz yer v, matrisler `Y`, `Y'`, `Ball = Bf · Vr` (Vr birimdik sütunlu) ve pozitif ağırlıklar γ vardır. Bunlar için:
- `LatGeom` koşulu sağlanır,
- parametreler `−1 ≤ η0 ≤ sg/2`, `η1 ≤ sg/2`, `√e0 ≤ sg/2` ve `2·e0 ≤ eB` aralıklarındadır,
- boyut artışı `Σ(|ιf u| − |ι u|) ≤ de · RsG ιf` ile sınırlıdır,
- `InputSG` geçer.

[H] Okuyucu için anlamı: her kelime u için seçilen kafes tabanının bir sonsuz yerde "neredeyse birimdik" bir çerçeveye yerleştirilebildiğini söyleyen bir paket. Bu bir girdidir; doğrudan kanıtı bu turda okunmadı. Kart 2, bu paketin alanlarıyla aynı biçimdeki varsayımları tüketiyor.

## Kart 2 · `joint_a_ramified_holds` — dallanmış durumda eğim alt sınırı

Önerme `JointARam` [S3, 197–222] şunu söyler: `LatGeom`, `LatNum`, birimdik `Vr`, `0 < sg ≤ 1/20`, `Dstar/sg ≤ RsG ιf`, `de ≤ 1/4` ve `InputSG` sağlanıyorsa

`s − log|I| − (1−δ)⁻¹·(4u·log(1 + HH/u) + ((5·sg + 3·√de) + 4·√(2·e0))·HH) ≤ muDef b' X' cc`.

Yani birleşik kafesin eğimi (`muDef`), ölçek s'den yalnız açıkça yazılmış hata terimleri kadar aşağıda olabilir.

Kanıt [S2, 254–258]: `ramification_condition_holds`'ın ilk bileşeni. O da `ramification_linear_case_holds` ile iki doğrusal cebir girdisi (f1, f2) alıp `flat_lattice_theorem_holds` ve `sharp_flat_lattice_theorem_holds`'a verir [S2, 245–252].

Açık: `flat_lattice_theorem_holds` ve `ramification_linear_case_holds`'ın içi.

## Kart 3 · `word_count_bound_holds` — kelime sayısından RsG'ye

Önerme `WordsR` [S3, 471–474]: `C0·Gam²/sg ≤ |I|` ve her i için `Dstar/(Gam²·C0) ≤ |ιf i|` ise `Dstar/sg ≤ RsG ιf`.

Kanıt [S2, 279–294] tamamen sayısal. `RsG ιf = Σ |ιf i|` en az `|I|·Dstar/(Gam²·C0)` eder. Bu da `C0·Gam²/sg` ile çarpılınca `Dstar/sg` olur.

Okuyucu için anlamı: Kart 2'nin `Dstar/sg ≤ RsG` varsayımı, yeterince çok kelime ve her kelimede yeterince büyük boyut olunca kendiliğinden sağlanıyor. Bu kartta geometri yok, yalnız sayma var.

Küçük örnek (gerçek değer değil): C0 = 2, Gam = 1, sg = 0,05, Dstar = 1. Koşul `40 ≤ |I|` ve her kelimede `|ιf i| ≥ 0,5`. 40 kelime, her biri boyut 1: RsG = 40 ≥ 1/0,05 = 20.

## Kart 4 · `linkGLOBAL7_min` — aile düzeyinde bağlantının varsayımları

[S4, 723–735] `linkGLOBAL7_min`, bir `FamP` için `TuSize Fm → LinkGLOBAL7 Fm …` verir. Kanıtı kısa bir birleştirme (`linkGLOBAL7_items`). Asıl içerik varsayım listesinde:
- `MassRatio₂`, `BaseVolumeEqualsMass`, `SigmaDegreeTwoSidedBoundOfGap` (kütle ve hacim özdeşlikleri),
- eğim alt ve üst sınırlarının açık parçaları (`FamilySlopeLowerOpenPart`, `FamilySlopeMaxOpenPart`),
- `ColVal` boş olmama, `FreeT`, `SlopeLine`,
- üç Hecke seviye koşulu (`HeckeIntegralLevelZero`, `HeckeRamifiedLevelZero`, `SecondBranchInclusionLength`).

[H] Okuyucu için anlamı: bu kart geometrinin "ne istediğini" gösteriyor. Kütle formülü, eğim sınırları ve Hecke seviyeleri aileye girdi olarak geliyor. Bu varsayımların her birinin nihai ailede nasıl sağlandığı bu turda izlenmedi. K03'ün asıl derinliği burada.

## Kart 5 · `CharacterBalanceMoves` — karakter dengesi ve Gm sınırı

[S5, 12–340] bir ad alanı. Toplamı sonlu abelyen grup H'nin toplamsal karakterlerine ayırır:
- `sum_A` [S5, 28]: bir alt grup A0 üzerinde karakter toplamı, karakter A0'da önemsizse `|A0|·ψ(e1 t)`, değilse 0. Bu bilinen dikgenlik bağıntısı.
- `one_char` [S5, 202–210]: tek bir karakter kümesi `Kp` için sınır. Önemsiz olmayan karakterlerde gözlenen toplamın beklenen `c·|TT|`'den sapması `ρ·|TT|` ile, `ell ψ` ise `Ko` ve `L` ile sınırlıysa, Th toplamı R cinsinden sınırlanır.
- `ch_core` [S5, 343–352]: bu parçaları birleştirir. `HostFactsS`, `SizesA`, `ThinScales`, `CostWindows`, `RestSize` ve `CharsA` koşulları altında sonuç `GmA ≤ x^(1/2 + (C+3)ε) + SigA`. Kanıt `derivative_integral_all` ile başlıyor.

Okuyucu için anlamı: Gm sayımı, karakterlerin dikgenliği ile ana terim ve hata terimine ayrılıyor. Ana terim karekök ölçeğinde (`x^(1/2+…)`). Kalan `SigA`, ayrıca sınırlanması gereken karakter toplamları. Bu, rotadaki "Aile verisinden büyüme sınırına" adımının (`ch_core`/`ch_top` kartı) iç yapısı.

## Kabul ölçütü

P05 ölçütü: FrameReal_at, joint_a_ramified_holds, word_count_bound_holds, linkGLOBAL7_min ve CharacterBalanceMoves için ayrı yerel kartlar. **Karşılandı.**

Kartların derinliği eşit değil:
- Kart 3 kanıtıyla birlikte tam okundu.
- Kart 2 ve Kart 5'te önerme ve birinci kat kanıt okundu.
- Kart 1 ve Kart 4'te yalnız tanım ve imza okundu.

Açık kalanlar (K03–K05):
- `FrameReal_at`'in nihai ailede nasıl üretildiği,
- `linkGLOBAL7_min`'in on bir varsayımının sağlanışı,
- `flat_lattice_theorem_holds`'ın içi,
- `SigA` sınırı,
- Q5'in Galois/theta tarafı (galois-kaynaklari.md'de kısmen).

## Öz kontrol soruları

1. `word_count_bound_holds` bir geometri sonucu mu? Hayır, saf sayma.
2. `linkGLOBAL7_min` kanıtı kısa; bu, geometrinin kolay olduğunu mu gösteriyor? Hayır. İçerik varsayımlarda ve onlar ayrı kanıtlanmalı.
3. `ch_core`'daki `SigA` neden ayrı? Önemsiz olmayan karakter toplamlarının dengesizliği; dikgenlik onu yok etmiyor, yalnız ayırıyor.

Bu cevaplar yazarın öz kontrolüdür.

## Kaynaklar (SHA-256)

- [S1] `src/Formalism/SharpRestriction/GlobalSchurBounds/TopDensityNGeSixteen.lean` — 519–532 · `f952a3ad11b8a3e5ae77f196fa3c434780eea7db9905f9a6941148d8e2d299b7`
- [S2] `src/Formalism/SizeWindowBrackets/ChainSlopeWindows/JointDModelAppliesUnitLattice.lean` — 245–294 · `07ec76e7f620ab0d88a42e2da3d1b714665a9476690ebcdd89838014177e3295`
- [S3] `src/Formalism/SizeWindowBrackets/FrameTraceRatioFinEquiv.lean` — 197–222, 471–474 · `8487d2f1b12227416fe72c5e1f70f4b41e8518d908f8ae00d81c236fe8cfa2a2`
- [S4] `src/Formalism/SharpRestriction/GlobalSchurBounds/LinkMin.lean` — 723–735 · `941b138648541f9ee32e8380de9fba54e5a86e6f1d1d639393d148fac7754ad8`
- [S5] `src/Development/AutomorphicArithmetic/DedekindLFunctions/LandauTheorems/ChCore.lean` — 12–30, 202–210, 343–352 · `80ceae1e3c5728267fe7e7848342ca2d754c5363e9b6d8ae2d628c70f26772e0`
