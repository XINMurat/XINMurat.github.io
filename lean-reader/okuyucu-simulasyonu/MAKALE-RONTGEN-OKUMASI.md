---
layout: evidence
title: "Bir Lean ispat haritasından Riemann hipotezine bakmak"
lang: tr
---

# Bir Lean ispat haritasından Riemann hipotezine bakmak

*Röntgen çıktılarıyla sınırlı okuyucu simülasyonunun makalesi. Bu metin ispatın geçerliliğine dair bağımsız bir değerlendirme değildir. Özgün web anlatımı okunmadan yazılmıştır. Atıflar yeni kaynak kod incelemesine değil, okuyucuya sunulan Röntgen açıklamalarına gider.*

## Sonucun arkasındaki daha geniş önerme

Röntgen belgelerinin çizdiği resimde, Riemann hipotezi tek bir uzun hesaplamanın sonunda ortaya çıkmıyor. Son bildirim, başka bir bildirimin sağladığı sonucu sunuyor. `riemannHypothesis`, `rhOfAll` üzerinden; `rhOfAll` ise `allChi` ve `Formalism.VW.rh_of_every` üzerinden ilerliyor. Bu isimler tek başına matematik öğretmez; fakat okuyucuya sorunun hangi ara önermeye taşındığını gösterir. Birleşik rehber *(yayımlanmadı)*

Bu ara önerme `EveryCharacter` adını taşıyor. Modül açıklamasına göre her Dirichlet karakteri için, gerçek kısmı 1/2'den büyük olan bölgede L-fonksiyonunun sıfır olmadığını söylüyor; aşikâr karakter ve s=1 durumu ifadede ayrıca ayrılıyor. Böylece yalnız zeta fonksiyonuna ilişkin bir hedefin arkasında karakter ailelerini kapsayan bir sıfırsızlık iddiası bulunuyor. CharacterBoxes *(yayımlanmadı)*

Riemann hipotezine dönüş, belgelerde daha açık anlatılan kısım. Modül 1'in aşikâr karakteri seçildiğinde Dirichlet L-fonksiyonundan zeta fonksiyonuna geçiliyor. Sağ yarı düzlemde sıfır olmadığı bilindiğinde, fonksiyonel denklem kritik doğrunun solundaki uygun bir sıfırı sağ taraftaki bir sıfırla ilişkilendiriyor. İstisna durumları ve çarpanlar da kaynak açıklamasında ayrı ele alınıyor. Böylece merkezî yük, kritik doğrudaki sıfırları tek tek bulmaktan çok, sağ taraftaki sıfırsızlığı kurmaya taşınıyor. Bu makale fonksiyonel denklem hesabını yeniden ispatlamıyor. Klasik iniş *(yayımlanmadı)*

## Birbirinden kopuk olmayan iki kuruluş yolu

Ana karakter sonucunun yakın çevresinde `Row0b`, literatür paketi ve `VWin` adları beliriyor. Rehberin önemli katkısı, bunları bağımsız varsayımların listesi gibi okumayı engellemesi: `everyCharacter_of_row` aynı Galois satırı girdisinden hem ilgili paketi hem de VWin sonucunu kuruyor. Dolayısıyla diyagramdaki birden fazla ok, her zaman birbirinden bağımsız matematiksel kabul anlamına gelmiyor. Birleşik rehber *(yayımlanmadı)*

`Row0b`, sözlükte düzenlilik ve polarized-pair koşulları altında belirli özellikleri taşıyan bir Galois temsilinin varlığına ilişkin önerme olarak açıklanıyor. Burada temsilin yalnız var olması değil, ilgili özellikler paketini sağlaması hedefleniyor. Bu özelliklerin tümünü bu metinlerden türetmek mümkün değil; fakat ispat mimarisinde neden bir temsil kuramı katmanı bulunduğu anlaşılabiliyor. [Sözlük](../lean-export/SOZLUK.html)

Galois satırının kaynakları iki önemli girdi olarak sunuluyor: theta yükseltmesi ve geometrik gerçekleşme. `TLiftK`, uygun cisim, uzay, karakter ve ağırlık koşulları altında başka bir otomorfik temsilin varlığına yöneliyor. `GeoOne` ise geometrik taraftan yerel uyum ve ilgili özellikleri taşıyan temsil girdisini sağlıyor. Röntgen bu iki yolun Galois satırında birleştiğini anlatıyor; theta yükseltmesinin neden çalıştığını veya geometrik formülün nasıl ispatlandığını bütünüyle açıklamıyor. Galois kaynakları *(yayımlanmadı)*

