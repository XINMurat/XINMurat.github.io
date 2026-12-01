---
layout: evidence
title: "Öğe kapsamı · matematik metni (sürüm 2) ↔ Lean önermeleri S1–S10"
lang: tr
---

# Öğe kapsamı · matematik metni (sürüm 2) ↔ Lean önermeleri S1–S10

2026-12-01. [Öğeler](OGELER.html) · [Eşleştirme](ESLESTIRME.html)

Yöntem: çeviriyi görmeyen bir model on Lean önermesini 130 öğeye ayırdı (bağlı değişken [B], varsayım [V], nicemleyici/filtre [N],
sonuç [S], sabit/üs [C]; her biri dosya:satır ile). Ayrı bir model her öğeyi matematik metninde aradı: korunmuş (K), kısmen (Ks),
yok (Y), teknik (T, kapsam dışı).

**Kapsam (T hariç 129 öğe):** K 95 (%74) · Ks 28 (%22) · Y 6 (%5). Ağırlıklı (K = 1, Ks = ½): **%84**. En az kısmen korunan: %95.

| Öğe türü | K | Ks | Y | Ağırlıklı |
|---|---|---|---|---|
| Sabitler, üsler [C] | 34 | 1 | 2 | %93 |
| Sonuçlar [S] | 26 | 4 | 1 | %90 |
| Varsayımlar [V] | 22 | 2 | 3 | %85 |
| Nicemleyiciler [N] | 7 | 4 | 0 | %82 |
| Bağlı değişkenler [B] | 6 | 17 | 0 | %63 |

**En zayıf tür bağlı değişkenler:** 23'ün 17'si "kısmen": değişken var ama türü (ℕ, ℝ, Primes, DirichletCharacter) yazılmamış.
Geri kontroldeki "x tam sayı mı" farkının sayısal karşılığı bu.

**Kayıp altı öğe:** beşi S7'de (0 < ε < 1/100 varsayımı ve 1/100 sabiti S7'de tekrarlanmıyor, S6'ya bırakılmış; x^(ε/6) − 1 ≤ log x₁
alt sınırı ve sabiti yok), biri S10'da (N ≠ 0 varsayımı). Hiçbiri zinciri değiştirmiyor ama S7 tek başına okunursa eksik.

**Önerme bazında:** en sadık S2 (ölçek koşulları, 18/20 K) ve S6; en gevşek S4 (5 öğenin 3'ü kısmen: `rem`, f, a metinde
tanımlanmıyor) ve S7.

**Sınırlar:** öğe çıkarımı ve eşleştirme ayrı model oturumları ama aynı model ailesi; insan denetimi yok. "Kısmen" sınırı yargıya
dayanıyor. Ölçü önermeler içindir; ispat gövdelerinin çevrilebilirliğini ölçmez.

**Düzeltme önerisi (sürüm 3 için):** Gösterim'e değişken türleri tablosu; S7'ye ε aralığı ve log x₁ alt sınırı; S10'a N ≠ 0;
S4'te rem, f, a'nın tanımı. Bunlarla beklenen ağırlıklı kapsam %95'in üstü.

## Sürüm 3 sonrası (aynı 130 öğe, yeni eşleştirme oturumu)

[Eşleştirme v3](ESLESTIRME-v3.html) · karşılaştırma için [sürüm 2](MATEMATIK-METNI-v2.html)

| | K | Ks | Y | Ağırlıklı |
|---|---|---|---|---|
| Sürüm 2 | 95 | 28 | 6 | %84 |
| **Sürüm 3** | **120** | **9** | **0** | **%97** |

- Kayıp öğe kalmadı. Bağlı değişkenler %63'ten yukarı çıktı; türler tablosu işe yaradı.
- Kalan dokuz "kısmen"in sekizi aynı tür: örtük parametreler P = (q₀, d) ve D her önermede ayrıca nicelenmiyor, yalnız Gösterim'de
  tanımlı. Bu bir yazım tercihi (matematik metinlerinde olağan); dokuzuncusu S4'ün ölçek koşullarını S2'ye havale etmesi.
- Uyarı: v2 ve v3 eşleştirmelerini farklı oturumlar yaptı; artışın küçük bir kısmı oturum farkı olabilir. Sürüm 3, önceki tahmin
  turlarının okuduğu metin değildir (onlar sürüm 2'yi okudu; hash'leri ona bağlı).
