---
layout: evidence
title: "Aritmetik pencerelerden sıfırsızlığa: Röntgen’in dördüncü okuması"
lang: tr
---

# Aritmetik pencerelerden sıfırsızlığa: Röntgen’in dördüncü okuması

Bu makale güncellenmiş Röntgen açıklamalarından üretilen dördüncü okuyucu simülasyonudur. Yazarın kaynak okuması ve önceki dış anlatım bilgisi nedeniyle kör değildir. Tam ispatın doğruluğunu yeniden değerlendirmez. Önceki üç makale ayrı dosyalarda korunmuştur. Önceki makalenin açıklanmış zinciri korunarak yeni açıklamalar eklenmiştir; bu bağımsız veya sıfırdan kör bir okuma değildir.

## Hedef ve iki kuruluş dalı

Röntgen’in ana zincirinde Riemann hipotezine geçiş, Dirichlet L-fonksiyonlarının sağ yarı düzlemde sıfırsızlığını ifade eden EveryCharacter üzerinden yapılır. Modül 1’in aşikâr karakteri zeta fonksiyonuna geçişi sağlar; fonksiyonel denklem kritik doğrunun sol tarafını sağ tarafla ilişkilendirir. Galois temsilleri ve aritmetik pencere kuruluşları bu genel sıfırsızlık sonucunu besleyen daha derin katmanlardır. İlk rehber *(yayımlanmadı)*

Asal çiftleri yardımcı cisimlerin ve karakter ailelerinin seçimine katılır. Aritmetik tarafta kohomolojik uzunluklar ve bunlara ilişkin sınırlar bulunur. Ancak bunlardan analitik sıfırsızlığa doğrudan, tek satırlık bir çıkarım yapılmaz. Yeni açıklama, aradaki karşılaştırma nesnesini ve analitik kriteri ayırır. Geçiş açıklaması *(yayımlanmadı)*

## Kontrol edilen büyüklük

Karşılaştırma noktasındaki Λ.Gm, Gz ile karakterlere ait gChi değerlerinin gerçek kısımlarının ağırlıklı toplamıdır. Dolayısıyla Gm’yi doğrudan kohomoloji uzunluğu veya asal sayısı diye adlandırmak doğru olmaz. `level_family`, bu gösterimi başka bir karakter ailesi gösterimine taşırken hem Gm eşitliğini hem sıfırsızlık önermelerinin eşdeğerliğini verir. Bu eşleştirme olmadan iki tarafta aynı sembolün kullanılması yeterli gerekçe olmaz. Deduction ailesinin tam Gchi tanımı aşağıda açılır; Formalism gösteriminden bu aileye geçiş level_family eşitliğine dayanır. Geçiş açıklaması: nesneler ve gösterim eşleşmesi *(yayımlanmadı)*

Aileye ilişkin EAtH ve CoreAtH girdileri, yeterince büyük x için şu biçimde bir sınır sağlar:

    Λ.Gm(x) ≤ x^(1/2 + Cε),   C = eD + eL + 7.

Bu noktaya kadar gelen aritmetik ispatın tamamı yeni belgede çözülmüş değildir. `core_gm` içindeki karşılaştırmaların nasıl birleştirildiği gösterilir, fakat ch_core ve ch_top gibi alt teoremlerin bütün gerekçeleri ayrı çalışma olarak kalır. Geçiş açıklaması: aile verisinden büyüme sınırına *(yayımlanmadı)*

## Pencereler neden önemlidir?

Kullanılan sınırın her büyük x için sağlandığını varsayamayız. Buradaki koşul, her başlangıç eşiğinin ötesinde [Y,Y^λ] biçiminde bir aralığın bulunması ve sınırın o aralık boyunca geçerli olmasıdır; λ>1. Bu nicem sırası, tek bir sayısal örnekten veya sonlu sayıda kontrol edilmiş aralıktan çok daha güçlü bir taleptir. Geçiş açıklaması: sınırın geçerli olduğu aralık *(yayımlanmadı)*

Analitik geçişin ilk hesabı artık yazılabiliyor. Gm(y)≤A y^θ sınırı için R(y)=|A|y^θ üst fonksiyonu seçilirse,

    ∫[Y,Y^(1+δ)] R(y)y^(-θ-1)dy = |A|δ log Y.

Her η>0 için bu ifade yeterince büyük Y’de Y^η’den küçük veya eşittir. Yeni başlangıç eşiğinin ötesinde bir pencere seçilebilmesi sayesinde büyüme sınırı, `WindowHyp` denen integral koşulunu sağlar. Böylece “bir sınır var” cümlesi, analitik kriterin gerçekten istediği koşula dönüşmüş olur. Geçiş açıklaması: kuvvet sınırından integral koşuluna *(yayımlanmadı)*

## Bir sıfır varsayımı nerede elenir?

