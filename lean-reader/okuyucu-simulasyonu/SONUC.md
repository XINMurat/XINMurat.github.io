---
layout: evidence
title: "Okuyucu simülasyonu ve üç ayrı karşılaştırma"
lang: tr
---

# Okuyucu simülasyonu ve üç ayrı karşılaştırma

Çalışma: 2026-11-28. Makale, dış sayfalar açılmadan önce yalnız Röntgen çıktılarıyla yazılıp SHA-256 ile donduruldu. Yazarın eski konuşma bilgisi silinmedi; bağımsız/kör okuyucu deneyi değildir. [Yöntem](YONTEM.html)

## Okunacak dosyalar

1. Okuma yolu ve dallanma günlüğü *(yayımlanmadı)*
2. Simülasyonun anlama çıktısı *(yayımlanmadı)*
3. [Röntgen’den edinilen anlayışla yazılan makale](MAKALE-RONTGEN-OKUMASI.html)
4. Matematiksel anlatımla karşılaştırma *(yayımlanmadı)*
5. MIT doğrulama kaydıyla karşılaştırma *(yayımlanmadı)*
6. Xinmurat vaka çalışmasıyla karşılaştırma *(yayımlanmadı)*
7. Soru bazında makine okunur değerlendirme *(yayımlanmadı)*

## Sonuç

[H] Röntgen çıktıları bir okuma haritası ve kısmi kavramsal anlatım ürettirebiliyor. Bu örnekte ispatın merkezi mekanizmasını yeniden kurmaya yetmedi.

| Karşılaştırma tabanı | Makalenin daha fazla içerik taşıdığı soru | Aynı kaba düzey | Daha az içerik | Yorum |
|---|---:|---:|---:|---|
| Matematiksel anlatımın seçilen sayfaları | 0 | 4 | 4 | Kısaltılmış Türkçe yönlendirme; matematiksel açıklama bakımından kayıp var. |
| MIT doğrulama sayfası | 5 | 3 | 0 | Kontrol raporunu kavramsal haritayla tamamlıyor; raporun amacı farklı. |
| Xinmurat Lean vaka çalışması | 5 | 3 | 0 | Araç/ölçek anlatımını seçilmiş teoremlerin anlamıyla tamamlıyor. |

Payda her satırda aynı sekiz sorudur; kodlamayı yazar yaptı. Bu sayılar insan anlama olasılığı, yüzde başarı, genel site kalitesi veya bağımsız olarak doğrulanmış fayda değildir. Örneğin 401’in yalnız adlandırılması bir düzey farkı yaratabilir ama nedenini öğretmez. Detaylı gerekçeler üç raporda yer alır.

## Başlıca eksikler ve olası kazanç

[H] Matematiksel açıdan en büyük boşluk, aritmetik sınırdan analitik sıfırsızlığa geçiş. İkinci boşluk, teknik adların tanım ve koşullarının yeterince açılmaması. Potansiyel kazanç ise Türkçe kısalık, somut kod yolları ve _proof_1 gibi altyapı ayrıntılarının ana argümandan ayrılması. Bunun gerçekten işe yaradığını bir insan deneyi olmadan söyleyemeyiz [KKE].

[H] Bir başka risk bilgi güncelliği: site sahibinin yapmadığı kontrol, dünyada hiç yapılmamış kontrol değildir. [MIT’nin güncel kaydı](https://math.mit.edu/~drew/grh/) ile [anlatım sitesinin kendi kontrol durumu](https://riemann.tamnd.com/trust/) ayrı kapsamda okunmalı. Makale bu dış bilgiyi sonradan almadı.

## Deneyde korunan sınırlar

- Orijinal Röntgen çıktıları düzeltilmedi; bulunan yönlendirme ve eski durum hataları günlüğe yazıldı.
- Makale karşılaştırma sırasında değiştirilmedi; hash kontrolü geçti.
- Tüm site taranmadı; incelenen sayfaların adresleri ve snapshot hash’leri DIS-KAYNAKLAR.json içinde.
- İnsan veya bağımsız ikinci model kullanılmadı. Hakem = yazar.
- Gerçek tarayıcı tıklama/süre kaydı yok; belge düzeyinde masa başı okuma simülasyonu var.