Yeni export kartları bu haritaya bir okuma kolaylığı ekliyor. `tLiftK` bildiriminin `tLift_holds_k` sonucunu sunduğu, ikincisinin de araç paketi ve başka girdileri birleştirdiği görülebiliyor. Okuyucu böylece kısa bir gövdeyi derin matematiksel açıklama sanmak yerine, açıklamanın asıl bulunması gereken sonraki noktayı belirleyebiliyor. Birleşik rehber *(yayımlanmadı)*

## Asal çiftleriyle seçilen aritmetik ortam

İkinci ana dal olan `VWin`, her ilkel karakter için 401 parametreli bir pencere koşulu istiyor. Belgelerde pencerenin yardımcı cisimler ve bu cisimler üzerindeki aritmetik büyüklüklerle ilgili olduğu görülüyor. Fakat yalnız bu tanımı görmek, pencerenin L-fonksiyonlarının sıfırsızlığına neden yol açtığını açıklamaya yetmiyor. [Sözlük](../lean-export/SOZLUK.html)

Bu dalda karşılaşılan asal çiftleri ilk bakışta bir asal sayma veya elek yöntemi izlenimi verebilir. Daha ileri modül notu bu sezgiyi sınırlandırıyor: kongrüans ve ikinci dereceden kalan koşullarıyla seçilen asallar, yardımcı abelyen cismi ve üzerinde çalışılacak karakter ailesini belirlemeye yarıyor. `Host` adı verilen düzen, karakteri, bir üssü ve asal çiftini birlikte taşıyor; uygun alt grup ile cismin ilişkisi de açıklanıyor. Burada asalların seçimi, çalışmanın aritmetik ortamının kurulmasıdır. Ev sahibi *(yayımlanmadı)*

Sınırlandırılan büyüklükler yalnız asalların sayısı değil. Röntgen notları Galois kohomolojisi uzunluklarına, Tate–Shafarevich uzunluklarıyla ifade edilen sınırlara ve farklı durumlar altında verilen sayım önermelerine işaret ediyor. `LemmaK` ve Ferrero–Washington sonucunun da bu kuruluşta rol aldığı anlatılıyor. Bu bilgiler okuyucunun “ne üzerinde kontrol kurulmaya çalışılıyor?” sorusuna yanıt veriyor. Buna karşılık sınırların her birinin ispatı ve bütün aritmetik verilerin analitik sıfırsızlıkla birleştiği merkezî mekanizma burada hâlâ eksik. VWin'in kanıtı *(yayımlanmadı)*, CharacterBoxes *(yayımlanmadı)*

401'in hem tanımda hem sonuçları birleştiren adımda bulunması, parametrenin rastgele bir dosya adı olmadığını gösteriyor. Ancak neden tam olarak 401 seçildiği belgelerde açıklanmıyor. Bu nedenle sayının matematiksel zorunluluğu hakkında bir yorum yapmıyorum. VWin'in kanıtı *(yayımlanmadı)*

## Kodun görünür kıldığı ve gizli bıraktığı

“Literatür” adını taşıyan bir paket, kendi başına dışarıdan alınmış bir aksiyom listesi değildir. Belgeler bazı alanların başka bildirimler tarafından doldurulduğunu gösteriyor. Bununla birlikte bütün alt bildirimlerin doğruluğunu veya yayımlanmış teoremlere anlam bakımından denkliğini bu adlardan çıkarmak mümkün değil. Sembollerin bağlanması ile matematiksel ifadelerin anlaşılması farklı işlerdir. Literatür katmanı *(yayımlanmadı)*

Benzer biçimde, nihai ispat teriminde görülen her bağımlılık yeni bir büyük lemma sayılmaz. `RecNotion._proof_1` örneği, iki cisim arasındaki cebir yapısından gelen modülün torsiyonsuzluğuna ilişkin yardımcı bir ispat olarak açıklanıyor. Bu, gizli bir altyapı gereksinimini görünür kılıyor. Fakat hangi taktik veya elaboration adımının onu ürettiği bilinmiyor. Birleşik rehber *(yayımlanmadı)*

Bu okumanın sonunda elde edilen şey, sonuçtan geriye doğru takip edilebilen bir kavramsal harita: RH'ye giden sıfırsızlık önermesi; onu besleyen Galois ve aritmetik pencere kuruluşları; temsiller, yardımcı cisimler ve sınırlar. Henüz elde edilemeyen şey ise bu katmanları tek bir tamamlanmış matematiksel argüman olarak yeniden kurabilmek. Röntgen bu ayrımı görünür tuttuğu ölçüde, okura hem nereden devam edeceğini hem de hangi noktada açıklamasının eksik kaldığını gösterebiliyor.