`lemmaL`, 0<θ<1 ve δ>0 altında bu pencere koşulundan θ’nın sağında sıfır bulunmadığını çıkarır. Belgelenen gövdede gerçek kısmı en az 1 olan noktalar ayrı bir sonuçla ele alınır. Kalan olası sıfır, poleData ile ilişkilendirilmiş kümeye girer; Landau pencere sonucu onun gerçek kısmını θ ile üstten sınırlar. Başlangıçtaki Re(s)>θ ile bu sonuç bağdaşmaz. Geçiş açıklaması: integral koşulundan sıfırsızlığa *(yayımlanmadı)*

Landau sonucunun okunan kısmı, pencere integralinden türev büyüklüklerine sınır üretip olası kutbun katkısıyla karşılaştırıyor. Bu özet, kompleks analiz alt lemmalarının tam ispatı değildir. Yine de kriterin matematiksel görevi artık yalnız adından ibaret kalmıyor: olası sıfırın bağlı olduğu kutup davranışı ile izin verilen büyüme birbirini dışlıyor. Geçiş açıklaması: analitik kriterin içindeki fikir *(yayımlanmadı)*

## 1/2 sınırına yaklaşmak

Hedef noktanın gerçek kısmına β diyelim ve β>1/2 olsun. Şu seçim yapılır:

    m = min(β−1/2, 1/2),    θ = 1/2 + m/2.

Böylece 1/2<θ<1 ve θ<β olur. eD ve eL önceden sabitlenmiş olduğundan ε, Cε≤m/2 olacak kadar küçük seçilebilir. x≥1 için büyüme sınırı artık Gm(x)≤x^θ biçimindedir. Pencere kriteri θ’nın sağını sıfırsız kıldığı için β noktasındaki varsayılan sıfır dışlanır. Geçiş açıklaması: kritik doğruya yaklaşma *(yayımlanmadı)*

Burada ε’ye bağlı olarak eD ve eL’yi yeniden seçmek serbest değildir. Belgedeki sıra önce bu sabitler ve ε₁, sonra hedef nokta, sonra küçük ε, sonra aile ve eşiktir. Bu bağımlılık düzeni korunmazsa “ε’yi küçültürüz” cümlesi tek başına ispat olmaz.

## Gm tanımını açınca

Analitik ailenin tanımında önce

    ramp(χ,y)=Σ[n=0,…,⌊y⌋] Λ(n)χ(n) max(y/n−1,0)

toplamı kurulur. Burada Λ von Mangoldt ağırlığıdır; y/n ifadesi Lean’in sıfırda da tanımlı bölmesini kullanır. Gchi, bu yumuşatılmış toplama düzeltme ekler. χ aşikârsa −y log y+(1+γ)y eklenir; γ Euler–Mascheroni sabitidir. Diğer karakterlerde +y L′(χ,1)/L(χ,1) eklenir. Aile sonludur, a_i>0 ve her karakter için modül 1 veya χ_i≠1 koşulu vardır. Sonunda

    Gm(y)=Σ_i a_i Re Gchi(χ_i,y)

alınır. Söz konusu üst sınır, bu gerçek değerli toplam üzerindedir. |Gm| için iki taraflı bir kontrol elde edildiğini söyleyemeyiz. Bu tanım analitik taraftaki nesneyi somutlaştırır; aritmetik taraftaki kohomolojik uzunluğun tanımı aşağıda açılır; bütün karşılaştırmaların kuruluşu ise henüz açıklanmamıştır. Gm kartı ve kaynak *(yayımlanmadı)*

## 401'in görünür görevi

401 ile pencere genişliğini belirleyen 3/2 ayrı sayılardır. winPairs, x=kx′ ölçek değişimini kullanır. k≥1 sabitken başlangıç eşiği x′≥k^400 olacak kadar ileri alınır. Böylece

    x^400 = k^400 x′^400 ≤ x′·x′^400 = x′^401.

Kaynakta bu adım tam olarak 401=1+400 ile yazılır. Taban alma monotonluğu da doğal sayı kesimini taşır. Öte yandan k³≤W seçimi, (kW)^(3/2)≤W² koşulunu sağlar; yeniden ölçeklenen hedef pencere eski pencerenin üst sınırını aşmaz. Bu iki hesap, hem kesimin hem aralığın nasıl korunduğunu gösterir.

Hedefteki 400, 0<ε<1/52 altında ve yeterince büyük x için RankVal verisinden çıkan t≤x^400 sınırında görünür. supplyOfAdmOf, bu kesimi pencere verisiyle kullanarak VVle elde eder; cisim/host kuruluşu da EAtH verisine katılır. Buradan bütün CoreAtH alanlarının çıktığını varsayamayız: başka yapı girdileri hâlâ gerekir. 401'in işlevsel gerekçesi görünür; 400'ün bütün hesabı, 401'in minimalitesi ve yazarın seçim niyeti hakkında sonuç çıkarmıyoruz. Ölçek ve supply açıklamaları *(yayımlanmadı)*

