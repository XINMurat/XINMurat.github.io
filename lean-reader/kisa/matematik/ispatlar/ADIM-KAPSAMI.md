---
layout: evidence
title: "Adım kapsamı: LEAN-ADIMLARI.md × ISPAT-METNI.md"
lang: tr
---

# Adım kapsamı: LEAN-ADIMLARI.md × ISPAT-METNI.md

Durumlar: **K** karşılığı var ve doğru · **Ks** var ama eksik/gevşek · **Y** yok · **H** var ama yanlış.
Adım kimlikleri LEAN-ADIMLARI.md'dekilerdir; "çeviri" sütunu ISPAT-METNI.md'deki adım numarasıdır.
Not: Çeviri 157–236 aralığında "iki yardımcı lemma" görüyor ve ana teoremi "P9c" diye adlandırıyor; aradaki üçüncü yardımcı lemma `dvd_two_mul_succ_and_not_dvd_succ` (:185–195) çeviride yalnızca P9c.1'de adıyla anılıyor, ispatı yok.

## P5 (:33–67)
| Adım | Satır | Çeviri | Durum | Not |
|---|---|---|---|---|
| P5.1 | 38 | 1 | K | |
| P5.2 | 39 | 2 | K | |
| P5.3 | 40 | 3 | K | |
| P5.4 | 41–43 | 4 | K | |
| P5.5 | 44–46 | 5 | K | |
| P5.6 | 47–48 | 6 | K | |
| P5.7 | 49 | 7 | K | |
| P5.8 | 50–51 | 8 | K | |
| P5.9 | 52–56 | 9 | K | |
| P5.10 | 57–60 | 10 | K | grw alt adımları doğru çözülmüş |
| P5.11 | 61–65 | 11 | K | |
| P5.12 | 66–67 | 12 | K | |

## P8 (:125–155)
| Adım | Satır | Çeviri | Durum | Not |
|---|---|---|---|---|
| P8.1 | 131–133 | 1 | K | filtreden çıkan dört bileşen "Fikir"de ayrıca sayılmış |
| P8.2 | 134 | 2 | K | |
| P8.3 | 135 | 3 | K | |
| P8.4 | 136–137 | 4 | K | |
| P8.5 | 138 | 5 | K | |
| P8.6 | 139–140 | 6 | K | |
| P8.7 | 141–143 | 7 | K | |
| P8.8 | 144–146 | 8 | K | |
| P8.9 | 147 | 9 | K | |
| P8.10 | 148–149 | 10 | K | |
| P8.11 | 150–152 | 11 | K | |
| P8.12 | 153–155 | 12 | K | 64 + 1 + 2 dökümü doğru |

## P9a floor lemması (:159–167)
| Adım | Satır | Çeviri | Durum | Not |
|---|---|---|---|---|
| P9a.1 | 161 | 1 | K | |
| P9a.2 | 162 | 2 | K | |
| P9a.3 | 163 | 3 | K | |
| P9a.4 | 164–165 | 4 | K | |
| P9a.5 | 166 | 5 | K | |
| P9a.6 | 167 | 6 | K | |

## P9b rpow lemması (:170–181)
| Adım | Satır | Çeviri | Durum | Not |
|---|---|---|---|---|
| P9b.1 | 172 | 1 | K | |
| P9b.2 | 173 | 2 | K | |
| P9b.3 | 174 | 3 | K | |
| P9b.4 | 175 | 4 | K | |
| P9b.5 | 176–178 | 5 | K | |
| P9b.6 | 179–181 | 6 | K | |

## P9c dvd lemması (:185–195) — çeviride yok
| Adım | Satır | Çeviri | Durum | Not |
|---|---|---|---|---|
| P9c.1 | 187 | — | Y | q₀ = 2q ayrıştırması |
| P9c.2 | 188 | — | Y | |
| P9c.3 | 189–191 | — | Y | (d+1 : ZMod 2q) = q |
| P9c.4 | 192 | — | Y | |
| P9c.5 | 193 | — | Y | |
| P9c.6 | 194–195 | — | Y | |

