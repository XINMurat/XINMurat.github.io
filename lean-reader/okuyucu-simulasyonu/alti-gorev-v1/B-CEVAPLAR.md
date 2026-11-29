---
layout: evidence
title: "okuyucu-simulasyonu/alti-gorev-v1/B-CEVAPLAR.md"
lang: tr
---

**T1.** shaLen(D,e), H¹ içindeki yerelleştirme çekirdeklerinin kesişimi olan Sha(D,e) modülünün ℤℓ-uzunluğudur; ∞ olabilir. Eleman sayısı veya vektör uzayı boyutu değildir. Gm(y), sonlu karakter ailesinde Σaᵢ Re Gchi(χᵢ,y) toplamıdır. Gchi, von Mangoldt ağırlıklı ramp toplamına karaktere göre düzeltmeler ekler; Gm sınırı mutlak değer sınırı değildir. Ga, soyut Data yapısının U0→ℝ alanıdır; kullanılan modelde aile verisinin Ga değerine atanır ve Main ile hata terimleri üzerinden sınırlandırılır.

**Dayanak:** B-BELGE 9–15, 170–174, 246–252. **Gerekçe:** Tanımları, değer alanları ve kullanılan karşılaştırmaları farklıdır; belgede bunları özdeşleştiren eşitlik verilmez. **Sınır:** Ga’nın tam geometrik anlamı açıklanmamıştır; dolayısıyla “Ga şunu ölçer” diye daha ileri bir yorum yapılamaz. Bağımsız matematik türetimi eklemedim.

**T2.** Olası sıfır için β=Re(s)>1/2 alınır. Önceden sabit C=eD+eL+7 ile m=min(β−1/2,1/2), θ=1/2+m/2 seçilir; böylece 1/2<θ<β ve θ<1. Küçük ε>0, Cε≤m/2 sağlar. x≥1 üzerinde aritmetik pencere sınırı Gm≤x^(1/2+Cε)≤x^θ olur.

Keyfi ileri [Y,Y^(1+δ)] pencerelerinde R(y)=|A|y^θ seçimi, ağırlıklı integrali |A|δ log Y≤Y^η yaparak WindowHyp verir. PoleData/Landau, θ’nın sağındaki olası sıfırın oluşturduğu kutbun katkısını pencere türev sınırıyla çeliştirir.

**Dayanak:** 101–117, 137–153, 204–224. **Koşullar:** Uygun aile girdileri, sonlu pozitif ağırlıklı karakter ailesi, 0<θ<1, δ>0, λ=1+δ>1, keyfi ileri pencereler; eD,eL’nin ε’den önce sabitlenmesi ve kutup iptalsizliği gerekir. Re(s)≥1 ayrı sonuçla ele alınır. **Sınır:** Bu, belgede açıklanan koşullu mekanizmadır; temel analiz lemmalarının tam ispatı verilmez. Bağımsız türetim eklemedim.

**T3.** Pozitif ağırlıklar, doğal sayı çoklukları negatif değilken ve en az biri pozitifken S=Σ(aᵢ/2)(m1ᵢ+m2ᵢ)>0 sonucunu sağlar. ρ≠0,1 olduğundan ortak çarpan −1/[ρ(ρ−1)] sıfır değildir; dolayısıyla rezidü silinmez.

Pozitiflik kaldırılırsa S>0 gerekçesi bozulur: çokluk toplamları 1,1 ve ağırlıklar 1,−1 için S=0 olur. Gerçek 0<ρ<1 dalında kullanılan pozitif rezidü güvencesi de kaybolur.

**Dayanak:** 19, 206–212 ve 222. **Gerekçe:** İşaret kontrolü, toplamdaki iptali engelleyen adımdır. **Sınır:** Sonuç mutlaka yanlış olmaz; bazı başka ağırlıklarla da S sıfır olmayabilir. Belgedeki örnek yalnız cebirsel iptal olanağıdır, gerçek bir karakter ailesi karşıörneği veya RH’nin yanlışlığı değildir. Örnek belgeden alınmıştır; bağımsız türetim eklemedim.

**T4.** Çıkarım geçersizdir.  
∀Y₀ ∃Y≥Y₀ ∀x∈[Y,Y^λ] P(x), bütün yeterince büyük x’lerin P’yi sağlamasını söylemez.

