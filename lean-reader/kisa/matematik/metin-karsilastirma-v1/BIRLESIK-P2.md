---
layout: evidence
title: "BIRLESIK-P2 · bağımsız puanlama (P2)"
lang: tr
---

# BIRLESIK-P2 · bağımsız puanlama (P2)

Ölçüt: matematiksel doğruluk (Lean kaynağıyla kontrol), gerekçe derinliği, özgüllük, dürüstlük. Kazanma 1, eşitlik 0,5.

| Görev | Çift | Kazanan | Gerekçe |
|---|---|---|---|
| G1 | (L,N) | N | İkisi de zinciri doğru kuruyor; N, S4'ün A/B/C teoremlerinden geldiğini ve S9'un biçimini (R(y) ≤ y^(−1/2+ε)) gösterip dayanak bölümlerini belirtiyor, L bu iç yapıyı vermiyor. |
| G1 | (M,N) | N | M adım listesi düzeyinde kalıyor ve S-zincirini (S2/S3/S5/S8/S9 ve seçimler) yazmıyor; N hangi adımın hangisine dayandığını sırayla ve doğru anlatıyor. |
| G2 | (L,N) | N | İkisi de ½'nin m ≥ √x'ten geldiğini ve m ~ x^0,4 ile β = 0,6 çıkacağını doğru söylüyor; N ayrıca "neden daha büyük değil" sorusunu (maliyet, oyuncak örnek) ele alıp belgede olmayanı açıkça ayırıyor. |
| G2 | (M,N) | eşit | İkisi de aynı doğru sonuca (kalan x^(−0,4+6ε), yalnız Re s > 0,6) varıyor, oyuncak örneği ve belgede olmayanı dürüstçe işaretliyor; ayırt edici fark yok. |
| G3 | (L,N) | N | Kaynak (Data/Sizes.lean tablosu: (log b)^100 ≤ x ⇔ ε ≤ 1/100) ikisinin türetmesini de doğruluyor; N bunu belgenin kendi hesabı olarak veriyor ve S9'un her ε için geçerli olduğunu (kısıtın sonucu sınırlamadığını) ekliyor, L yalnız tahmin düzeyinde kalıyor. |
| G3 | (M,N) | N | M "belgede geçmiyor" deyip koşulu yanlış gerekçeyle (β'nın altında kalmak) açıklıyor; kaynak koşulun (log b)^100 ≤ x'ten geldiğini gösteriyor, N bunu doğru türetiyor. |
| G4 | (L,N) | N | İkisi de S4'ü seçiyor; N bunu A/B/C ayrımı, Galois zincirinin yalnız C'de girmesi ve denetlenmemiş zayıf biçimlerle somutlaştırıyor, L'nin gerekçesi "tanımsız semboller" gibi yüzeysel bir noktada kalıyor. |
| G4 | (M,N) | eşit | M Galois zincirini (C) çok özgül ve dürüst biçimde seçiyor, N aynı zinciri S4'ün içinde ele alıp kapsamı daha geniş tutuyor; derinlik ve doğruluk bakımından ayırt edilemiyor. |
| G5 | (L,N) | N | N maddeleri bölüm referanslarıyla ve özgül biçimde (A/B/C gövdeleri, S1 iç ispatları, Data/Sizes, Galois tutarlılığı) sıralıyor; L'nin listesi daha genel ve bazı maddeleri (satır numarası, tanımsız semboller) önem sırasında geride olması gerekirken öne alıyor. |
| G5 | (M,N) | eşit | İkisi de aynı ana boşlukları (ispat doğrulanmadı, gövdeler okunmadı, Sizes, Galois) benzer sırayla ve dürüstçe listeliyor; fark önemsiz. |

## Toplamlar

- (L,N): N 5, L 0.
- (M,N): N 3,5, M 1,5.
- Genel: **N 8,5 · L 0 · M 1,5** (toplam 10 karşılaştırma).