## P9 ana teorem (:200–235)
| Adım | Satır | Çeviri | Durum | Not |
|---|---|---|---|---|
| P9.1 | 203–208 | 1 | K | dvd lemmasını yalnızca adıyla kullanıyor |
| P9.2 | 210–213 | 2 | K | |
| P9.3 | 214 | 3 | K | |
| P9.4 | 215 | 4 | K | |
| P9.5 | 216 | 5 | K | |
| P9.6 | 217 | 6 | K | |
| P9.7 | 218–219 | 7 | K | |
| P9.8 | 220–221 | 8 | K | |
| P9.9 | 222 | 9 | K | |
| P9.10 | 223 | 10 | K | |
| P9.11 | 224 | 11 | K | |
| P9.12 | 225–227 | 12 | K | |
| P9.13 | 228 | 13 | K | |
| P9.14 | 229–231 | 14 | K | |
| P9.15 | 232 | 15 | K | |
| P9.16 | 233 | 16 | K | |
| P9.17 | 234 | 17 | K | |
| P9.18 | 235 | 18 | K | |

## İspat × durum
| İspat | K | Ks | Y | H | Toplam |
|---|---|---|---|---|---|
| P5 | 12 | 0 | 0 | 0 | 12 |
| P8 | 12 | 0 | 0 | 0 | 12 |
| P9a | 6 | 0 | 0 | 0 | 6 |
| P9b | 6 | 0 | 0 | 0 | 6 |
| P9c (dvd) | 0 | 0 | 6 | 0 | 6 |
| P9 ana | 18 | 0 | 0 | 0 | 18 |
| **Toplam** | **54** | **0** | **6** | **0** | **60** |

## [tahmin] değerlendirmesi
| Çeviri adımı | Lean adımı | Tahmin | Değerlendirme |
|---|---|---|---|
| P5 10 | P5.10 | grw: h_main, R≤\|R\|, −(A/B)R₁ = (A/B)(−R₁) ≤ (A/B)\|R₁\| | uyuşuyor |
| P5 12 | P5.12 | A/B ≤ L uygulanır, L·L⁵ = L⁶ | uyuşuyor |
| P8 6 | P8.6 | −2 ≤ −1/2+6ε | uyuşuyor |
| P8 7 | P8.7 | ε−2 ≤ −1/2+6ε | uyuşuyor |
| P8 11 | P8.11 | iki kalan sınırı, L ≤ 2x^ε, m ≥ x^½ | uyuşuyor |
| P8 12 | P8.12 | 2⁶=64, h_main; linarith h_inv + 2·h_mul | uyuşuyor |
| P9a 3 | P9a.3 | ⌊y⌋ > y−1 ≥ 1 | uyuşuyor |
| P9a 5 | P9a.5 | gcongr hedefleri y−⌊y⌋ ≤ 1, y/2 ≤ ⌊y⌋ | uyuşuyor |
| P9b 2 | P9b.2 | ⌊y⌋ > y−1, y ≥ 2 | uyuşuyor |
| P9b 5 | P9b.5 | 2^(−1) ≤ 2^t; 1 ≤ 2 ve −1 ≤ t | uyuşuyor (exact one_le_two ile birebir) |
| P9c 2 | P9.2 | δ = min(1/200, ε/7), positivity, linarith | uyuşuyor |
| P9c 5 | P9.5 | −1 ≤ t, δ>0'dan | uyuşuyor |
| P9c 6 | P9.6 | t ≤ 0, 6δ < 1/2 | uyuşuyor |
| P9c 14 | P9.14 | y^(−1) ≤ y^t yan hedefi | kısmen (hedef doğru; kapanış mekanizması kaynaktan anlaşılamıyor) |
| P9c 16 | P9.16 | gcongr: 2C+26 ≤ y^δ, y^t ≥ 0 | uyuşuyor |
| P9c 18 | P9.18 | δ+t = −1/2+7δ ≤ −1/2+ε | uyuşuyor |

Özet: 16 tahminden 15 uyuşuyor, 1 kısmen, uyuşmayan yok.
