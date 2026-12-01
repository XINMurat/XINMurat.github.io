---
layout: evidence
title: "Ana eşitsizlik (`star_inequality`) — ispat metni"
lang: tr
---

# Ana eşitsizlik (`star_inequality`) — ispat metni

Kaynak: `grh/src/New/Reduction/MainInequality.lean`, satır 87–157.
Kısaltmalar: `dim = D.targetDim`, `M = D.mainAmount`, `rem = D.totalRemainder`, `m = D.m`, `f = D.f`, `a = D.a`, `L = D.logB = log b`, `u = D.errorUnit`.

**Önerme.** `m · rem ≤ f · a · L⁵`.

## 1. İspatın fikri

Theorem B (`enough_forms`) sonlu bir öteleme kümesi `t ⊂ GL` verir; `t`'deki ötelemelerin görüntüleri hedef uzayın en az `(1 − 4/b²)·dim` boyutunu doldurur ve `#t · dim(kaynak) ≤ 5·dim·log(1+2b²)`. Theorem A(a) "kısa" tam kaynak formlarının (her ötelemede, her `σ` için kare normu `≤ exp(M − m·rem + faL⁴)`) kaynağı gerdiğini söyler; dolayısıyla kısa formların `t`-görüntüleri aynı alt uzayı gerer ve oradan `n ≥ (1 − 4/b²)·dim` elemanlı lineer bağımsız bir aile `y` seçilir. Bu aile için kovolüm üstten Hadamard ile `n·(M − m·rem + loss)`, indeks Theorem A(b) ile `dim·indexPerDim` ile sınırlanır. Theorem C (`integral_forms_long`) alttan `dim·(M − 3·loss) ≤ kovolüm + 2·indeks` verir. `M + loss ≥ 0` ve `n ≤ dim` olduğundan `M`'li terimler sadeleşir: `n·m·rem ≤ dim·err`. Son olarak `dim ≤ 2n` ile `n`'ye bölünür ve hata `|2·err| ≤ faL⁵` ile kapatılır.

## 2. Adımlar

