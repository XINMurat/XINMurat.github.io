---
layout: evidence
title: "Karşılaştırma: 'literatürden alınanlar' — uzun sürüm ↔ kısa sürüm tur 2"
lang: tr
---

# Karşılaştırma: "literatürden alınanlar" — uzun sürüm ↔ kısa sürüm tur 2

Uzun yol: export okuması ve okuma turları (`riemann-lean/rontgen-out/lean-export/`, Alpöge mesaj taslağındaki bulgu).
Kısa yol: `grh-lean/rontgen-out/okuma/TUR-2.md`.

| Soru | Uzun sürüm | Kısa sürüm, tur 2 |
|---|---|---|
| "Literatür" teoremleri hipotez mi? | Hayır: pencere sınırı için kullanılan "literatür" teoremleri kütüphanede ispatlı terimler döndürüyor (export'ta görüldü) | Hayır: `Lib` literatür sonuçlarını ispat adımlarıyla tutuyor (`GUIDE.md:133`); ek aksiyom yok |
| Literatürdeki teoremin kendisi mi? | Bakılmadı | Çoğu zaman **daha zayıf bir biçim** (`GUIDE.md:30`); örneğin Galois temsilleri yalnız Frobenius'ların çoğunda, η'ya kadar uyuşuyor |
| Galois tarafının kanıttaki yeri | Okunamadı (Q5) | C teoremi → bükmeler → Selmer koşulları → özformların Galois temsilleri (`sphericalCompat_std`, Shin/Chenevier–Harris'in zayıf benzeri) |
| Kaynakça kontrolü | Bilgi yok | Depo beyanı: 228 atıftan 66'sı kaynağıyla doğrulanmış, 122 dosya kontrol dışı |
| Bu turda okunan | — | 233 satır daha (toplam 749) |

## Ne söylüyor

- İki sürümde aynı örüntü var: "bilinen sonuç" etiketi bir varsayımı değil, içeride ispatlanmış bir terimi işaret ediyor.
  Uzun sürümde bunu export'tan, kısa sürümde kılavuz ve kaynaktan gördük; iki gözlem bağımsız.
- Kısa sürüm bir adım ileri bir şey söylüyor: ispatlanan biçimler **zayıflatılmış**. Bu, Q5 için yeni bir alt soru
  açıyor: zayıf biçimler literatürdeki teoremlerle tutarlı mı? Bunu iki sürüm de kendisi iddia etmiyor ve hiçbir
  okuma (bizimki dahil) kontrol etmedi. Kanıtın geçerliliği bu eşleşmeye değil, çekirdeğe dayanıyor.

## Ne söylemiyor

- Uzun sürümdeki Galois tarafının da aynı biçimde zayıflatılmış olduğunu: uzun sürümde bu kısım okunmadı;
  ad düzeyinde ortak bildirim olmadığı için kısa sürümden aktarılamaz.
