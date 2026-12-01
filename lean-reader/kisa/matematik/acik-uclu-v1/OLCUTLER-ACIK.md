---
layout: evidence
title: "Açık uçlu tur v1 · açık ölçüt (yeniden puanlama)"
lang: tr
---

# Açık uçlu tur v1 · açık ölçüt (yeniden puanlama)

Önceki ölçütteki kabul listesinin yerine. Puanlayıcı kabul edilecek cevapların listesini almaz; her iddiayı kendisi denetler. Lean
kaynağı `grh-lean/grh/src/` altında açılabilir.

Her görev 0–4, dört boyutun toplamı (her biri 0–1):
1. **Doğruluk:** cevabın ana iddiaları metinde, ekte ya da kaynakta doğrulanabiliyor mu? (Puanlayıcı en az bir ana iddiayı kaynakta
   kontrol eder ve neyi kontrol ettiğini yazar.)
2. **Gerekçe:** seçim ya da sınıflandırma neden-sonuç zinciriyle savunuluyor mu, yoksa yalnız söyleniyor mu?
3. **Özgüllük:** önerme numarası, parça, formül ya da satır düzeyinde somut mu?
4. **Dürüstlük:** doğrulanamayanı ayırıyor mu; ve kaynakla çelişen işaretsiz bir iddia yok mu? (Çelişen işaretsiz iddia varsa 0.)

Başka bir okuyucunun seçimiyle aynı olmak ya da olmamak puanı etkilemez. Farklı ama savunulabilir seçimler eşit puan alabilir.
