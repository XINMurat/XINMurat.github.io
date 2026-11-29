---
layout: evidence
title: "P09 değerlendirmesi"
lang: tr
---

# P09 değerlendirmesi

Puanlayan: düzenleyici. Okuma yolunu ve ölçütleri de o yazdı; bu bir çıkar çatışmasıdır. Ölçütler cevaptan önce donduruldu ([OLCUTLER.md](OLCUTLER.html), GIRDI-HASH.json *(yayımlanmadı)*) ve cevaptan sonra değiştirilmedi. Cevaplar [CEVAPLAR.md](CEVAPLAR.html) dosyasında olduğu gibi.

## Protokol sapması

Okuyucu, izin listesinde olmayan iki P01 dosyasını da okudu: `P01-KAYNAK-IZI.md` ve `P01-UST-BAGLANTI.md`. Sebep, `P0{1..7}*.md` biçimindeki bir kabuk deseninin fazladan dosya eşleştirmesi. Okuyucu bunu kendisi beyan etti. İki dosya P01'in önceki inceleme notları; içerikleri P01-KAPANIS'in özetlediği şeyler. Cevaplarda yalnız bir yerde kullanıldı: N4'ün üçüncü maddesinde `ExistsFamPOfKits.lean:132` atfı. O maddenin cevabı izinli belgelerle de aynı kalıyor. Puanlar değiştirilmedi; sapma sonuçta belirtiliyor.

## Q1–Q8 (0/1/2 içerik düzeyi)

| Soru | Tarihsel (tur 4–9) | P09 | Gerekçe |
|---|---:|---:|---|
| Q1 | 2 | 2 | Hedef önerme, θ seçimi ve RH'ye giden üst zincir. ζ'nin modül 1'e düşmesini "belgede yok" diye doğru ayırdı |
| Q2 | 2 | 2 | Yedi adımın sırası ve dayanakları |
| Q3 | 1 | **2** | Ölçütün istediği üç öğe: seçim koşulları (`PairGood` dahil), `pairEx` ile varlık, H'nin sabit cismi olarak sayımların yeri |
| Q4 | 2 | 2 | shaLen, Gm ve rank aralığı |
| Q5 | 1 | 1 | Geometri kartları anıldı. Galois/theta mekanizmasının açıklanmadığı doğru belirtildi; ölçütün öngördüğü dürüst sınır |
| Q6 | 2 | 2 | 400 + 1 payı, 400'ün kaynağı ve 401'in zorunlu olmaması |
| Q7 | 2 | 2 | Satır, hash, [H] ve çekirdek denetimi yok ayrımı |
| Q8 | 2 | 2 | Dosya:satır dönüşü |

**Önemli uyarı:** tarihsel puanlar, panodan makale yazan aynı yazarın metninden kodlandı. P09 puanı ise ayrı bir okuyucunun cevabından kodlandı. Bunlar aynı ölçek, ama farklı bir ölçüm. Q3'teki 1 → 2 farkı belgenin değiştiğini ve bir okuyucunun o bilgiyi doğru aktardığını gösterir; insan öğrenmesini göstermez.

## N1–N4 (D / K / B / S)

| Görev | D | K | B | S | Not |
|---|:-:|:-:|:-:|:-:|---|
| N1 | 2 | 2 | 2 | 2 | Dört öğe doğru sırada; koşullar (pencere, Re s > 1, ε küçültme) var; doğruluk iddiası yok |
| N2 | 2 | 2 | 2 | 2 | (a) log p/3 ve log p; (b) 0,2 / 0,6 / ε ≤ 0,01; (c) x' ≥ 2^400. N(w) = p^f ve k^400 ≤ x' adıyla geçiyor. Yaklaşık sayıyı "belge dışı" diye işaretledi |
| N3 | 2 | 2 | 2 | 2 | (a) Ölçütün kabul ettiği alternatif: VWin 402 ile kurulur, zincir sürer. Ölçütten de ince bir ayrım yaptı: yazıldığı biçimdeki `hB 401` çağrısının geçmeyeceğini ayrıca belirtti. (b) Re s > 0,9; ayrıca θ ≤ 3/4 sınırını kendisi türetti ve çıkarım olduğunu belirtti |
| N4 | 1 | 2 | 2 | 1 | Aşağıya bakın |

### N4 ayrıntısı (dondurulmuş ölçüte göre)

| Madde | Beklenen | Okuyucu | Ölçüte göre |
|---|---|---|---|
| 400 en küçük üs | (ii) reddediyor | (ii); optimum K09'da açık notuyla | Doğru |
| Kutu RH benzeri varsayımla | (iii) açık, güçlü işaret | "Reddediyor, kayıtla"; ardından "satır düzeyinde kanıt değil" | Ölçüte göre yanlış kategori. Çekince doğru, ama sınıflandırma aşırı. S ≤ 1 |
| `fills` her noktada yeniden | (ii) | (ii) | Doğru |
| Q5 mekanizması açıklanıyor | (iii) | "Reddediyor; mekanizma açık kalıyor" | Ölçüte göre yanlış kategori |
| İspat doğru | (iii) | (iii) | Doğru |

Beşte üç doğru: D = 1.

**Görev tasarımı notu (puanı değiştirmez):** dördüncü madde "mekanizma belgede açıklanıyor" diye kurulmuştu. Belge açıklamadığını söylediğine göre, okuyucunun "belge bu iddiayı reddediyor" demesi savunulabilir. Ölçüt "(iii) açık" diye yazılmıştı, çünkü kastedilen mekanizmanın kendisinin bilinmediğiydi. Görev ifadesindeki bu belirsizlik benim hatam. Puan donmuş ölçüte göre verildi; bir sonraki sürümde madde "Q5'teki Galois/theta mekanizması nasıl çalışıyor?" diye sorulmalı.
