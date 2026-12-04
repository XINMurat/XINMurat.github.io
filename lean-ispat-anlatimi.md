---
layout: default
title: "What the reading of the Lean proof shows"
description: "A plain-language account of what reading a published Lean proof revealed about how its argument is built: divisibility against size, an inequality about primes, a square-root exponent, and the step to zero-freeness. Every step says how much of it was actually read in the source. This page is not a proof and does not assess correctness."
lang: en
---

<!--
  Two panes, one content model, same depth in both languages.

  SCOPE NOTE: this page explains what a READING of the Lean source found.
  It is not a proof, it does not claim the proof is correct, and every step
  carries a reading-status badge. Facts and status are taken from
  case-study-lean-reader.md ("Where things stand", "One skeleton", step 11-13);
  if that page changes, update the badges here.

  The worked examples (30 | N, the m-exponent arithmetic) are illustrations,
  marked as such; they are not parts of the proof.
-->

<style>
.badge{display:inline-block;font-family:var(--mono);font-size:.72rem;letter-spacing:.03em;
  padding:.12rem .5rem;border-radius:999px;border:1px solid var(--line);vertical-align:.12em;margin-left:.35rem;white-space:nowrap}
.b-body{color:var(--accent-2);border-color:var(--accent-2)}
.b-stmt{color:var(--accent-4);border-color:var(--accent-4)}
.b-open{color:var(--accent);border-color:var(--accent)}
.b-ill{color:var(--ink-faint)}
.q{font-size:1.25rem;margin-top:2.4rem}
.math{display:block;margin:.9rem 0;padding:.6rem 1rem;background:var(--bg-soft);border-radius:6px;font-family:var(--mono);font-size:.95rem;overflow-x:auto;white-space:nowrap}
.status{font-size:.92rem;color:var(--ink-soft);border-left:3px solid var(--line);padding:.1rem 0 .1rem .9rem;margin:1rem 0}
.road{font-family:var(--mono);font-size:.9rem;line-height:1.9}
details.ans{margin:.6rem 0;padding:.5rem .9rem;border:1px solid var(--line);border-radius:6px;background:var(--card)}
details.ans summary{cursor:pointer;font-weight:600}
</style>

<div id="pane-en" lang="en">

<section class="hero">
  <div class="wrap">
    <h1>What the reading of the Lean proof shows</h1>
    <p class="lede">A Lean proof of the Riemann hypothesis was published in two
    versions. We did not check whether it is correct; we read it. This page tells,
    in order, what that reading found about <em>how the argument is built</em>, and
    next to every step it says how much of that step was actually read.</p>
    <p class="canon">This page is not a proof and does not assess the proof. How the
    reading was done and tested: <a href="/case-study-lean-reader.html">the case
    study</a>.</p>
  </div>
</section>

<section class="block">
  <div class="wrap">
    <h2>How to read the badges</h2>
    <ul class="plain">
      <li><span class="badge b-body">body read</span> The proof body in Lean was translated to mathematics and checked step by step.</li>
      <li><span class="badge b-stmt">statement read</span> What the step claims, and where it goes, was read; the proof behind it was not.</li>
      <li><span class="badge b-open">not read</span> The step exists in the source but this reading did not open it.</li>
      <li><span class="badge b-ill">illustration</span> A small example written for this page; not part of the proof.</li>
    </ul>
    <p>The read part is small: about 1,000 lines of proof bodies out of roughly
    477,000 in the shorter version (0.2%). What was read was explained faithfully;
    most of the proof was not read.</p>
  </div>
</section>

<section class="block">
  <div class="wrap">
    <h2 class="q">1 · How small and how divisible can a number be at once? <span class="badge b-ill">illustration</span></h2>
    <p>Take a nonzero integer N divisible by 2, 3 and 5. Then it is at least 30 in size:</p>
    <span class="math">30 | N and N ≠ 0  ⟹  |N| ≥ 30</span>
    <p>If some other calculation says |N| &lt; 30, both cannot be true. Two kinds of
    information meet: divisibility gives a <em>lower</em> bound on size, a size estimate gives an <em>upper</em> bound.</p>
    <p>With distinct primes p₁, …, p<sub>k</sub> all dividing N, taking logarithms turns the product into a sum:</p>
    <span class="math">log p₁ + … + log p<sub>k</sub>  ≤  log |N|</span>
    <p>So bounding the size of one object bounds a weighted sum over the primes that divide it.
    This is a classical idea: Chebyshev used it with C(2n, n), which every prime in (n, 2n]
    divides and which is below 4<sup>n</sup>
    (<a href="https://github.com/XINMurat/sieve-to-spectrum/blob/main/docs/tr/17-deney-tohum9-chebyshev-ilkesi.md">checked in KS-09</a>).</p>
    <p class="status">Why the zero matters: 0 is divisible by everything, so the lower bound
    disappears. Every version of this argument has to show its object is not zero.</p>
  </div>
