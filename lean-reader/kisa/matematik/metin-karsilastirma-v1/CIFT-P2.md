---
layout: evidence
title: "Çift puanlaması P2"
lang: tr
---

# Çift puanlaması P2

Sıra: (L,K), (M,K), (M,L). Kazanma 1, eşitlik 0,5.

| Görev | Çift | Kazanan | Gerekçe |
|---|---|---|---|
| G1 | (L,K) | L | L, S1'den S10'a ileri yönde tam zinciri verir (d₀ = q₀/2−1, q₀ = 18480·q seçimi dahil); K geriye doğru okur ve bu seçimi zincire katmaz. |
| G1 | (M,K) | M | M, ana eşitsizliğin nereden geldiğini (Teorem A, B, C ve sadeleşen ana terim) gösterip kalan sınır, ölçüt ve sonuç basamaklarına bağlar; K ana eşitsizliği kara kutu bırakır. |
| G1 | (M,L) | eşit | M daha derine iner (A, B, C), L son basamakları daha ayrıntılı verir; ikisi de okunmayan geçişleri ayırıyor. |
| G2 | (L,K) | K | K, m_sq_mem_Icc ile 2'nin kuvveti seçimini kullanıp 64φ(q₀) sabitini ve −1/2+6ε üssünü açıklar; L aynı mekanizmayı daha genel anlatır. |
| G2 | (M,K) | M | M, alt sınır m ≥ √x'in yanında maliyet m²/x kazanç m dengesiyle üst sınırı da açıklar ve bunu "belgede yok" diye işaretler. |
| G2 | (M,L) | M | Aynı nedenle: M, m'nin neden ne daha küçük ne daha büyük olduğuna dair ek bir gerekçe getirir; L yalnız alt sınır yönünü anlatır. |
| G3 | (L,K) | K | K, koşulu doğru yönde türetir: (log b)^100 ≤ x ile x^ε ≤ log b birlikte 100ε ≤ 1 verir; L yönü yanlış olan log b ≤ 2x^ε'a ve "≈"a yaslanır. |
| G3 | (M,K) | K | K, koşulu belgeden türetip eksikleri sayar; M "belgede yok" deyip yalnız genel bir tahmin sunar (kaynakta türetim var). |
| G3 | (M,L) | L | L, doğru bağlantıyı (log b)^100 ≤ x üzerinden bulur; M bulamaz. |
| G4 | (L,K) | eşit | İkisi de star_inequality / S4'ü seçer; gerekçe "tanım ve ispat belgede yok" düzeyinde kalır, ikisi de ikinci aday sayar. |
| G4 | (M,K) | M | M, seçimini belgedeki somut kanıta (zayıf biçimlerin denetlenmemesi, iki sürüm arası değişim, bağımsızlık eksikliği) dayandırır; K'nın gerekçesi yalnız ispat gövdesinin görünmemesi. |
| G4 | (M,L) | M | Aynı nedenle: M'nin gerekçesi belge kaynaklı ve özgüldür; L kendi sıralamasının yargı olduğunu dürüstçe söylese de gerekçesi genel. |
| G5 | (L,K) | L | L, çevirinin Lean'e sadakatini ve dayanak notunu ayrı madde yapar; K'nın 4. maddesi birbirinden farklı eksikleri tek maddede toplar. |
| G5 | (M,K) | M | M, derleme ve çekirdek denetiminin yapılmaması, okunmayan gövdeler ve literatür tutarlılığı gibi daha önemli ve ayrı maddeleri sıralar. |
| G5 | (M,L) | eşit | İkisi de önem sırasıyla, belgeden gelen ayrı ve dürüst maddeler verir; fark gerçek değil. |

## Toplamlar

- K: 3,5 (G2 (L,K), G3 (L,K), G3 (M,K) kazanıldı; G4 (L,K) eşit)
- L: 4,5 (G1 (L,K), G3 (M,L), G5 (L,K) kazanıldı; G1 (M,L), G4 (L,K), G5 (M,L) eşit)
- M: 7 (G1 (M,K), G2 (M,K), G2 (M,L), G4 (M,K), G4 (M,L), G5 (M,K) kazanıldı; G1 (M,L), G5 (M,L) eşit)

Kontrol: 3,5 + 4,5 + 7 = 15.

## Kaynakta kontrol edilenler

- `New/Reduction/OneSidedBound.lean`: `eventually_primeRemainder_natCast_le` (üs −1/2+6ε, sabit 64φ(q₀)+3), `Data.primeRemainder_le` (φ log⁶b/m + |R(x₁)| + log b·|R₁(x₁)|), `eventually_exists_data_scales`, `eventually_primeRemainder_le_rpow` (7δ ≤ ε yeniden ölçekleme, ⌊y⌋ ile 26/y payı) ve `grh` (β ∈ (1/2, re ρ), d₀ = 9240q−1, d₀ ile 18480q'nun aralarında asal olması). Zincir cevaplardaki gibi.
- `New/Reduction/Zeros/Criterion.lean`: ölçüt q₀ için 8 ∣ q₀, d₀ % 8 = 7, β > 1/2 ve re ρ > β koşullarını istiyor.
- `New/Reduction/Data/Existence.lean` (satır 894–900): ε < 1/100 için x₁ = ⌊exp(x^(ε/6))⌋, b = exp(x^ε)'u aşan q₁x₁'in en küçük katı, m = √x'ten büyük en küçük 2 kuvveti, x^ε ≤ log b ≤ x^ε+1.
- `New/Reduction/Data/Sizes.lean`: (log b)^100 ≤ x ve m ∈ [√x, 2√x] tablosu. Bunlardan ε < 1/100 çıkarımı doğrulandı (alt sınır x^ε ≤ log b gerekir, üst sınır değil).
- M'nin Teorem A, B, C ve Galois/Sha iddialarının iç ispatlarını denetlemedim; `New/Derivatives`, `New/Spanning` dizinlerinin varlığını gördüm, içeriklerini okumadım. M'nin G4 tercihi bu yüzden belge içi tutarlılığa göre puanlandı.
