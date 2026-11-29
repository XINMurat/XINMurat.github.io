---
layout: evidence
title: "Okuyucu simülasyonu — yöntem ve sınırlar"
lang: tr
---

# Okuyucu simülasyonu — yöntem ve sınırlar

Tarih: 2026-11-28. Tür: geçmiş bağlamı olan yazarın, belgeyle sınırlandırılmış okuyucu simülasyonu. Kör deney veya bağımsız ikinci okuyucu değildir. Hakem = yazar; kullanıcı kazanımı iddiaları [KKE]. İlk belgeler yöntem dosyası yazılmadan önce okundu; önkayıt iddiası yok.

Okuyucu profili: ileri matematik terimlerine aşina, Lean uzmanı olmayan ve Röntgen'den ispatın ana fikrini öğrenmek isteyen teknik okuyucu. Gerçek insan nüfusunu temsil ettiği varsayılmaz. Bir aceminin terim güçlüklerini modelin önbilgisi gizleyebilir.

İzinli makale kaynakları: mevcut pano verisi, birleşik rehber, sözlük, eski modül açıklamaları ve kapsam notları. Yeni Lean kaynak incelemesi, yeni export sorgusu ve dış site makale yazımında kullanılmaz. Önceki konuşma bilgisi silinemediği için makaledeki maddi iddialar bu belgelerle sınırlandırılır. Kaynakların hash listesi tutulur. Görsel tıklama deneyi yapılmaz; belge/bağlantı düzeyinde masa başı simülasyonudur.

Günlük: soru, açılan belge/bölüm, seçenekler, tercih, kısa gerekçe, elde edilen açıklanabilir sonuç ve açık kalan soru. Özel iç düşünce dökümü, uydurulmuş tıklama/süre/başarı olasılığı içermez. Adımlar araç çağrılarının tam kronolojisi değil, gerçekten okunmuş içerikten kurulmuş okuyucu rotasıdır; bu retrospektif yeniden kuruluş açıkça belirtilir.

Makale dış site açılmadan önce kaydedilip SHA-256 ile dondurulur. Dış site bilgisi makaleye sonradan eklenmez; düzeltme gerekiyorsa karşılaştırma raporuna yazılır.

Karşılaştırma birimi: aşağıdaki sekiz soru. Her soruya iki metin için ayrı yorumlanmış içerik düzeyi verilir: 0 = yok, 1 = ad/bağlantı veya kısmi açıklama, 2 = soruyu yanıtlayan mekanizma ve koşullar. Bu puan insan anlama olasılığı değildir; yazarın sınırlı içerik kodlamasıdır. Tek toplam kalite yüzdesi hesaplanmaz. Ayrıca yalnız makalede bulunan doğrulanabilir uygulama ayrıntıları ve makalenin kaçırdığı site mekanizmaları ayrı listelenir. Çelişki varsa örtüşme sayılmaz; yokluk yalnız incelenen sayfa için söylenir.

Q1: Hedef analitik önerme ve RH'ye geçiş nedir?
Q2: Aritmetik sınır sıfırsızlığa hangi mekanizmayla bağlanır?
Q3: Asal çifti ve yardımcı cisim ne işe yarar?
Q4: Sayılan/sınırlanan büyüklük nedir?
Q5: Galois temsilleri, theta ve geometri hangi görevleri üstlenir?
Q6: 401 parametresinin seçimi açıklanıyor mu?
Q7: Kaynak/nihai terim/bağımsız doğrulama sınırı ayrılıyor mu?
Q8: Okuyucu somut bildirime veya dayanağa geri dönebiliyor mu?

İlave kazanç için iki yönlü kontrol: siteye göre makalenin yeni ayrıntıları kadar, makalenin kaybettiği mekanizmalar da raporlanır. Röntgen'in faydası ile modelin genel yazma yeteneği ayrıştırılamaz. Gerçek kullanıcı kazanımı, bağımsız site-yalnız ve site+makale okuyucuları olmadan ölçülmüş sayılmaz.

## Kapsam güncellemesi
Kullanıcı dış okuma aşamasında üç sitenin ayrı karşılaştırılmasını istedi. Aynı dondurulmuş makale ve sekiz soru her tabana ayrı uygulandı; toplam puan/rank üretilmedi. Xinmurat ana sayfasından Lean vaka çalışmasına ve Röntgen tanıtımına gidildi. Matematiksel site için ana ispat, trunk, VWin, Galois, code ve trust sayfaları seçildi. MIT için eski büyük ispatın /grh/ sayfası kullanıldı; kısa ispat ve aritmetik sonuçların alt sayfaları incelenmedi.
