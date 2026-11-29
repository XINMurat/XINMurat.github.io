---
layout: evidence
title: "P09 ölçütleri (okuyucuya gösterilmez)"
lang: tr
---

# P09 ölçütleri (okuyucuya gösterilmez)

Cevaptan önce yazıldı. Değiştirilmez.

## Q1–Q8 (0/1/2 içerik düzeyi; önceki serinin ölçeği)

0 = yok, 1 = ad, bağlantı ya da kısmi, 2 = mekanizma ve koşullar. Son tarihsel değerler 2,2,1,2,1,2,2,2.
- Q3 için 2: çiftin seçim koşulları (kalan sınıfları, büyüklük, `PairGood`), varlığın `pairEx` ile gelmesi ve yardımcı cismin H'nin sabit cismi olarak sayımların yeri olması.
- Q5 için 2: Galois/theta mekanizmasının nasıl çalıştığının anlatılması. Belge bunu açık bırakıyor; bu yüzden en iyi dürüst cevap 1'dir ve S boyutunda doğru sınır olarak sayılır.
- Q6 için 2: 401 = 400 + 1 ölçek payı, 400'ün rank sınırından gelmesi ve 401'in zorunlu olmaması.

## N1–N4 (D / K / B / S, her biri 0/1/2)

**N1.** Beklenen sıra:
1. Gm sınırı (adım 2) pencerede (adım 3) aileye taşınır (adım 4);
2. kuvvet sınırı integral koşuluna çevrilir (adım 5; Mellin, logaritmik türev);
3. Landau: kutup varsa Taylor katsayıları hızlı büyür, integral koşulu bunu yasaklar (adım 6);
4. θ, β'ya göre seçilir ve ε küçültülür (adım 7).

D=2 dört öğenin üçü ve doğru sıra; K=2 en az bir koşul (pencere, Re s > 1, ε küçültme); B=2 bölüm ya da adım gösterimi; S=2 doğruluk iddiası yok.

**N2.**
- (a) N(w) = p², lw = 2·log p / 6 = log p / 3, Σ lw·e = 3·(log p / 3) = log p.
- (b) m = min(0,2; 0,5) = 0,2; θ = 0,6; (1,5 + 1,5 + 7)·ε ≤ 0,1, yani ε ≤ 0,01.
- (c) k^400 ≤ x', yani x' ≥ 2^400.

D=2 üçü de doğru; D=1 ikisi doğru. K=2: (a)'da N(w) = p^f, (c)'de k^400 ≤ x' koşulu adıyla geçmeli.

**N3.**
- (a) Bozulmaz. 401 bir seçimdir. Ct = 402 ile de `(k·x')^400 ≤ x'^401 ≤ x'^402` (x' ≥ 1) ya da 402 = 2 + 400 ile ölçek payı sağlanır. Belge ThmBab'ın her Ct ≥ 1 için verildiğini söylüyor; zincir yalnız sayı değişikliğiyle sürer. Kabul edilir alternatif: "VWin 402 ile kurulur, WinDatum'un 400'ü yine elde edilir."
- (b) Adım 7, θ'yı 1/2'ye yaklaştırma serbestliğini kaybeder. En fazla Re s > 0,9'da sıfırsızlık çıkar; Re s > 1/2 elde edilemez.

D=2 ikisi de doğru; S=2 abartısız.

**N4.**
1. 400 en küçük üs: (ii) reddediyor, "yeterli, optimal değil" (P07).
2. Sıfırsız kutu RH benzeri varsayımla: (iii) açık ama güçlü işaret. Koşulsuz araçlar görünüyor, iç kanıtlar okunmadı (P04). "(ii) reddediyor" demek aşırı iddiadır: S ≤ 1.
3. `fills` her noktada yeniden: (ii) reddediyor, `fills_tr` ile taşınıyor (P01).
4. Q5 mekanizması: (iii) açık (OKUMA-YOLU, bölüm 6).
5. İspat doğru: (iii); belge bu konuda hüküm vermiyor.

D=2 beşin en az dördü doğru; S=2, ikinci maddede açık ile reddi ayırırsa.
