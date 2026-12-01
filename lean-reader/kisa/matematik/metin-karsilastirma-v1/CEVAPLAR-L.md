---
layout: evidence
title: "Cevaplar"
lang: tr
---

# Cevaplar

**G1.** Zincir, belgenin son satırındaki "Zincir" bölümünde verilmiş. Önce S6/S7 veriyi kurar: m, √x'ten büyük ya da eşit en küçük 2 kuvveti; x₁ = ⌊exp(x^{ε/6})⌋; b, exp(x^ε)'u aşan, q₁x₁'in en küçük katı. Bu seçim S2 (ölçek koşulları) ve S3'ü (√x ≤ m ≤ 2√x) sağlar. Ardından S4 (m·rem ≤ f·a·log⁵b) gelir, ondan S5 çıkar: R(x) ≤ φ(q₀)log⁶b/m + |R(x₁)| + log b·|R₁(x₁)|. S5'te log b ≈ x^ε (S7) ve m ≥ √x (S3) kullanılınca S8 çıkar: R(x) ≤ (64φ(q₀)+3)x^{−1/2+6ε}. Tam sayılardan gerçel y'lere geçiş S9'u verir. S9, S1'in "R ≤ x^{β−1}" koşuluna girdi olur (β > ½). S10'da q₀ = 18480·q, d₀ = q₀/2−1 alınıp S1, S9'la uygulanır; sonuç: Re s > ½ için L(s,χ) ≠ 0. Belgede yok: S4→S5 ve S5→S8 geçişlerinin ayrıntısı (|R(x₁)| ve |R₁(x₁)| terimlerinin nasıl emildiği) ile S8→S9 geçişi. Belge bunları yalnız adım olarak veriyor.

**G2.** Belgeye göre ½, S3'ten geliyor: m ≥ √x. S5'in baskın terimi φ(q₀)log⁶b/m, yani 1/m ile orantılı. log b ≈ x^ε (S7) olduğundan bu terim x^{6ε}/√x mertebesinde kalır; S8'deki x^{−1/2+6ε} budur. Belgede yok: m'nin neden tam √x seçildiği. Belge yalnızca "x ≤ m² ≤ 4x" aralığını veriyor; bunun hangi adımda gerektiği (S2, S4 ya da başka bir yerde) belirtilmiyor. Tahmin: m ~ x^{0,4} olsaydı S5'in birinci terimi x^{−0,4+6ε} olurdu ve S8, S9 yalnızca −0,4 üssünü verirdi. S1'de β−1 = −0,4 yani β = 0,6 çıkar; sonuç da Re s > 0,6'ya zayıflardı, ½'ye inilemezdi. Bu bir çıkarım. m'nin küçülmesinin S3 ya da S4'ü bozup bozmayacağı belgeden anlaşılmıyor.

**G3.** Belge ε < 1/100'ü açıklamıyor; S6 ve S8'de koşul olarak geçiyor. Kendi çıkarımım (belgede açıkça yazmıyor): S2'nin ilk koşulu (log b)^100 ≤ x. S7'ye göre log b ≈ x^ε (S6'da ≤ 2x^ε), yani koşul kabaca x^{100ε} ≤ x demek. Bu da ε < 1/100'ü gerektiriyor. Bu bağlantı tahmin. Doğrulamak için belgede eksik olanlar: (i) ε < 1/100'ün yalnızca bu koşuldan mı geldiği, (ii) 2^100 gibi sabitlerin "yeterince büyük x" ile emildiği, (iii) S2'nin diğer koşullarının (x₁ ve b ile ilgili olanlar) ε'a başka bir sınır koyup koymadığı. Bunlar için Lean kaynağındaki S6/S7 ispatları gerekir; belgede ispat yok.

**G4.** En çok ek kanıt isteyen halka S4, ana eşitsizlik (m·rem ≤ f·a·log⁵b). Gerekçeler: (1) Analitik içeriğin neredeyse tamamı burada ve S5'te; belge ikisini de yalnız önerme olarak veriyor, hiçbir gerekçe yok. (2) Zincirin geri kalanı büyük ölçüde parametre hesabı gibi görünüyor (S7, S8). (3) S4'te rem, f, a ve E tanımsız ya da yalnız adıyla geçiyor; "rem"in ne olduğu belgede yok. S5 hemen ikinci sırada: R_{q₀} ve R₁'in log b faktörüyle nasıl birleştiği belirsiz. Üçüncü olarak S1 (tek yönlü ölçüt) var; asıl bağımsız zayıf nokta olabilir, ama belgeden bunu söyleyemem. Sıralama yargım, belgeden okunan bir şey değil.

**G5.** Önem sırasıyla belgeden doğrulanamayanlar:
1. İspatın doğruluğu: belge kendisi "ispatın doğruluğu hakkında bir şey söylemez" diyor; S1–S10 yalnızca çeviri.
2. S4 ve S5'in doğruluğu ve kaynakları: yalnız ifade, kanıt yok. rem, f, a, E, R₁, q₁, C_P tanımsız ya da yarım.
3. Çevirinin Lean'e sadakati: çeviri model yardımıyla yapılmış; denetim ayrı bir dosyaya (`GERI-KONTROL.md`) havale edilmiş, içeriği belgede yok. Satır numaralarını ve kaynağı (`72fead10`) da doğrulayamam.
4. S5→S8 ve S8→S9 geçişleri: |R(x₁)|, log b·|R₁(x₁)| terimlerinin emilmesi, 64φ+3 sabiti, tam sayıdan gerçel y'ye geçiş ve 6ε'dan ε'a ölçekleme belgede gösterilmiyor.
5. ε < 1/100'ün ve m'nin √x seçiminin gerekçesi (G2, G3): belgede açıklama yok.