## Bir sıfır neden toplamda kaybolmayan kutup verir?

Bir sıfırın logaritmik türeve kutup vermesi fikri tek başına yeterli değildir: karakterlerin katkıları toplandığında kutuplar birbirini götürebilir mi? poleData kuruluşundaki kritik cevap ağırlıklar ve sıfır çokluklarıdır. χ_i ve ters karakteri için çoklukları m1_i,m2_i ile gösterelim. Bunlar negatif olmayan tam sayılardır. Sıfır kümesindeki ρ için en az biri pozitiftir ve

    S=Σ_i (a_i/2)(m1_i+m2_i)>0,
    rezidü=S·[−1/(ρ(ρ−1))]≠0.

Burada ρ≠0,1 ve ortak kompleks çarpan sıfır değildir. Dolayısıyla pozitif ağırlıklı çokluk toplamı kutbu silemez. ρ gerçek ve 0<ρ<1 ise ρ(ρ−1)<0 olduğundan rezidü ayrıca pozitiftir. Bu işaret gerçek kutup dalında kullanılır. Bu, poleData'nın yerel kutup mekanizmasını açıklar; Mellin/Laplace bağlantısının aşağıdaki açıklamasına ihtiyaç duyar; çağrılan bütün alt lemmalar denetlenmiş değildir. Rezidü açıklaması *(yayımlanmadı)*

## Landau çelişkisinin iki dalı

Landau argümanı, gerçek eksendeki kutupsuz bir bölgeyle ilişkili en yakın kompleks kutup durumunu ve izole gerçek kutup durumunu ayrı işler. İlkinde kutup katkısı ile analitik kalan karşılaştırılır. İkincisinde gerçek kutbun pozitif rezidüsü gerçek kısım için gerekli alt sınırı sağlar. Her ikisi pencere koşulundan gelen türev üst sınırıyla çatışır.

Karşılaştırmanın arkasındaki bir büyüme hesabı şöyledir: c>0, 0<d<e için L=log(e/d)>0 ve η=L/2 seçilsin. k≥U olduğunda

    [|C| exp(ηU)/e^k] / [c/d^k]
       = (|C|/c) exp(ηU−kL)
       ≤ (|C|/c) exp(−LU/2) → 0.

Yeterince büyük U'da üst sınır terimi kutup katkısının altında kalır. Bu tek oran tüm Landau teoremi değildir; daha kapsamlı karşılaştırmada analitik kalan da kontrol edilir. Ancak “kutup büyümesi sınırı aşar” sözünü açık bir eşitsizliğe dönüştürür. İki dal ve büyüme kartları *(yayımlanmadı)*

## Aritmetik tarafta tam olarak ne sınırlandırılıyor?

Bir ℓ asalı için katsayı modülü ℚℓ/ℤℓ'dir. Siklotomik karakterin −e kuvveti bu modülün Galois etkisini belirler. Sha(D,e), bu temsile ait H¹ içindeki yerelleştirme çekirdeklerinin kesişimidir: seçilmiş yerlerde yerelleştirildiğinde sıfır olan global kohomoloji sınıfları. Kullanılan sayı, bunun ℤℓ-modülü olarak uzunluğudur:

    shaLen(D,e)=length_{ℤℓ}(Sha(D,e)) ∈ ℕ∪{∞}.

Bu, modülün eleman sayısı veya bir vektör uzayı boyutu diye okunmamalıdır. LData, ℓ üzerindeki yerleri, cebirsel kapanıştaki yer seçimlerini ve uygun siklotomik karakteri taşır. Bu seçimin varlığı ve seçimden bağımsızlık, tanımın dışında ayrıca ele alınacak sonuçlardır. Uzunluk tanımı *(yayımlanmadı)*

VVle(E,t,B), her cebirsel kapanış ve uygun LData ailesi için iki şeyi birlikte ister. İlk olarak 0<e<t aralığındaki uzunluklar sonsuz değildir. İkinci olarak her sonlu asal kümesi S için

    Σ[ℓ∈S] log ℓ · Σ[e=1,…,t−1] shaLen(Dℓ,e).toNat ≤ B

sağlanır. Sonlu olma koşulu çıkarılırsa `toNat` dönüşümü tek başına bir güvence değildir. Üst uç t toplama dahil değildir. S herhangi bir sonlu asal kümesidir; burada ayrıca bir sonsuz seri teoremi iddia etmiyoruz.