</section>

<section class="block">
  <div class="wrap">
    <h2 class="q">2 · What does the proof put in place of N? <span class="badge b-stmt">statement read</span></h2>
    <p>Instead of one integer, it builds special forms from theta functions over an
    auxiliary quadratic field. Their derivatives are forced to be divisible by certain primes.
    Two difficulties appear at once:</p>
    <ul>
      <li><strong>What if the objects repeat each other?</strong> There must be enough independent ones. A <em>second-moment</em> argument supplies them (Theorem B).</li>
      <li><strong>What if the denominators are large?</strong> "Nonzero integer ⟹ at least 1 in size" fails for arbitrary fractions. The denominators must be controlled. This is where Galois representations and Selmer groups enter (Theorem C).</li>
    </ul>
    <p class="status">Read: the statements of Theorems A, B, C and where Galois enters (only into C, through the choice of twists). The Theorem C file and the file that builds the twists were read to the body.
    <span class="badge b-open">not read</span> the Selmer count, the Sha bound and the Galois-representation files. The shorter version proves several "known results" only in weaker forms; nobody has checked these against the literature.</p>
  </div>
</section>

<section class="block">
  <div class="wrap">
    <h2 class="q">3 · What happens when the two calculations meet? <span class="badge b-body">body read</span></h2>
    <p>The volume of the same family of forms is bounded two ways: from above by analytic size
    estimates, from below by divisibility. When the two are compared, the huge main term cancels;
    it is never computed. What remains is the <strong>main inequality</strong>: an upper bound on
    the error in counting primes.</p>
    <p>This is the turning point: a comparison about special objects becomes an inequality about primes.
    The shorter version itself names the tradition: its main-inequality file cites Bombieri 1973,
    the Stepanov–Bombieri method for curves over finite fields.</p>
    <p class="status">The main-inequality file was translated and checked blind, step by step:
    no wrong step found. <a href="/lean-reader/kisa/matematik/ispatlar/ana-esitsizlik/SONUC.html">Record</a>.</p>
  </div>
</section>

<section class="block">
  <div class="wrap">
    <h2 class="q">4 · Why does ½ come out? <span class="badge b-body">computed in the short version</span></h2>
    <p>The construction is repeated m times. The gain grows linearly with m, the cost quadratically.
    One key term of the bound behaves like 1/m. Choosing m around √x:</p>
    <span class="math">1/m  ≲  1/√x  =  x<sup>−1/2</sup></span>
    <p>With the other terms controlled, the normalized error is at most x<sup>−1/2+ε</sup>.</p>
    <p class="status">Computed from the source in the shorter version (m ≥ √x, log b ≈ x<sup>ε</sup>;
    <a href="/lean-reader/kisa/moduller/yarim-uss-turetimi.html">note</a>). In the original the chain length
    m ≈ x<sup>(1/2−ε/16)</sup> was read; how its exponents are derived was <span class="badge b-open">not read</span>.
    Why a larger m cannot satisfy all conditions is not yet fully explained. The toy model in
    <a href="https://github.com/XINMurat/sieve-to-spectrum/blob/main/docs/tr/19-deney-tohum11-kazanc-maliyet.md">KS-11</a>
    shows the arithmetic, not the proof's error terms.</p>
  </div>
</section>