1. **(91–94, `obtain … := D.enough_forms`)** `dim > 0` ve öyle bir sonlu `t ⊂ GL` var ki `#t · dim_ℂ(kaynak) ≤ 5·dim·log(1+2b²)` (ht_card) ve `(1 − 4/b²)·dim ≤ dim_ℂ(⨆_{g∈t} im(g𝔭))` (h_fill). [kaynak]
2. **(95–100, `let`)** Tanımlar: `loss = f·a·L⁴`; `logNormSq = M − m·rem + loss`; `indexPerDim = 10·log(1+2b²)·u`; `short = {φ tam : ∀ g ∈ GL, ∀ σ, ‖Θ₁(g𝔭 φ)‖²_σ ≤ exp(logNormSq)}`.
3. **(101, `h_span`)** `span_ℂ(short) = kaynak uzayının tamamı` (Theorem A(a)). [kaynak]
4. **(104–106, `obtain ⟨n, y, …⟩`)** Ara iddia: `n ∈ ℕ` ve `y : Fin n → hedef` vardır; `y` lineer bağımsız, `(1 − 4/b²)·dim ≤ n` ve her `i` için `∃ g ∈ t, y_i ∈ g𝔭(short)`. [kaynak]
5. **(107, `let images`)** `images = ⋃_{g∈t} g𝔭(short)`.
6. **(108–109, `span_eq`, `simp`)** `span(images) = ⨆_{g∈t} im(g𝔭)`: span birleşime dağılır, `span(g𝔭(S)) = g𝔭(span S) = g𝔭(⊤) = im(g𝔭)` (adım 3 ile). [kaynak] (hedef yazılı; kullanılan eşitlikler simp listesinde adlarıyla verilmiş)
7. **(110, `obtain … exists_fun_fin_finrank_span_eq`)** `images` içinden, uzunluğu `dim span(images)` olan lineer bağımsız bir `y` seçilir (her `y_i ∈ images`). [kaynak]
8. **(111, `refine`, `rwa [span_eq]`)** `n := dim span(images)`; `(1 − 4/b²)·dim ≤ n` adım 1'deki h_fill'den, `span_eq` ile yeniden yazılarak. [kaynak]
9. **(112, `simpa`)** `y_i ∈ ⋃_{g∈t} g𝔭(short)` ⇔ `∃ g ∈ t, y_i ∈ g𝔭(short)`. [kaynak]
10. **(113, `hn_le`, `simpa`)** `n ≤ dim`: lineer bağımsız `n` vektör, hedef uzayının boyutundan fazla olamaz (`#Fin n = n` ve `finrank hedef = dim` özdeşleştirmesi simp'e bırakılmış). **[tahmin]**
11. **(115–119, `h_cov`)** Kovolüm: `CovolumeLe y (n·logNormSq)`. Hadamard'a (`covolumeLe_of_normSqAt_le`) göre her `i, σ` için `‖y_i‖²_σ ≤ exp(logNormSq)` yeterli; `y_i = g𝔭 φ`, `φ ∈ short` alınır, `normSqAt_targetLattice` ile kafes normu `‖Θ₁ y_i‖²_σ`'ya çevrilir ve kısalık tanımı uygulanır. [kaynak]
12. **(121, `h_index`)** İndeks: `IndexLe y (dim · indexPerDim)`. [kaynak]
13. **(122, `h_errorUnit_nonneg`)** `u ≥ 0` (`HasLogBound.pos`). [kaynak]
14. **(123–125, `hy_int`)** Her `i` için `∃ g ∈ t, y_i ∈ g𝔭(tam formlar)` (kısa ⊂ tam). [kaynak]
15. **(126, `refine (indexLe_normalizedPoincare …).mono`)** Theorem A(b) `IndexLe y (#t·dim(kaynak)·2u)` verir; monotonluk ile `#t·dim(kaynak)·2u ≤ dim·indexPerDim` göstermek yeter. [kaynak]
16. **(127–128, `calc`, `grw [ht_card]`)** `#t·dim(kaynak)·(2u) ≤ 5·dim·log(1+2b²)·(2u)`; çarpanın `2u ≥ 0` olması yan koşulu adım 13'ten. [kaynak] (ana eşitsizlik yazılı) — yan koşulun nasıl kapandığı **[tahmin]**
17. **(129, `ring`)** `5·dim·log(1+2b²)·2u = dim·(10·log(1+2b²)·u)`. [kaynak]
18. **(132–134, `h_long`)** Theorem C: `dim·(M − 3·loss) ≤ n·logNormSq + 2·dim·indexPerDim`. [kaynak]
19. **(135, `h_loss_pos`)** `loss > 0`. [kaynak]
20. **(136–137, `h_main`)** `n·(M + loss) ≤ dim·(M + loss)`; `n ≤ dim` (adım 10) ve `M + loss ≥ 0` (`mainAmount_nonneg` + adım 19). [kaynak]
21. **(138, `let err`)** `err = 4·loss + 2·indexPerDim`.
22. **(139–141, `h_both`, `simp`+`linarith`)** `n·m·rem ≤ dim·err`. [kaynak] (hedef yazılı). Doğrusal birleşim: h_long açılınca `n·m·rem ≤ n·M + n·loss − dim·M + 3·dim·loss + 2·dim·indexPerDim`; h_main ile `n·M + n·loss ≤ dim·M + dim·loss`; toplam `n·m·rem ≤ dim·(4·loss + 2·indexPerDim)`. **[tahmin]** (katsayılar 1·h_long + 1·h_main)
23. **(143, `h_half`)** `dim ≤ 2n`. [kaynak]
24. **(144, `h_share`)** `4/b² ≤ 1/2` (`le_of_hasLogBound`). [kaynak]
25. **(145, `ring`)** `dim = (1 − 1/2)·dim·2`. [kaynak]
26. **(146, `grw [h_share]`)** `(1 − 1/2)·dim·2 ≤ (1 − 4/b²)·dim·2`. [kaynak]; `dim·2 ≥ 0` yan koşulunun kapanışı **[tahmin]**
27. **(147, `grw [h_many]`)** `(1 − 4/b²)·dim·2 ≤ n·2`. [kaynak]
28. **(148–149, `hn_pos`)** `n > 0`: `0 < dim ≤ 2n` ve `2 ≥ 0`'dan. [kaynak]
29. **(151, `h_err`)** `|2·err| ≤ f·a·L⁵` (`le_of_hasLogBound`). [kaynak]
30. **(152, `refine le_of_mul_le_mul_left _ hn_pos`)** `n > 0` olduğundan `n·(m·rem) ≤ n·(faL⁵)` göstermek yeter. [kaynak]
31. **(153, `grw [h_both, ← le_abs_self]`)** `n·m·rem ≤ dim·err ≤ dim·|err|`; `dim ≥ 0` yan koşulu. [kaynak]
32. **(154, `grw [h_half]`)** `dim·|err| ≤ 2n·|err|`. [kaynak]
33. **(155, `rw`)** `2n·|err| = n·|2·err|`. [kaynak]
34. **(156, `grw [h_err]`)** `n·|2·err| ≤ n·faL⁵`; `n ≥ 0` yan koşulu. [kaynak]

## 3. Çağrılan büyük lemmalar

- `enough_forms` (Theorem B): `dim > 0` ve `∃ t`, `#t·dim(kaynak) ≤ 5·dim·log(1+2b²)`, `(1−4/b²)·dim ≤ dim ⨆_{g∈t} im(g𝔭)`. → ötelemeler ve ailenin büyüklüğü (adım 1).
- `span_short_integralRamified_eq_top` (Theorem A(a)): kare normu `exp(M − m·rem + faL⁴)` ile sınırlı tam formlar kaynağı gerer. → kısa ailenin varlığı (adım 3).
- `indexLe_normalizedPoincare` (Theorem A(b)): `y_i ∈ ⋃_{g∈t} g𝔭(tam)` ise `IndexLe y (#t·dim(kaynak)·2u)`. → indeks sınırı (adım 15).
- `TwistedLattice.covolumeLe_of_normSqAt_le` (Hadamard): her `‖z_i‖²_σ ≤ eʰ` ise `CovolumeLe z (n·h)`. → kovolüm sınırı (adım 11).
- `normSqAt_targetLattice`: hedef kafesteki `σ`-kare normu `= ‖Θ₁ y‖²_σ`. → kısalık koşulunu kafes normuna bağlamak (adım 11).
- `integral_forms_long` (Theorem C): lineer bağımsız, `n ≥ (1−4/b²)·dim`, `IndexLe y δ`, `CovolumeLe y c` ⇒ `dim·(M − 3faL⁴) ≤ c + 2δ`. → alt sınır (adım 18).
- `mainAmount_nonneg`: `M ≥ 0`. → `M` terimlerinin sadeleşmesi (adım 20).
- `exists_fun_fin_finrank_span_eq` (Mathlib): bir kümenin içinden span boyutu kadar lineer bağımsız vektör. → aileyi seçmek (adım 7).
- `HasLogBound.pos`, `le_of_hasLogBound`: ölçek varsayımlarından pozitiflik ve büyüklük karşılaştırmaları. → adım 13, 19, 24, 29.

## 4. İçini açıklayamadığım adımlar

- Adım 13 ve 19 (`HasLogBound.pos`): hangi ölçek varsayımlarından `u > 0`, `loss > 0` çıktığı bu dosyada görünmüyor.
- Adım 24 (`4/b² ≤ 1/2`) ve adım 29 (`|2·(4faL⁴ + 20·log(1+2b²)·u)| ≤ faL⁵`): `le_of_hasLogBound` genel bir otomasyon; hangi ölçek eşitsizlikleriyle kapandığı (ör. `20·log(1+2b²)·u ≪ faL⁵`, `u = faL³`) gövdesi okunmadan açıklanamıyor.
- Adım 10: `finrank hedef = dim` özdeşliğinin simp tarafından nasıl kurulduğu (tanımsal mı, simp lemması mı) belirsiz.