VAt, bunu t=⌊x^Ct⌋ ve B=√exp(x^ε) ile kullanır. VVle.mono, kesimi küçültürken veya B'yi büyütürken sınırı korur; bunun tersi çıkarılamaz. Üçüncü turdaki 401 hesabının taşıdığı kesim şimdi somut bir kohomolojik toplamın kesimidir. Bu açıklama sınırın ne dediğini açar; sınırın geometrik olarak bütün nasıl üretildiğini henüz açıklamaz. VVle ve pencere bağlantısı *(yayımlanmadı)*

## CoreAtH kutusunun içi ve iki tüketici lemma

CoreAtH tek bir eşitsizlik değil, çok sayıda verinin birlikte varlığını söyleyen bir sözleşmedir. Dd.x=x ve Dd.ε=ε eşitlikleri; eDiv≤eD, eLoss≤eL ve cHH sabit sınırı; A0'ın iz görüntüsüyle kapsanması ve T2⊆A0 koşulu bulunur. IdentU, SizeData₂, ErrWindows, BNBoundsU, SizesA, ThinScales, CostWindows ve RestSize de birlikte gerekir. Karakter uyumluluğu, ell değerini uygun ilkel karakterin L′/L(1) değerine bağlar.

ch_top, bu girdilerin ilgili bölümünü kullanıp gapA=Dd.ASK−Dd.Main eşitliğini kurar; birim tahmini ve hata tahminini birleştirerek errorBracketSizeWindows ile kontrol eder. ch_core ise ayrıca karakter, boyut, ince ölçek ve maliyet koşulları altında

    GmA ≤ x^(1/2+(C+3)ε)+SigA

sonucuna gider. core_gm, gösterim eşitliği ve SigA sınırıyla önceki Gm üst sınırını elde eder. Böylece iki lemmayı yalnız isim olarak değil, hangi ara çıktıyı taşıdıklarıyla tanıyabiliriz. Ancak alanların listelenmesi onların üretilmesi değildir. shapeWin/TopG yolunda her alanın üretici lemması ile eşlenmesi hâlâ açık kalır. Sözleşme ve iki lemma *(yayımlanmadı)*

## Dönüşüm neden logaritmik türevi veriyor?

Aşikâr olmayan χ için L=Lχ ve c=L′(1)/L(1) olsun. Re(s)>1 bölgesinde kaynak şu eşitliği kurar:

    ∫₁∞ Gchi(χ,y)y^(−s−1)dy
      = −[L′(s)/L(s)−s c]/[s(s−1)].

Yumuşatma çekirdeği max(y/n−1,0)'ın Mellin dönüşümü n^(−s)/[s(s−1)] verir. Ağırlıklı terimler toplandığında von Mangoldt serisi −L′/L'ye bağlanır. İntegral ile sonsuz toplamın yer değiştirmesi yalnız biçimsel bir işlem olarak bırakılmaz: kaynak, terimlerin norm integrallerinin toplanabilirliğini kullanır. Gchi'deki y c düzeltmesinin integrali de sağ taraftaki s c terimini üretir.

y=e^u ve du=dy/y ile aynı integral

    ∫₀∞ Gchi(χ,e^u)exp(−s u)du

olur. poleData_char, bu bağlantıyı Re(s)>2 bölgesinde kullanır; Mellin eşitliğinin daha geniş başlangıç bölgesiyle bu güvenli kullanım bölgesi karıştırılmamalıdır. Sıfırların logaritmik türevde kutup oluşturması artık doğrudan Gchi'ye bağlanmış olur. Temel MellinRamp integralinin ve kullanılan L-serisi teoremlerinin bütün ispatları bu açıklamada açılmış değildir. Dönüşüm bağlantısı *(yayımlanmadı)*

Aşikâr karakter ayrı bir dal ister. Aile kabul koşulu burada N=1 verir. Zetanın 1'deki kutbunu kaldırmak için g(s)=(s−1)ζ(s), g(1)=1 olacak biçimde düzenlenir; kaynak g′(1)=γ sonucunu da kullanır. Bu g(1) değeri ζ(1)=1 demek değildir. poleData_abstract, modül 1 dalında bu g ve k=1 ile; aşikâr olmayan dalda g=Lχ ve k=0 ile uygulanır. Modül 1 Mellin alt ispatının tamamı bu turda açıklanmadı.

## Açıklamanın ulaştığı yer

Dördüncü okumada hem aritmetik uzunluk toplamı hem analitik Gm nesnesi formülle ifade edilebilir. Gchi ile logaritmik türev arasındaki dönüşüm ve CoreAtH'nin tüketildiği iki ara adım da görünür. Galois/theta/geometri kuruluşunun tümü, CoreAtH alanlarının üreticileri ve Cauchy/dikotomi/kutup asimptotiği hâlâ açık kalır. 400 tahmininin tamamı ve 401'in optimalitesi konusunda bu tur ilerleme yoktur. Yeni bir Lean derlemesi veya export denetimi yapılmadı. Açıklar *(yayımlanmadı)*
