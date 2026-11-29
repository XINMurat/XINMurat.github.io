---
layout: evidence
title: "Karşılaştırma: uzun sürümün açık soruları ↔ kısa sürüm okuma turu 1"
lang: tr
---

# Karşılaştırma: uzun sürümün açık soruları ↔ kısa sürüm okuma turu 1

Uzun yol: P01–P10 sonrası durum (Q5 açık; `riemann-lean/rontgen-out/okuyucu-simulasyonu/yol-plani/OKUMA-YOLU.md`).
Kısa yol: `grh-lean/rontgen-out/okuma/TUR-1.md` (516 satır okundu).

| Soru | Uzun sürümde | Kısa sürüm, tur 1 |
|---|---|---|
| Beş teorem neye dayanıyor? | Tek ara ifade `EveryCharacter` | Tek ara ifade `New.grh` (yarı düzlem formu) |
| Sınır nasıl elde ediliyor? | Okuma zinciri `Main.lean`'den `everyCharacter_of_row`'a ve aile kurulumuna iniyordu; ana eşitsizlik tek bir yerde bulunmadı | Tek teorem: `star_inequality`, m·rem ≤ f·a·log⁵ b; A, B, C girdileri dosya başlığında adıyla |
| Ana terim | — | `mainAmount`, iki sınırda sadeleşiyor, hiç hesaplanmıyor (Rubinstein özeti Adım 9 ile aynı) |
| Galois/theta tarafı (Q5) | Tek büyük boşluk: nerede, neye katkı verdiği okunamadı | Yalnız C'ye, bükmelerin seçimi üzerinden giriyor (`FitTwistsExist`, Selmer argümanı); A ve B kullanmıyor (kısmen kontrol edildi) |
| Literatürden ispatsız alınanlar | Uzun okumada "literatür" teoremlerinin içeride ispatlı terimler döndürdüğü görüldü | Henüz bakılmadı (tur 2) |
| Okunan satır | ~1.200 (kodun %0,007'si) | 516 (kodun %0,11'i) |

## Ne söylüyor, ne söylemiyor

- Kısa sürümde Q5'in **yeri** tek turda bulundu: C teoremi → bükme seçimi → Selmer grupları. Uzun sürümde altı tur
  ve on adımlık planla bulunamamıştı. Fark büyük ölçüde kaynağın kendi belgelemesinden geliyor; aracın ya da
  okuyucunun daha iyi olmasından değil.
- Q5'in **içeriği** (Galois tarafı neyi, nasıl sağlıyor) hâlâ açık; tur 1 yalnız giriş noktasını gösterdi.
- İki yolun okuma ölçüleri doğrudan karşılaştırılamaz: kısa sürümde okuyucu simülasyonu henüz çalışmadı.
  Karşılaştırılabilir bir sayı için aynı sekiz soruyla (Q1–Q8) ve aynı puanlamayla ayrı bir tur gerekir.