Belgenin karşımodelinde λ=2, Yₙ=2^(3ⁿ) ve P, bu pencerelerin birleşimine üyelik olarak tanımlanır. Pencereler keyfi ileridedir; ancak Yₙ₊₁=Yₙ³>Yₙ² olduğundan aralarında boşluk kalır. Dolayısıyla her eşikten sonra P’nin yanlış olduğu noktalar da bulunabilir.

**Dayanak:** 21; ayrıca 75–83, 141–143 ve 354. **Gerekçe:** Keyfi ileride pencere bulunması ile bütün bir kuyruğun kaplanması farklı nicem koşullarıdır. Analitik kriter zaten birinci koşulu kullanır; ikinciye geçmek gerekmez. **Sınır:** Karşımodeldeki yapay P, gerçek Gm hakkında bir davranış iddiası değildir. Örnek ve nicem ayrımı belgededir; bağımsız türetim eklemedim.

**T5.** Reel değişkenler için x=kx′ yazıldığında, x′>0 altında
(kx′)^400≤x′^401 ⇔ k^400≤x′:
pozitif x′^400’e bölünür. x′=0 durumunda iki taraf da sıfırdır; x′<0 durumunda sağ taraf negatif, sol taraf negatif olmadığından eşitsizlik sağlanmaz.

Kanıt daha özel olarak k≥1 ve x′≥W≥k^400 kullanır; böylece x′≥1 de sağlanır. Buradan x^400=k^400x′^400≤x′^401 çıkar; floor monotonluğu ile hedef kesim taşınır. 401=400+1, ölçek katsayısını karşılamak için pay sağlar.

**Dayanak:** 23 ve 180–188. **Gerekçe:** Pozitif bölgedeki eşdeğer koşul ile kanıtın daha güçlü varsayımlarını ayırmak gerekir. **Sınır:** Sıfır ve negatif durumlar kaynak kanıtının kullandığı bölge değildir. 401’in optimal olduğu ve 400 rank sınırının tüm hesabı gösterilmez. Bu cebirsel ayrım belgenin kendi açıklamasıdır; bağımsız türetim eklemedim.

**T6.** Gösterilen adım, Frame_at’ın doğrudan üreticisinin nasıl çalıştığıdır. frame_at_of; FrameReal_at, ChProviso_at, ChCode_at, NuFull ve Lat_at girdilerini alır. sg=x^(−CH), sg≤1/20, 0≤de≤1/4, C0≥1 altında η=5sg+3√de ve e=2e0 seçilir.

word_count_bound_holds, Dstar/sg≤RsG verir. NuFull rankı baz indeks kümesinin kardinalitesine bağlar; Lat_at pozitif ranklar ve μ≤μMax sağlar. Pozitif paydalı rank ağırlıklı ortalama kontrolüyle veriler LatNum’a yerleştirilir. Sonra joint_a_ramified_holds uygulanarak Frame_at eşitsizliği alınır.

**Dayanak:** 29–31 ve 560–566. **Gerekçe:** Açıklama girdilerin paketlenmesini ve temel sonucun uygulanmasını görünür kılar. **Sınır:** joint_a_ramified_holds ile word_count_bound_holds’un iç ispatları ve FrameReal_at’ın aile boyunca üretimi açıklanmamıştır. Doğrudan üretici açıklaması temel geometrik ispat yerine geçmez. Bağımsız türetim eklemedim.

**Gözlenebilir okuma rotası ve eksikler**

- Önce GOREVLER.md okundu; ardından B-BELGE.md numaralı satırlarla açıldı. Uzun çıktı kesildiği için 215–310 ayrıca okundu. Başka dosya, internet veya Lean kaynağı açılmadı; dosya yazılmadı.
- Yanıtlar güncel giriş, nesne tanımları, pencere/integral/kutup zinciri, koşul örnekleri ve son Frame_at ekine dayandırıldı.
- Eski “açık” ifadelerin bazıları sonraki eklerle kısmen güncelleniyor; belge 3 ve 37’de bunu açıklıyor. Bu yüzden bunları güncel kapsamla doğrudan çelişki saymadım.
- Ga’nın geometrik anlamı; temel kohomoloji/geometri ve analiz alt ispatları; FrameReal_at üretimi; 400/401 optimalitesi eksik kalıyor.
- Belge, Lean/export yeniden doğrulaması veya öğrenme başarısı kanıtı sunduğunu iddia etmiyor (satır 3).
