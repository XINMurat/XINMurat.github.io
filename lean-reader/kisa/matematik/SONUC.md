---
layout: evidence
title: "Pilot: Lean'den matematik metnine, sonra test (kısa sürüm)"
lang: tr
---

# Pilot: Lean'den matematik metnine, sonra test (kısa sürüm)

2026-12-01. [Matematik metni](MATEMATIK-METNI.html) · [Geri kontrol](GERI-KONTROL.html) · Testler *(yayımlanmadı)* · [Test çıktısı](TESTLER-CIKTI.html)

## Ne yapıldı
1. Ana zincirin on önermesi (S1–S10) LaTeX ve Türkçe ile matematik notasyonuna çevrildi; her biri dosya:satır taşıyor.
2. Çeviriyi görmemiş ayrı bir model her önermeyi Lean kaynağıyla karşılaştırdı: **7 uyuşuyor, 3 küçük fark, 0 uyuşmuyor**.
   Farklar: S6 ve S7'de x'in tam sayı olduğu ve satır aralığı, S9'da d üzerindeki varsayımlar. Üçü de düzeltildi (sürüm 2).
3. Bir Python betiği ölçek koşullarını ve sınır zincirini logaritma ölçeğinde sayısal olarak denedi ve parametreleri değiştirdi.

## Bulgular: üç "neden" kaynaktan hesapla cevaplandı
- **ε < 1/100 neden?** (log b)^100 ≤ x koşulu, log b ≈ x^ε ile x^(100ε) ≤ x demek. ε = 0,011'de koşul bozuluyor.
- **x₁ = exp(x^(ε/6)) neden?** (log x₁)^6 ≤ log b koşulu bu seçimle tam sınırda: (x^(ε/6))^6 = x^ε. ε/5 ile bozuluyor.
- **64 sabiti nereden?** log b ≤ 2x^ε ⇒ log⁶ b ≤ 64·x^(6ε). S8'deki 64 φ(q₀) ile aynı.
- **½:** m ≥ x^0,4 ile en fazla Re s > 0,6. m ≥ √x tam ½ veriyor. m ≥ x^0,6 ise β < ½ olurdu; S1 bunu kabul etmiyor
  ve böyle bir sınır kritik doğrudaki sıfırlarla çelişirdi [Y: bu son kısım yorum, kaynakta yazmıyor]. Bu yoruma göre ½
  iki yandan sıkışık; m'nin üst sınırının neden ölçek tablosunda durduğu da buradan anlaşılabilir.
- S2'nin dört koşulu, S7 seçimleriyle log x ≳ 3·10⁴ (ε = 0,005) sonrası birlikte sağlanıyor: "yeterince büyük x" gerçekten çok büyük.

## Neyi göstermez
- Çeviri bir model işi; geri kontrol de bir model. Eşdeğerlik ispatlanmadı; Lean derlenmedi.
- Sayısal testler yalnız ölçeklerin ve üslerin tutarlılığını sınıyor; "+3" terimini (asal sayı teoremi) ve ana eşitsizliği sınamıyor.
- Kâğıt mutasyonu "hesap gösterdi" düzeyindedir, "makine gösterdi" değil.

## Sonuç
Fikir çalışıyor: matematik metni, derleme olmadan sayısal ve karşı-olgusal test edilebiliyor; seçim türündeki "neden"ler buradan
cevaplanabiliyor. Sıradaki doğal adım: bu metinden, cevabı metinde yazmayan tahmin görevleri üretmek ve okuyucuyu bunlarla sınamak.

**Sonra (2026-12-01):** tahmin görevleri yapıldı (`tahmin-v1/`, `tahmin-v2/`), açık uçlu tur (`acik-uclu-v1/`), metin karşılaştırması, öğe kapsamı ve ispat gövdesi çevirileri (`ispatlar/`); ana eşitsizliğin ispatı da orada çevrildi ve denetlendi. Bu kayıt o tarihteki durumu gösterir.
