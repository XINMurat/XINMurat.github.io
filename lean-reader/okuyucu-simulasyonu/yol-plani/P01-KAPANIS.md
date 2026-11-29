---
layout: evidence
title: "P01: fills yolunun ana teoreme bağlanması"
lang: tr
---

# P01: fills yolunun ana teoreme bağlanması

2026-11-29 · Dördüncü inceleme. Kaynak okuması ve export sorgusu; Lean yeniden derlemesi veya çekirdek denetimi yapılmadı. Yeni okuyucu deneyi yapılmadı; eski puanlar değişmedi.

## Kısa anlatım

Önceki incelemelerde iki kenar açık kalmıştı. Bu incelemede ikisi de kaynaktan okundu ve üst zincir export'taki ispat gövdeleriyle ayrıca doğrulandı.

**1. Noktanın `fills` alanı nereden geliyor?** `Led.exists_ledPart` bir `LedPart` kurar. Bu yapının `ta` alanı açıkça yazılır: `⟨setInst X N, Y.Gy, hs1, hs2, hfill, …⟩` [S1, 241–243]. Buradaki `hfill`, `GlobalTheory.Refill.exists_refill`'in döndürdüğü `∀ w, G.ParametersFill X C.GK w` önermesidir [S1, 197–198]. `exists_refill` bu önermeyi yeni bir tahminle değil, doğrudan kurar: `inst` örneği seçilir, gain eşitliği `inst_fill` ile, tau sıfırlama dalı `if_pos` ile, TTP kümesi `ext` ile gösterilir [S2, 318–335]. `setInst X N` yalnız kafes alanını değiştiren `{ X with }` kaydıdır [S1, 192–193].

Ardından `LedPart.pt` noktayı kurar ve `fills` alanını `fills_tr` ile taşır: `fills := fun w => fills_tr … p.ta.Gx C.GK w (p.ta.fills w)` [S3, 390]. `instTr` de `{ X with }` biçimindedir [S3, 199]. Yani noktanın `fills` kanıtı, `exists_refill`'de kurulan kanıtın iki kayıt dönüşümüyle taşınmış hâlidir.

**2. Bu kurucu ana teoreme nasıl bağlanıyor?** `classSel`'den yukarıya beş çağrı adımı bulundu ve dördü export'ta doğrulandı:

| Adım | Bildirim | Bir sonrakini ispat gövdesinde kullanıyor mu? |
|---|---|---|
| 1 | `UpperTheory.LiteratureTheorems.every_character_of_literature_of_vWin` (daha önce eşlenmiş) | Export'ta önceden gözlenmiş: kullanıyor |
| 2 | `UpperTheory.Lit.every_character_of_theta_integrals_local_matching` | Evet (15 gövde bağımlılığından biri) |
| 3 | `UpperTheory.Lit.nonempty_hyps_definite_side_of_closed_bound` | Evet (205 bağımlılıktan biri) |
| 4 | `GlobalTheory.Fc.S0.StageU.hypotheses_nonempty_of_unramified_exponents_alt` | Evet (116 bağımlılıktan biri) |
| 5 | `GlobalTheory.Fc.nonempty_hyps_of_allRows_alt` → `UpperTheory.Top.classSel` | Evet (301 bağımlılıktan biri) |

Adım 1'in üstü önceki turlarda export'tan okunmuştu: `riemannHypothesis → rhOfAll → allChi → everyCharacter → everyCharacter_of_row → every_character_of_literature_of_vWin`. Ham sorgu sonucu P01-EXPORT-ZINCIR.json *(yayımlanmadı)* dosyasında.

## Bütün yol

`riemannHypothesis` → … → `every_character_of_literature_of_vWin` → (4 export adımı) → `classSel` → `recS` → `existsObjects_of_admissibleTwistDatum` → `objCP_and_of_recExP` → `Led.exists_ledPart` → `LedPart.pt` → `kit_of_points` → `exists_famP_of_kits` → `FamP.fills`.

`fills` kanıtının kaynağı: `exists_refill` (doğrudan kuruluş) → `setInst` → `LedPart.ta.fills` → `fills_tr` → `Pt.ta.fills` → `Kit.pt` → `famOfKits.fills`.

## Kabul ölçütü

P01 ölçütü: üretici → ara paket → tüketici; her okunmuş kenarın kaynak yeri ve koşulu; okunmamış kenar açık. **Karşılandı.** Koşullar ayrı kalıyor ve bu kapanışın kapsamına girmiyor:
- `exists_ledPart`'ın varsayımları (`Std C`, `RecOK`, `LedOK`, `HostArith` …),
- `exists_refill`'in varsayımları (karakterin sonlu bükülme kümesi, `0 < DGam`, `Fval` sıfırlığı).

Bu varsayımların nihai ailede nasıl sağlandığı, P02 ile P05'in konusudur.

## Sınırlar

- Üst zincirin 2.–5. adımları önce metin aramasıyla bulundu, sonra export'taki ispat gövdeleriyle doğrulandı. Hiçbir adımda çekirdek denetimi yapılmadı.
- Tek bir yol gösterildi. `classSel`'in iki çağıranı var (`nonempty_hyps_of_allRows` ve `_alt`); diğer dal okunmadı.
- `fills` yalnız formül eşitliğini söyler. gain ve tau adaylarının geometrik sınırları sağladığını söylemez (P02).

## Kaynaklar

- [S1] `src/Development/AbelianVarietyTheory/Proofs/GlobalInterpolation/ExistsLedPart.lean` — okunan: 192–229 · SHA-256 `3ff777efb7a001c30042830ed4ac6e7724cc990695c2e14ac4cf053a731e7070`
- [S2] `src/Development/AbelianVarietyTheory/Proofs/GlobalInterpolation/ExistsRefill.lean` — okunan: 315–339 · SHA-256 `b7432a260d77d32cee24b8b05cb7c55cefaebfc63dedaa879701a780cb07c3ac`
- [S3] `src/Development/AbelianVarietyTheory/Definitions/GlobalTwisting/SetUnipotentTranslate.lean` — okunan: 148–160, 192–199, 279, 379–400 · SHA-256 `52560bbc51e012b706fc6838bfa75eb15f2cf05f7e6f9ccde98d2d8b5c5c60df`
- [S4] `src/Formalism/SharpRestriction/InertJacobiLevels/AsmIface.lean` — okunan: 146–155 (`TiesAt` alanları)
- [S5] Çağrı satırları: `EveryCharacterOfLiteratureOfVWin.lean:810`, `SiegelEisensteinSecondTermHypotheses.lean:44, 69`, `HypothesesNonemptyOfUnramifiedExponents.lean:41`, `NonemptyHypsOfAllRows.lean:19, 51`

## Öz kontrol soruları

1. `fills` noktada yeniden ispatlanıyor mu? Hayır. `exists_refill`'de kurulup `fills_tr` ile taşınıyor.
2. Üst zincirin metin aramasıyla bulunması yeterli mi? Hayır. Bu yüzden export'taki ispat gövdeleriyle de doğrulandı.
3. P01'in kapanması gain/tau'nun geometrik sınırlarını verir mi? Hayır. O iş P02'nin.

Bu cevaplar yazarın öz kontrolüdür.
