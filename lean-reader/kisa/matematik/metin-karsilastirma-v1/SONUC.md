---
layout: evidence
title: "Metin karşılaştırması v1 · sonuç"
lang: tr
---

# Metin karşılaştırması v1 · sonuç

2026-12-01. [Protokol](PROTOKOL.html) · [Görevler](GOREVLER.html) · [P1](CIFT-P1.html) · [P2](CIFT-P2.html) · [Eşleme](ESLEME.html)

Aynı okuyucu modeli (sonnet), üç metin sürümü, beş görev; iki kör puanlayıcı (opus, sonnet) ters sıralarla, metinleri görmeden.
Eşleme puanlamadan sonra açıldı: K = ham Lean önermeleri, L = matematik metni, M = kısa rehber.

| Sürüm | P1 (opus) | P2 (sonnet) |
|---|---|---|
| K · ham Lean | 7 | 3,5 |
| L · matematik metni | 6 | 4,5 |
| M · rehber | 2 | 7 |

**Uyum düşük: 15 kararın 6'sında aynı kazanan.** Okuyucu-modeli karşılaştırmasındaki 14/15'in tersine, burada iki puanlayıcı farklı
şeyleri ödüllendirdi: P1 hesap ve somut türetmeyi (64φ sabiti, ε < 1/100), P2 kavramsal derinliği ve sınır bilgisini (A/B/C
teoremleri, m'nin iki yönlü dengesi, denetlenmemiş zayıf biçimler).

**İki puanlayıcının uyuştuğu yerler, yani güvenilir kısım:**
- **G3 (ε < 1/100 neden):** rehberle okuyan kaybediyor; rehberde ölçek koşulları yok. Matematik metni ve ham Lean bunu taşıyor.
- **G4 (en zayıf halka):** rehberle okuyan kazanıyor; zayıf Galois biçimleri ve denetim eksikliği bilgisi yalnız rehberde.
- **G1:** matematik metni ham Lean'den iyi (zincir ileri yönde, seçimler dahil).

**Okuma:** tek bir "en iyi metin" yok; sürümler farklı türde bilgi taşıyor. Matematik metni ve ham Lean hesap sorularında, rehber
bağlam ve sınır sorularında güçlü. Ham Lean ile matematik metni arasındaki fark küçük: bir model okuyucu için çeviri az şey katıyor;
bir insan okuyucu için bu sonuç geçerli olmayabilir (ölçülmedi). P2, L'nin G3 cevabında bir yön hatası (log b ≤ …) buldu; P1 bunu görmedi.

**Sınırlar:** tek okuyucu koşumu; puanlayıcı uyumu düşük, bu yüzden toplamlar tek başına yorumlanamaz. Atıf biçimi sürümü ele vermiş
olabilir. Görevleri metinlerin yazarı yazdı. İnsan okuyucu yok.

**Öneri:** rehber ile matematik metnini birleştiren tek bir belge (rehberin bağlamı + S1–S10 ve ölçek koşulları) bir sonraki aday.

## Ek: birleşik belge (rehber + matematik metni)

[Protokol 2](PROTOKOL-2.html) · [P1](BIRLESIK-P1.html) · [P2](BIRLESIK-P2.html) · [Eşleme 2](ESLEME-2.html). Aynı okuyucu modeli ve görevler;
N'nin cevapları L (matematik metni) ve M (rehber) ile çiftler hâlinde, 10 karar, iki kör puanlayıcı ters sıralarla.

| | P1 (opus) | P2 (sonnet) |
|---|---|---|
| N · birleşik | 8 | 8,5 |
| L · matematik metni | 0,5 | 0 |
| M · rehber | 1,5 | 1,5 |

- **Birleşik belge matematik metnine hiç kaybetmedi** (10 kararın 9,5'i N; bir eşitlik). Rehbere karşı 5 kararın 3,5–4'ünü aldı;
  tek kaybı P1'de G4'te (zayıf halka), P2 bunu eşit saydı.
- **Uyum:** 10 kararın 6'sında aynı karar; kalan 4'ünde biri "N" ya da "M", öteki "eşit" dedi. **Hiçbir kararda iki puanlayıcı zıt
  kazanan seçmedi.** İlk metin karşılaştırmasındaki düşük uyumun (6/15, zıt kararlarla) aksine sonuç iki puanlayıcıda da aynı yönde.
- **Okuma:** iki sürümün güçlü yanları birleşti: G3'te (ε < 1/100) rehberin eksiği kapandı, G4'te rehberin bağlamı korundu. Belge
  %50 uzadı ama okuyucu bunun bedelini ödemedi.
- **Sınırlar:** tek okuyucu koşumu; görevleri ve birleşik belgeyi aynı yazar yazdı; görevler birleşik belgenin kapsadığı konulardan
  seçilmişti (G3 ve G4 tam da iki sürümün eksiklerini hedefliyordu). İnsan okuyucu yok.
