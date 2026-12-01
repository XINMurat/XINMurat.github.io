---
layout: evidence
title: "Açık uçlu tur v1 · cevaplar"
lang: tr
---

# Açık uçlu tur v1 · cevaplar

## O1 · En zayıf halka

**Cevap: S5 → S8 geçişi.**

S5 üç terim içerir: φ(q₀)·log⁶b/m, |R_{q₀}(x₁)| ve log b·|R₁(x₁)|. S8 ise iki ek terimi hiç sınırlamadan doğrudan (64φ(q₀)+3)·x^(−1/2+6ε) sonucuna geçer.

Ana terim makul görünüyor: S3 (m ≈ √x) ve S7 (log b ≈ x^ε) ile φ(q₀)·log⁶b/m ≈ x^(−1/2+6ε) çıkar, yani 6ε kazancı buradan gelir. EK-KAYNAK Parça A de bu üç terimi açıkça yazar.

Ancak ek iki terim için metinde hiçbir sınır yok. log b çarpanı nedeniyle log b·|R₁(x₁)| teriminin x^(−1/2+6ε) mertebesinde kalması için R₁(x₁) hakkında ayrı bir sınır gerekir. Bu sınır ne metinde ne EK'te var. Sabit 64 ve 3 bu terimlerden geliyor olabilir; bu doğrulanamaz.

**İkinci aday:** S8 → S9 geçişi (bkz. O3).

## O2 · Sayıların sınıflandırması

| Sayı | Sınıf | Gerekçe |
|---|---|---|
| 1/100 | türetilmiş | S2'deki (log b)¹⁰⁰ ≤ x ile S7'deki log b ≈ x^ε birleşince 100ε < 1 çıkar; ε < 1/100 kısıtı buradan gelir. |
| 1/6 | keyfi ama yapısal | S7'de x₁ = exp(x^(ε/6)); S2'deki (log x₁)⁶ ≤ log b ile (log x₁)⁶ ≈ x^ε ≈ log b eşleşir. Ancak 1/6 seçiminin gerekçesi metinde yok. Tahmin. |
| 10⁶ | keyfi, yeterince büyük | S2'de x^(10⁶) ≤ x₁ ve x₁^(10⁶) ≤ b. Herhangi büyük bir sabit bu koşulları sağlar. |
| 64 | metinden anlaşılamıyor | S8'deki (64φ(q₀)+3) sabitinin kaynağı yazılmamış. |
| 18480 | keyfi tanım, yapısal kontrol | Metinde seçim gerekçesi yok. Benim hesabım (metin dışı): 18480 = 16·1155, q₀/2 = 9240 ≡ 0 (mod 8), dolayısıyla d₀ = q₀/2 − 1 ≡ 7 (mod 8). Bu S1'in koşulu. |
| 100 | keyfi, yeterince büyük | S2'deki (log b)¹⁰⁰ ≤ x üssü. Üstteki ε < 1/100 ile bağlı. |
| 2 | türetilmiş (m için) | m bir 2 kuvveti olduğu için √x ≤ m ≤ 2√x (S3, EK Parça C). S6'daki log b ≤ 2x^ε içindeki 2 ise keyfi bir gevşeklik; tahmin. |

## O3 · Eleştiri: S8 tam sayı, S9 gerçel

**Kısmen haklı.** Metin, tam sayı x'ten gerçel y'ye geçişi göstermiyor. Bu boşluk gerçek.

Geçiş muhtemelen şöyle yapılabilir: x = ⌊y⌋ alınıp y ∈ [x, x+1) için R_{q₀}(y) − R_{q₀}(x) farkına bakılır. Bu fark Σλ(n)/n toplamının sabit kalmasından ve (1/y − 1/x), (log y − log x)/φ(q₀) terimlerinden oluşur. Bunlar kabaca O(1/x) mertebesindedir. Bu tahmindir; Σ_{n≤x}|λ(n)| = O(x) gibi bir girdi gerektirir ve o da kanıtlanmamıştır.

Metinden doğrulanabilen: S8 ve S9'un ifadeleri ve üslerin uyumu. S1 β > 1/2 için x^(β−1) ister; S9 −1/2+ε verir. Bu uyumludur. d tarafı da uyumludur: S1 her d ≡ d₀ için ister, S9 d ≡ q₀/2 − 1 için verir.

Geçişin kendisi metinden doğrulanamaz.

## O4 · Gizli bağımlılık

**En önemli örnek: f = φ(q₀)·#Φ_a.** S4'te f·a·log⁵b vardır, S5'te φ(q₀)·log⁶b. Bu iki ifadeyi bağlayan özdeşlik yalnızca EK-KAYNAK Parça A'da görünür. MATEMATIK-METNI f'yi yalnızca "sonsuz yer sayısı" diye tanımlar ve bu özdeşliği yazmaz. Metinde açıkça varsayılmamış bir köprüdür.

**İkinci örnek:** S10'da ψ mod q₀ ile χ mod q arasındaki geçiş. q₀ = 18480·q olduğundan L(s,ψ) ile L(s,χ) yalnızca q₀'ı bölen asallardaki Euler çarpanlarında farklılaşır. Bu çarpanların Re s > 1/2 için sıfır olmadığı gerekir. Bu kolay bir gözlemdir (|ψ(p)| ≤ 1 < p^σ), ama metin bunu söylemez.

## O5 · Sonraki okuma (önerilerim)

Lean kaynağı benim için yasak olduğundan bu hedefler kullanıcı veya sonraki bir okuyucu içindir.

1. **OneSidedBound.lean, S8 (satır 123-128) ve ona bağlı sınır lemmaları.** Hedef: |R_{q₀}(x₁)| ve R₁(x₁) terimlerinin nasıl sınırlandığını ve 64φ(q₀)+3 sabitinin nereden geldiğini öğrenmek. Bu, O1'deki en zayıf halkayı ve S8'in kendisini güçlendirir.

2. **OneSidedBound.lean, S9 (satır 198-203) ve gerçel-tam sayı aktarım lemması.** Hedef: y → ⌊y⌋ geçişinin ve ε yeniden ölçeklemesinin Lean'de nasıl yapıldığını görmek. Bu, S8 → S9 boşluğunu (O3) kapatır.

3. **Data/Existence.lean (satır 898-906) ile q₁'in tanımı, ve OneSidedBound.lean, S10 (satır 239) içindeki ψ → χ indirgemesi.** Hedef: q₁'in ne olduğunu (metinde tanımlı değil) ve Euler çarpanlarının nasıl ele alındığını öğrenmek. Bu, S7'nin iyi tanımlılığını ve S10'un son adımını güçlendirir.

---

Okunan dosyalar:
- grh-lean/rontgen-out/matematik/acik-uclu-v1/GOREVLER.md
- grh-lean/rontgen-out/matematik/MATEMATIK-METNI.md
- grh-lean/rontgen-out/matematik/acik-uclu-v1/EK-KAYNAK.md