<section class="block">
  <div class="wrap">
    <h2 class="q">5 · How can a bound on primes speak about zeros? <span class="badge b-body">body read</span></h2>
    <p>The distribution of primes and L-functions are tied together by analytic transforms.
    The criterion used here (Landau's) is one-sided: an <em>upper</em> bound on the prime-counting
    error is already enough to rule out zeros to the right of a line. A square-root-scale bound rules
    them out to the right of Re s = ½.</p>
    <p>The auxiliary field is chosen carefully at this stage too: the zeros of the extra L-functions it
    brings must not cancel the zero we want to exclude. So d is picked from a box where most d have no
    zeros (a zero-density choice). Positivity alone does not prevent cancellation
    (<a href="https://github.com/XINMurat/sieve-to-spectrum/blob/main/docs/tr/15-deney-tohum7-pozitiflik-iptal.md">KS-07</a>).</p>
    <p>Finally the functional equation is symmetric about Re s = ½: a zero on the left would have a mirror image on the right, which is already excluded.</p>
    <p class="status">The one-sided criterion file was read to the body
    (<a href="/lean-reader/kisa/matematik/ispatlar/SONUC.html">record</a>). The zero-free box was read in the
    original (<code>PairGood</code>, <code>pair_share</code>) at statement level.
    <span class="badge b-open">not read</span> the Landau lemmas, mean-square and exceptional-zero bounds behind it.</p>
  </div>
</section>

<section class="block">
  <div class="wrap">
    <h2>The road, and the six ideas on it</h2>
    <p class="road">divisibility → size comparison → bound on primes → zero-freeness → critical line</p>
    <div class="tablewrap">
      <table class="prose">
        <colgroup><col style="width:38%"><col></colgroup>
        <thead><tr><th>Idea</th><th>Where you met it on this page</th></tr></thead>
        <tbody>
          <tr><td>1 · A one-sided bound is enough</td><td>Step 5</td></tr>
          <tr><td>2 · Auxiliary quadratic field, d chosen by zero density</td><td>Steps 2 and 5</td></tr>
          <tr><td>3 · Forced divisibility</td><td>Steps 1 and 2</td></tr>
          <tr><td>4 · Size against divisibility</td><td>Steps 1 and 3</td></tr>
          <tr><td>5 · Iteration and the square root</td><td>Step 4</td></tr>
          <tr><td>6 · Supporting guarantees (second moment; Galois, Selmer)</td><td>Step 2</td></tr>
        </tbody>
      </table>
    </div>
    <p>These six ideas were tested on model readers who saw no names from either proof (12/12 and 11/12). No human reader has tried them yet.</p>
  </div>
</section>

<section class="block">
  <div class="wrap">
    <h2>Check yourself</h2>
    <p>If you can answer these in your own words, you have the reasons, not just the names.</p>
    <details class="ans"><summary>If the object is zero, why does the divisibility argument fail?</summary>
    <p>0 is divisible by every prime, so divisibility gives no lower bound on size. The comparison in step 3 needs a nonzero object.</p></details>
    <details class="ans"><summary>If the denominators were not controlled, which step would break?</summary>
    <p>Step 1's "nonzero integer, so at least 1 in size". A fraction can be divisible by many primes and still be tiny, so the lower bound in step 3 is lost.</p></details>
    <details class="ans"><summary>If the error is of size 1/m and m ≈ x<sup>1/3</sup>, which exponent comes out?</summary>
    <p>x<sup>−1/3</sup>. The one-sided criterion would then exclude zeros only to the right of Re s = 2/3, not ½. <span class="badge b-ill">illustration</span></p></details>
  </div>
</section>

<section class="block">
  <div class="wrap">
    <h2>What this page cannot tell you</h2>
    <ul class="plain">
      <li><strong>Whether the proof is correct.</strong> The reading explains structure; it does not verify it.</li>
      <li><strong>Most of the proof.</strong> About 0.2% of the shorter version was read to the body.</li>
      <li><strong>Independence.</strong> Both versions were made with model help, one from the other.</li>
    </ul>
    <p>Full record, scores and limits: <a href="/case-study-lean-reader.html">from a map to a reading</a>.</p>
  </div>
</section>

</div>

<div id="pane-tr" lang="tr" class="pane-init">

<section class="hero">
  <div class="wrap">
    <h1>Lean ispatının okunmasından çıkanlar</h1>
    <p class="lede">Riemann hipotezi için bir Lean ispatı iki sürüm halinde yayımlandı.
    Doğru olup olmadığını denetlemedik; okuduk. Bu sayfa, bu okumanın argümanın
    <em>nasıl kurulduğu</em> hakkında bulduklarını sırayla anlatıyor ve her adımın
    yanında o adımın gerçekte ne kadarının okunduğunu söylüyor.</p>
    <p class="canon">Bu sayfa bir ispat değil ve ispatı değerlendirmiyor. Okumanın
    nasıl yapıldığı ve sınandığı: <a href="/case-study-lean-reader.html#tr">vaka çalışması</a>.</p>
  </div>
</section>

<section class="block">
  <div class="wrap">
    <h2>Rozetler nasıl okunur</h2>
    <ul class="plain">
      <li><span class="badge b-body">gövde okundu</span> Lean'deki ispat gövdesi matematiğe çevrildi ve adım adım denetlendi.</li>
      <li><span class="badge b-stmt">önerme okundu</span> Adımın ne iddia ettiği ve nereye bağlandığı okundu; arkasındaki ispat okunmadı.</li>
      <li><span class="badge b-open">okunmadı</span> Adım kaynakta var, bu okuma onu açmadı.</li>
      <li><span class="badge b-ill">örnek</span> Bu sayfa için yazılmış küçük bir örnek; ispatın parçası değil.</li>
    </ul>
    <p>Okunan kısım küçük: kısa sürümdeki yaklaşık 477.000 satırın yaklaşık 1.000
    satırlık ispat gövdesi (%0,2). Okunan yer sadakatle açıklandı; ispatın çoğu okunmadı.</p>
  </div>
</section>

<section class="block">
  <div class="wrap">
    <h2 class="q">1 · Bir sayı aynı anda ne kadar küçük ve ne kadar bölünebilir olabilir? <span class="badge b-ill">örnek</span></h2>
    <p>2'ye, 3'e ve 5'e bölünen sıfırdan farklı bir N tamsayısı en az 30 büyüklüğündedir:</p>
    <span class="math">30 | N ve N ≠ 0  ⟹  |N| ≥ 30</span>
    <p>Başka bir hesap |N| &lt; 30 diyorsa, ikisi birden doğru olamaz. İki tür bilgi
    karşılaşıyor: bölünebilirlik büyüklüğe <em>alttan</em>, büyüklük hesabı <em>üstten</em> sınır koyuyor.</p>
    <p>N'yi farklı p₁, …, p<sub>k</sub> asallarının hepsi bölüyorsa, logaritma çarpımı toplama çevirir:</p>
    <span class="math">log p₁ + … + log p<sub>k</sub>  ≤  log |N|</span>
    <p>Böylece tek bir nesnenin büyüklüğünü sınırlamak, onu bölen asalların ağırlıklı toplamını
    sınırlamak olur. Bu klasik bir fikir: Chebyshev bunu C(2n, n) ile kullandı; (n, 2n]
    aralığındaki her asal onu böler ve o 4<sup>n</sup>'den küçüktür
    (<a href="https://github.com/XINMurat/sieve-to-spectrum/blob/main/docs/tr/17-deney-tohum9-chebyshev-ilkesi.md">KS-09'da sınandı</a>).</p>
    <p class="status">Sıfır neden önemli: 0 her sayıya bölünür, alt sınır kaybolur. Bu argümanın
    her sürümü nesnesinin sıfır olmadığını göstermek zorunda.</p>
  </div>
</section>

<section class="block">
  <div class="wrap">
    <h2 class="q">2 · İspat N'nin yerine ne koyuyor? <span class="badge b-stmt">önerme okundu</span></h2>
    <p>Tek bir tamsayı yerine, yardımcı bir kuadratik cisimde theta fonksiyonlarından özel formlar
    kuruyor. Bu formların türevleri belirli asallara bölünmek zorunda. Hemen iki güçlük çıkıyor:</p>
    <ul>
      <li><strong>Ya nesneler birbirinin tekrarıysa?</strong> Yeterince bağımsız nesne gerekiyor. Bunu bir <em>ikinci moment</em> argümanı sağlıyor (Teorem B).</li>
      <li><strong>Ya paydalar büyükse?</strong> "Sıfırdan farklı tamsayı ⟹ büyüklüğü en az 1" kesirler için geçerli değil. Paydaların denetlenmesi gerekiyor. Galois temsilleri ve Selmer grupları burada giriyor (Teorem C).</li>
    </ul>
    <p class="status">Okunan: A, B, C teoremlerinin önermeleri ve Galois tarafının nereye girdiği (yalnız C'ye, bükmelerin seçimiyle). Teorem C dosyası ve bükmeleri kuran dosya gövdesine kadar okundu.
    <span class="badge b-open">okunmadı</span> Selmer sayımı, Sha sınırı ve Galois temsillerinin dosyaları. Kısa sürüm bazı "bilinen sonuçları" yalnız daha zayıf biçimde kanıtlıyor; bunlar literatürle karşılaştırılmadı.</p>
  </div>
</section>

<section class="block">
  <div class="wrap">
    <h2 class="q">3 · İki hesap karşılaşınca ne elde ediliyor? <span class="badge b-body">gövde okundu</span></h2>
    <p>Aynı form ailesinin hacmi iki yoldan sınırlanıyor: yukarıdan analitik büyüklük tahminleriyle,
    aşağıdan bölünebilirlikle. İkisi karşılaştırılınca dev ana terim sadeleşiyor, hiç hesaplanmıyor.
    Geriye <strong>ana eşitsizlik</strong> kalıyor: asal saymadaki hataya bir üst sınır.</p>
    <p>Dönüm noktası bu: özel nesneler hakkındaki bir karşılaştırma, asallar hakkında bir eşitsizliğe
    dönüşüyor. Kısa sürüm geleneğini kendisi adlandırıyor: ana eşitsizlik dosyası Bombieri 1973'ü,
    yani sonlu cisimler üzerindeki eğriler için Stepanov–Bombieri yöntemini gösteriyor.</p>
    <p class="status">Ana eşitsizlik dosyası çevrildi ve kör olarak adım adım denetlendi: yanlış adım
    bulunmadı. <a href="/lean-reader/kisa/matematik/ispatlar/ana-esitsizlik/SONUC.html">Kayıt</a>.</p>
  </div>
</section>

<section class="block">
  <div class="wrap">
    <h2 class="q">4 · Sonuçta neden ½ çıkıyor? <span class="badge b-body">kısa sürümde hesaplandı</span></h2>
    <p>Yapı m kez tekrarlanıyor. Kazanç m ile doğrusal, maliyet karesel büyüyor. Sınırın önemli
    bir terimi 1/m gibi davranıyor. m yaklaşık √x seçilince:</p>
    <span class="math">1/m  ≲  1/√x  =  x<sup>−1/2</sup></span>
    <p>Diğer terimler de denetlenince normalize hata en fazla x<sup>−1/2+ε</sup> oluyor.</p>
    <p class="status">Kısa sürümde kaynaktan hesaplandı (m ≥ √x, log b ≈ x<sup>ε</sup>;
    <a href="/lean-reader/kisa/moduller/yarim-uss-turetimi.html">not</a>). Özgünde zincir uzunluğu
    m ≈ x<sup>(1/2−ε/16)</sup> okundu; üslerin nasıl türetildiği <span class="badge b-open">okunmadı</span>.
    Daha büyük bir m'nin neden bütün koşullarla bağdaşmadığı henüz tam açıklanmadı.
    <a href="https://github.com/XINMurat/sieve-to-spectrum/blob/main/docs/tr/19-deney-tohum11-kazanc-maliyet.md">KS-11</a>'deki
    oyuncak model aritmetiği gösteriyor, ispatın hata terimlerini değil.</p>
  </div>
</section>

<section class="block">
  <div class="wrap">
    <h2 class="q">5 · Asallar hakkındaki bir sınır sıfırlar hakkında nasıl konuşabiliyor? <span class="badge b-body">gövde okundu</span></h2>
    <p>Asalların dağılımı ile L-fonksiyonları analitik dönüşümlerle birbirine bağlı. Burada
    kullanılan ölçüt (Landau'nunki) tek yönlü: asal sayma hatasına bir <em>üst</em> sınır, bir
    doğrunun sağındaki sıfırları dışlamaya zaten yetiyor. Karekök ölçeğindeki bir sınır onları
    Re s = ½'nin sağında dışlıyor.</p>
    <p>Yardımcı cisim bu aşamada da dikkatle seçiliyor: getirdiği ek L-fonksiyonlarının sıfırları,
    dışlamak istediğimiz sıfırı iptal etmemeli. Bu yüzden d, çoğu d'nin sıfırı olmadığı bir kutudan
    seçiliyor (sıfır yoğunluğu seçimi). Pozitiflik tek başına iptali önlemiyor
    (<a href="https://github.com/XINMurat/sieve-to-spectrum/blob/main/docs/tr/15-deney-tohum7-pozitiflik-iptal.md">KS-07</a>).</p>
    <p>Son olarak fonksiyonel denklem Re s = ½'ye göre simetrik: soldaki bir sıfırın sağda, zaten dışlanmış bir yansıması olurdu.</p>
    <p class="status">Tek yönlü ölçüt dosyası gövdesine kadar okundu
    (<a href="/lean-reader/kisa/matematik/ispatlar/SONUC.html">kayıt</a>). Sıfırsız kutu özgünde
    önerme düzeyinde okundu (<code>PairGood</code>, <code>pair_share</code>).
    <span class="badge b-open">okunmadı</span> arkasındaki Landau lemmaları, ortalama kare ve istisnai sıfır sınırları.</p>
  </div>
</section>

<section class="block">
  <div class="wrap">
    <h2>Yol ve üzerindeki altı fikir</h2>
    <p class="road">bölünebilirlik → büyüklük karşılaştırması → asallara sınır → sıfırsızlık → kritik doğru</p>
    <div class="tablewrap">
      <table class="prose">
        <colgroup><col style="width:38%"><col></colgroup>
        <thead><tr><th>Fikir</th><th>Bu sayfada nerede karşılaştınız</th></tr></thead>
        <tbody>
          <tr><td>1 · Tek yönlü sınır yeter</td><td>Adım 5</td></tr>
          <tr><td>2 · Yardımcı kuadratik cisim, sıfır yoğunluğuyla seçilen d</td><td>Adım 2 ve 5</td></tr>
          <tr><td>3 · Zorunlu bölünebilirlik</td><td>Adım 1 ve 2</td></tr>
          <tr><td>4 · Büyüklüğe karşı bölünebilirlik</td><td>Adım 1 ve 3</td></tr>
          <tr><td>5 · Yineleme ve karekök</td><td>Adım 4</td></tr>
          <tr><td>6 · Yardımcı garantiler (ikinci moment; Galois, Selmer)</td><td>Adım 2</td></tr>
        </tbody>
      </table>
    </div>
    <p>Bu altı fikir, iki ispattan hiçbir ad görmeyen model okuyucularla sınandı (12/12 ve 11/12). Henüz hiçbir insan okuyucu denemedi.</p>
  </div>
</section>

<section class="block">
  <div class="wrap">
    <h2>Kendinizi sınayın</h2>
    <p>Bunları kendi cümlelerinizle cevaplayabiliyorsanız, yalnız adları değil nedenleri de biliyorsunuz.</p>
    <details class="ans"><summary>Nesne sıfır olursa bölünebilirlik argümanı neden işe yaramaz?</summary>
    <p>0 her asala bölünür; bölünebilirlik büyüklüğe hiçbir alt sınır vermez. Adım 3'teki karşılaştırma sıfırdan farklı bir nesne gerektirir.</p></details>
    <details class="ans"><summary>Paydalar denetlenmeseydi hangi adım bozulurdu?</summary>
    <p>Adım 1'deki "sıfırdan farklı tamsayı, o halde büyüklüğü en az 1". Bir kesir pek çok asala bölünüp yine de çok küçük olabilir; adım 3'teki alt sınır kaybolur.</p></details>
    <details class="ans"><summary>Hata 1/m ölçeğindeyse ve m ≈ x<sup>1/3</sup> seçilirse hangi üs çıkar?</summary>
    <p>x<sup>−1/3</sup>. Tek yönlü ölçüt o zaman sıfırları ½'nin değil, yalnız Re s = 2/3'ün sağında dışlardı. <span class="badge b-ill">örnek</span></p></details>
  </div>
</section>

<section class="block">
  <div class="wrap">
    <h2>Bu sayfanın söyleyemedikleri</h2>
    <ul class="plain">
      <li><strong>İspatın doğru olup olmadığı.</strong> Okuma yapıyı açıklıyor, doğrulamıyor.</li>
      <li><strong>İspatın çoğu.</strong> Kısa sürümün yaklaşık %0,2'si gövdesine kadar okundu.</li>
      <li><strong>Bağımsızlık.</strong> İki sürüm de model yardımıyla yapıldı, biri ötekinden.</li>
    </ul>
    <p>Tam kayıt, puanlar ve sınırlar: <a href="/case-study-lean-reader.html#tr">haritadan okumaya</a>.</p>
  </div>
</section>

</div>
