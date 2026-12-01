---
layout: evidence
title: "Geri kontrol: MATEMATIK-METNI.md ↔ Lean kaynağı"
lang: tr
---

# Geri kontrol: MATEMATIK-METNI.md ↔ Lean kaynağı

Yalnız `MATEMATIK-METNI.md` ve `grh/src/` altındaki Lean dosyaları okundu.

**S1 — UYUŞUYOR.** `Zeros/Criterion.lean:37` `New.LFunction_ne_zero_of_primeRemainder_le` teoremini gösteriyor. Varsayımlar (`8 ∣ q₀`, `d₀ % 8 = 7`, `d₀.Coprime q₀`, `1/2 < β`, her asal `d ≡ d₀ [MOD q₀]` için `∀ᶠ x in atTop, R ≤ x^(β-1)`) ve sonuç (`ψ` mod q₀, `ρ ≠ 1`, `β < re ρ` ⇒ `L(ρ,ψ) ≠ 0`) çeviriyle birebir örtüşüyor. Lean ayrıca `NeZero q₀` istiyor; "pozitif" sözü bunu karşılıyor ama S1 metninde açıkça yazmıyor (önemsiz).

**S2 — UYUŞUYOR.** Beş koşul `MainInequality.lean:80-85` docstring'inde (dördü) ve `Data/Sizes.lean` 46, 52, 58, 63. satırlardaki lemmalarda (`x^10⁶ ≤ x₁`, `x₁^10⁶ ≤ b`, `(log x₁)^6 ≤ log b`, `(log b)^100 ≤ x`) aynen geçiyor; üsler ve yönler doğru. Not: `log log b ≥ 10¹² C_P` yalnız docstring'de geçiyor, Sizes.lean'in alıntılanan aralığında yok. Bunlar teoremin varsayımı değil, `D : Data P` verisinin özellikleri; metin bunu "Ölçek koşulları" diye sunduğu için yanlış değil, ama "D verisi bunları sağlar" diye eklenebilir.

**S3 — UYUŞUYOR.** `AdmissibleData.lean:113-114` `m_mem : m ∈ [exp(logX/2), 2·exp(logX/2)]`, yani √x ≤ m ≤ 2√x; `Sizes.lean:69` `m_sq_mem_Icc : m² ∈ [x, 4x]`. Satırlar doğru.

**S4 — UYUŞUYOR.** `MainInequality.lean:87-88` `star_inequality`: `D.m * D.totalRemainder ≤ D.f * D.a * D.logB ^ 5`. "rem" = `totalRemainder`; üs 5 doğru.

**S5 — UYUŞUYOR.** `OneSidedBound.lean:33-35` `Data.primeRemainder_le`: `R_{q₀}(x) ≤ φ(q₀)·log⁶b/m + |R_{q₀}(x₁)| + log b·|R₁(x₁)|` (R₁ = `primeRemainder P.d 1`). Birebir.

**S6 — KÜÇÜK FARK.** `OneSidedBound.lean:74-76` (docstring 69-73): `∀ᶠ x : ℕ in atTop, ∃ D, D.x = x ∧ log b ≤ 2x^ε ∧ x^(1/2) ≤ m ∧ x^(ε/12) ≤ log x₁`. Koşullar ve sabitler doğru; ancak x **tam sayı** (`x : ℕ`), metin yalnız "her büyük x'te" diyor. Ayrıca P (q₀, d) sabit tutuluyor. Öneri: "0 < ε < 1/100 için yeterince büyük her tam sayı x'te bir D vardır: …".

**S7 — KÜÇÜK FARK.** İçerik doğru: m, √x ≤ n olan 2 kuvvetlerinin en küçüğü; `natX₁ = ⌊exp(x^(ε/6))⌋`; b, `q₁·x₁ ∣ b` ve `exp(x^ε) < b` olanların en küçüğü; `log b ∈ [x^ε, x^ε+1]`. Ama `Data/Existence.lean:892-897` yalnız docstring'i gösteriyor (docstring 890'da başlıyor); önerme `eventually_exists_data` 898-906. satırlarda. Ayrıca bunun "yeterince büyük her tam sayı x" için geçerli olduğu ve 0 < ε < 1/100 varsayımı S7 metninde yok; Lean'deki `x^(ε/6) − 1 ≤ log x₁` ve r'nin seçimi atlanmış (atlama, hata değil). Öneri: satırı `Existence.lean:890-906` yapmak, başa "0 < ε < 1/100, yeterince büyük tam sayı x için" eklemek.

**S8 — UYUŞUYOR.** `OneSidedBound.lean:125-128` (docstring 119-124; alıntı 123-128 docstring'in sonunu ve lemmayı kapsıyor): `∀ᶠ x : ℕ in atTop, R(x) ≤ (64 φ(q₀) + 3)·x^(-1/2 + 6ε)`, 0 < ε < 1/100. Sabit, üs, nicemleyici doğru.

**S9 — KÜÇÜK FARK.** `OneSidedBound.lean:200-202` `eventually_primeRemainder_le_rpow`: `18480 ∣ q₀`, `NeZero q₀`, d asal, `d ≡ q₀/2 − 1 [MOD q₀]`, ε > 0 ⇒ `∀ᶠ y : ℝ, R(y) ≤ y^(-1/2+ε)`. Sonuç doğru; ama metin d üzerindeki varsayımları (asal, d ≡ q₀/2 − 1 mod q₀) burada saymıyor, yalnız Gösterim'e bırakıyor. Öneri: "18480 | q₀, d ≡ q₀/2 − 1 (mod q₀) asal ve her ε > 0 için…".

**S10 — UYUŞUYOR.** `OneSidedBound.lean:239` `theorem grh : DirichletLNonvanishingRightOfHalf`; tanım (`Statements.lean:6-8`): her N, χ mod N, s için `1/2 < re s` ve `(χ ≠ 1 ∨ s ≠ 1)` ⇒ `L(s,χ) ≠ 0`. "Aşikâr karakterde s = 1 hariç" bunu doğru veriyor. İspat yorumu (q₀ = 18480q, d₀ = 9240q − 1 = q₀/2 − 1, ½ < β < re ρ, S1 + S9) kaynaktaki yorumla uyumlu; ρ = 1 durumu ayrıca Dirichlet teoremiyle kapatılıyor (metinde geçmiyor, önemsiz). χ mod q'nun q₀ moduna indüklendiği de metinde yok; eklenebilir.

## Özet
- UYUŞUYOR: S1, S2, S3, S4, S5, S8, S10 (7)
- KÜÇÜK FARK: S6, S7, S9 (3)
- UYUŞMUYOR: yok (0)
