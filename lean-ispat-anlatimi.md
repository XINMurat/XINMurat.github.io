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
  if that page changes, update the badges here. Step 5 facts: lean-reader/kisa/moduller/tur-6 §1.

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
    <p><strong>Where we are going.</strong> The Riemann hypothesis says that the zeros of the
    zeta function in the critical strip have real part ½. The route described here first tries
    to show that there are no zeros to the right of ½. It does this not by computing zeros, but by
    bounding a particular deviation in the distribution of primes. The rest of the page shows
    where that bound comes from.</p>
    <p class="canon">This page is not a proof and does not assess the proof. How the
    reading was done and tested: <a href="/case-study-lean-reader.html#en">the case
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
      <li><span class="badge b-ill">illustration</span> <span class="badge b-ill">model</span> A small example, or a simplified picture or interpretation, written for this page; not part of the proof.</li>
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
    <p class="status">Why the zero matters: 0 is divisible by everything, so no positive lower
    bound on size can be obtained. Every version of this argument has to show its object is not zero.</p>
  </div>
</section>

<section class="block">
  <div class="wrap">
    <h2 class="q">1½ · From one number to a volume <span class="badge b-ill">illustration</span></h2>
    <p>Take two integer vectors u = (a, b) and v = (c, d). The parallelogram they span has area</p>
    <span class="math">area = |ad − bc|</span>
    <p>If the vectors are independent, this number is not zero; since it is an integer, it is at
    least 1. On the other hand, if the vectors are short, the area cannot be large. So the
    lower-bound/upper-bound comparison from step 1 moves from a single integer to the volume of a
    family of objects: independence plays the role of "not zero", the determinant plays the role of N.</p>
    <p class="status">This is only an illustration. The proof uses a more elaborate structure (step 2),
    but the same four notions meet there: independence, non-vanishing, determinant, volume.</p>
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
    <p>A schematic version <span class="badge b-ill">model</span>: let A be the common main term, R the remainder
    we want to bound, E the error terms of the size estimate. Repeating the construction m times, the
    divisibility side picks up R m times:</p>
    <span class="math">A + m·R  ≤  log V  ≤  A + E   ⟹   m·R ≤ E   ⟹   R ≤ E / m</span>
    <p>This is not the actual inequality written out; it shows how the common main term cancels and why
    1/m appears in step 4. In the source the inequality reads m · rem ≤ f · a · log⁵ b
    (<code>MainInequality.lean</code>).</p>
    <p>This is the turning point: a comparison about special objects becomes an inequality about primes.
    The shorter version itself names the tradition: its main-inequality file cites Bombieri 1973,
    the Stepanov–Bombieri method for curves over finite fields.</p>
    <p class="status">The main-inequality file was translated and checked blind, step by step:
    no wrong step found. <a href="/lean-reader/kisa/matematik/ispatlar/ana-esitsizlik/SONUC.html">Record</a>.</p>
  </div>
</section>

<section class="block">
  <div class="wrap">
    <h2 class="q">4 · Why does ½ come out? <span class="badge b-body">body read</span></h2>
    <p>In the calculation traced from the source, one key term of the bound contains 1/m, and m is
    chosen with √x ≤ m ≤ 2√x. These two facts explain the factor x<sup>−1/2</sup>:</p>
    <span class="math">1/m  ≤  1/√x  =  x<sup>−1/2</sup></span>
    <p>With the other terms controlled, the normalized remainder is at most x<sup>−1/2+ε</sup>
    (<a href="/lean-reader/kisa/moduller/yarim-uss-turetimi.html">note</a>, <code>OneSidedBound.lean</code>).</p>
    <p class="status"><strong>Calculation and reason are different things.</strong> "Linear gain balanced
    against quadratic cost" is a model that makes this choice plausible <span class="badge b-ill">model</span>. Why exactly this scale is chosen, given all the
    conditions, and which condition a larger m would break, has <span class="badge b-open">not been traced</span>.
    In the original the chain length m ≈ x<sup>(1/2−ε/16)</sup> was read; how its exponents are derived was
    not. The toy model in
    <a href="https://github.com/XINMurat/sieve-to-spectrum/blob/main/docs/tr/19-deney-tohum11-kazanc-maliyet.md">KS-11</a>
    shows the arithmetic of the balance, not the proof's error terms.</p>
  </div>
</section>

<section class="block">
  <div class="wrap">
    <h2 class="q">5 · How can a bound on primes speak about zeros?</h2>
    <p>The distribution of primes and L-functions are tied together by analytic transforms.
    The criterion used here (in Landau's tradition) is one-sided: an <em>upper</em> bound alone is
    enough to rule out zeros to the right of a line.</p>
    <p><strong>What is bounded.</strong> Not the error in π(x). The source bounds a weighted, normalized
    remainder R(x): a sum of Λ(n)·(1 − (n/d)) over n ≤ x with n ≡ 1 (mod q₀), each term weighted by
    (1/n − 1/x), minus its expected main term log x / φ(q₀) and a constant. Λ is the usual prime weight
    (log p at prime powers); the factor (1 − (n/d)) uses the auxiliary prime d below.</p>
    <p>Here (n/d) is <strong>not division</strong>. It is the Legendre symbol: it is 0 if d divides n;
    if d does not divide n, it is 1 when n is a square modulo d, and −1 otherwise. So 1 − (n/d) is 1, 0
    or 2, never negative.
    The <em>weights</em> in the sum are non-negative; R(x) itself, after the main term is subtracted, can
    be negative. A one-sided bound only says R(x) cannot be too <em>large</em>; that is all the criterion needs.</p>
    <p><strong>The rule, in one line</strong> (<code>Criterion.lean</code>, for β &gt; ½):</p>
    <p>Under the criterion's conditions (the relevant characters, a suitable auxiliary d and the rest):</p>
    <span class="math">R(x) ≤ x<sup>β−1</sup> for large x  ⟹  no zeros with Re s &gt; β</span>
    <div class="tablewrap">
      <table class="prose">
        <thead><tr><th>Exponent of the normalized remainder</th><th>Region the criterion excludes</th></tr></thead>
        <tbody>
          <tr><td>−1/2 + ε</td><td>Re s &gt; 1/2 + ε</td></tr>
          <tr><td>−1/3 + ε</td><td>Re s &gt; 2/3 + ε</td></tr>
        </tbody>
      </table>
    </div>
    <p>Since step 4 gives the first row for every ε &gt; 0, there are no zeros with Re s &gt; ½. For example,
    suppose a zero had real part 0.51. Choose ε = 0.005: the criterion makes everything right of 0.505
    zero-free, and 0.51 lies there. The same choice works for any point to the right of ½.</p>
    <p><strong>Choosing d.</strong> Among the candidate auxiliary primes, a d is chosen whose twisted
    L-functions have no zero in a fixed box of the complex plane (Re s ≥ β, bounded height). Zero-density
    estimates guarantee that suitable candidates exist. Otherwise a zero of a twisted L-function could
    cancel the <em>contribution</em> that the zero we want to exclude makes to the analytic calculation;
    the zero itself would not disappear, its trace in the calculation would. Positivity alone does not
    prevent such cancellation (<a href="https://github.com/XINMurat/sieve-to-spectrum/blob/main/docs/tr/15-deney-tohum7-pozitiflik-iptal.md">KS-07</a>).</p>
    <p><strong>From the right half to the whole strip.</strong> The functional equation reflects zeros
    across the line Re s = ½. If ρ = β + it is a zero of ζ in the critical strip (0 &lt; Re s &lt; 1), so is</p>
    <span class="math">1 − ρ̄  =  (1 − β) + it</span>
    <p>at the same height, on the other side of the line. For example, if 0.3 + 10i were a zero, 0.7 + 10i
    would have to be one too. So once there are no zeros to the right of ½, there are none to the left
    either: a zero on the left would force one on the right. Only the line itself is left, because the
    reflection of ½ + it is ½ + it.</p>
    <p>Symmetry alone does not prove RH: it allows pairs of zeros off the line that mirror each other.
    The real work of the proof is excluding the right side; symmetry then excludes the left. The trivial
    zeros of ζ at −2, −4, −6, … lie outside the critical strip and are not concerned.</p>
    <p class="status">A precision: for a complex-valued character χ, the reflected zero belongs to
    L(s, χ̄), the L-function of the conjugate character, not to L(s, χ) itself. Since the proof covers
    every character mod q₀, the conclusion is the same. That ζ is the L-function of the trivial character,
    so RH is a special case, is an interpretation in the reading notes, not read from the source.</p>
    <ul class="plain status">
      <li><span class="badge b-body">body read</span> Applying the bound to obtain the criterion's hypothesis and its conclusion (<code>OneSidedBound.lean</code>; <a href="/lean-reader/kisa/matematik/ispatlar/SONUC.html">record</a>).</li>
      <li><span class="badge b-stmt">statement read</span> The criterion itself, the definition of R(x) and the choice of d, from the statement and the file's comments (<code>Criterion.lean</code>).</li>
      <li><span class="badge b-stmt">statement read</span> <code>Main.lean</code> derives the five theorems, RH among them, from the zero-freeness result by the symmetry of the functional equation.</li>
      <li><span class="badge b-open">not read</span> The internal proofs of the analytic lemmas used: Landau's lemma, the zero-density estimate, mean-square and exceptional-zero bounds; and the symmetry derivation in <code>Main.lean</code> itself.</li>
    </ul>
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
          <tr><td>4 · Size against divisibility</td><td>Steps 1, 1½ and 3</td></tr>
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
    <p>0 is divisible by every prime, so divisibility cannot give a positive lower bound on size. The comparison in step 3 needs a nonzero object.</p></details>
    <details class="ans"><summary>If the denominators were not controlled, which step would break?</summary>
    <p>Step 1's "nonzero integer, so at least 1 in size". The number 30/D has a numerator divisible by 30, yet as the denominator D grows it can be as small as we like. Divisibility of the numerator gives no useful lower bound unless the denominator is controlled, so the lower bound in step 3 is lost.</p></details>
    <details class="ans"><summary>Both vectors are nonzero, but one is twice the other. Why does the volume argument fail?</summary>
    <p>They are dependent, so their determinant is 0. The lower bound rests on a nonzero integer; with 0, no positive lower bound can be obtained (step 1½).</p></details>
    <details class="ans"><summary>If the error is of size 1/m and m ≈ x<sup>1/3</sup>, which exponent comes out?</summary>
    <p>x<sup>−1/3</sup>, so β − 1 = −1/3 and β = 2/3. By the rule in step 5, the criterion would then exclude zeros only to the right of Re s = 2/3, not ½. <span class="badge b-ill">illustration</span></p></details>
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
    <p>Full record, scores and limits: <a href="/case-study-lean-reader.html#en">from a map to a reading</a>.</p>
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
    <p><strong>Nereye gidiyoruz.</strong> Riemann hipotezi, zeta fonksiyonunun kritik şeritteki
    sıfırlarının gerçel kısmının ½ olduğunu söyler. Burada anlatılan yol, önce ½'nin sağında sıfır
    bulunamayacağını göstermeye çalışır. Bunu sıfırları doğrudan hesaplayarak değil, asalların
    dağılımındaki belirli bir sapmayı sınırlayarak yapar. Sayfanın geri kalanı bu sınırın nereden
    geldiğini gösteriyor.</p>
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
      <li><span class="badge b-ill">örnek</span> <span class="badge b-ill">model</span> Bu sayfa için yazılmış küçük bir örnek ya da sadeleştirilmiş bir resim veya yorum; ispatın parçası değil.</li>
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
    <p class="status">Sıfır neden önemli: 0 her sayıya bölünür, büyüklüğe pozitif bir alt sınır elde edilemez. Bu argümanın
    her sürümü nesnesinin sıfır olmadığını göstermek zorunda.</p>
  </div>
</section>

<section class="block">
  <div class="wrap">
    <h2 class="q">1½ · Bir sayıdan bir hacme <span class="badge b-ill">örnek</span></h2>
    <p>İki tamsayı vektörü düşünün: u = (a, b) ve v = (c, d). Oluşturdukları paralelkenarın alanı</p>
    <span class="math">alan = |ad − bc|</span>
    <p>Vektörler bağımsızsa bu sayı sıfır değildir; tamsayı olduğu için de en az 1'dir. Öte yandan
    vektörler kısaysa alan fazla büyük olamaz. Böylece 1. adımdaki alt–üst sınır karşılaştırması tek
    bir tamsayıdan bir nesne ailesinin hacmine taşınır: "sıfır değil"in yerini bağımsızlık, N'nin
    yerini determinant alır.</p>
    <p class="status">Bu yalnız açıklayıcı bir örnek. İspat daha gelişmiş bir yapı kullanıyor (2. adım),
    ama orada da aynı dört kavram buluşuyor: bağımsızlık, sıfır olmama, determinant, hacim.</p>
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
    <p>Şematik bir biçimi <span class="badge b-ill">model</span>: A ortak ana terim, R sınırlamak istediğimiz
    kalan, E büyüklük tahmininin hata terimleri olsun. Yapı m kez tekrarlanınca bölünebilirlik tarafı R'yi
    m kez toplar:</p>
    <span class="math">A + m·R  ≤  log V  ≤  A + E   ⟹   m·R ≤ E   ⟹   R ≤ E / m</span>
    <p>Bu gerçek eşitsizliğin birebir yazımı değil; ortak ana terimin nasıl sadeleştiğini ve 4. adımdaki
    1/m'nin neden ortaya çıktığını gösteriyor. Kaynakta eşitsizlik m · rem ≤ f · a · log⁵ b biçiminde
    (<code>MainInequality.lean</code>).</p>
    <p>Dönüm noktası bu: özel nesneler hakkındaki bir karşılaştırma, asallar hakkında bir eşitsizliğe
    dönüşüyor. Kısa sürüm geleneğini kendisi adlandırıyor: ana eşitsizlik dosyası Bombieri 1973'ü,
    yani sonlu cisimler üzerindeki eğriler için Stepanov–Bombieri yöntemini gösteriyor.</p>
    <p class="status">Ana eşitsizlik dosyası çevrildi ve kör olarak adım adım denetlendi: yanlış adım
    bulunmadı. <a href="/lean-reader/kisa/matematik/ispatlar/ana-esitsizlik/SONUC.html">Kayıt</a>.</p>
  </div>
</section>

<section class="block">
  <div class="wrap">
    <h2 class="q">4 · Sonuçta neden ½ çıkıyor? <span class="badge b-body">gövde okundu</span></h2>
    <p>Kaynaktan izlenen hesapta sınırın önemli bir terimi 1/m içeriyor ve m, √x ≤ m ≤ 2√x olacak
    biçimde seçiliyor. Bu iki bilgi x<sup>−1/2</sup> çarpanını açıklıyor:</p>
    <span class="math">1/m  ≤  1/√x  =  x<sup>−1/2</sup></span>
    <p>Diğer terimler de denetlenince normalize kalan en fazla x<sup>−1/2+ε</sup> oluyor
    (<a href="/lean-reader/kisa/moduller/yarim-uss-turetimi.html">not</a>, <code>OneSidedBound.lean</code>).</p>
    <p class="status"><strong>Hesabı bilmek ile gerekçeyi bilmek ayrı şeyler.</strong> "Doğrusal kazanç ile
    karesel maliyetin dengesi" bu seçimi sezdiren bir modeldir <span class="badge b-ill">model</span>.
    Bütün koşullar içinde neden tam bu ölçeğin seçildiği ve daha büyük bir m'nin hangi koşulu bozacağı
    <span class="badge b-open">izlenmedi</span>. Özgünde zincir uzunluğu m ≈ x<sup>(1/2−ε/16)</sup> okundu;
    üslerin nasıl türetildiği okunmadı.
    <a href="https://github.com/XINMurat/sieve-to-spectrum/blob/main/docs/tr/19-deney-tohum11-kazanc-maliyet.md">KS-11</a>'deki
    oyuncak model dengenin aritmetiğini gösteriyor, ispatın hata terimlerini değil.</p>
  </div>
</section>

<section class="block">
  <div class="wrap">
    <h2 class="q">5 · Asallar hakkındaki bir sınır sıfırlar hakkında nasıl konuşabiliyor?</h2>
    <p>Asalların dağılımı ile L-fonksiyonları analitik dönüşümlerle birbirine bağlı. Burada
    kullanılan ölçüt (Landau geleneğinde) tek yönlü: yalnız bir <em>üst</em> sınır, bir doğrunun
    sağındaki sıfırları dışlamaya yetiyor.</p>
    <p><strong>Sınırlanan şey ne?</strong> π(x)'in hatası değil. Kaynak, ağırlıklı ve normalize bir
    R(x) kalanını sınırlıyor: n ≤ x ve n ≡ 1 (mod q₀) için Λ(n)·(1 − (n/d)) terimlerinin, her biri
    (1/n − 1/x) ile ağırlıklanmış toplamından beklenen ana terim log x / φ(q₀) ve bir sabit çıkarılıyor.
    Λ alışılmış asal ağırlığı (asal kuvvetlerinde log p); (1 − (n/d)) çarpanı aşağıdaki yardımcı d
    asalını kullanıyor.</p>
    <p>Buradaki (n/d) <strong>sıradan bölme değil</strong>, Legendre sembolüdür: d, n'yi bölüyorsa 0; bölmüyorsa
    ve n, d modunda bir kareyse 1; kalan durumda −1 değerini alır. Bu yüzden 1 − (n/d) sırasıyla 1, 0 ya da
    2 olur; hiçbir zaman negatif değildir. Negatif olmayan, toplamdaki <em>ağırlıklardır</em>; ana terim
    çıkarıldıktan sonra R(x)'in kendisi negatif olabilir. Tek yönlü sınır yalnız R(x)'in fazla
    <em>büyük</em> olamayacağını söyler; ölçütün ihtiyacı da yalnız budur.</p>
    <p><strong>Kural, tek satırda</strong> (<code>Criterion.lean</code>, β &gt; ½ için):</p>
    <p>İlgili karakterler, uygun yardımcı d ve ölçütün diğer koşulları altında:</p>
    <span class="math">büyük x için R(x) ≤ x<sup>β−1</sup>  ⟹  Re s &gt; β bölgesinde sıfır yok</span>
    <div class="tablewrap">
      <table class="prose">
        <thead><tr><th>Normalize kalanın üssü</th><th>Ölçütün dışladığı bölge</th></tr></thead>
        <tbody>
          <tr><td>−1/2 + ε</td><td>Re s &gt; 1/2 + ε</td></tr>
          <tr><td>−1/3 + ε</td><td>Re s &gt; 2/3 + ε</td></tr>
        </tbody>
      </table>
    </div>
    <p>4. adım ilk satırı her ε &gt; 0 için verdiğinden, Re s &gt; ½ bölgesinde sıfır yok. Örneğin gerçel
    kısmı 0,51 olan bir sıfır bulunduğunu varsayalım. ε = 0,005 seçilirse ölçüt 0,505'in sağını sıfırsız
    kılar; 0,51 de bu bölgededir. Aynı seçim ½'nin sağındaki her nokta için yapılabilir.</p>
    <p><strong>d'nin seçimi.</strong> Aday yardımcı asallar arasından, ilgili bükülmüş
    L-fonksiyonlarının karmaşık düzlemde belirlenmiş bir kutuda (Re s ≥ β, sınırlı yükseklik) sıfırı
    bulunmayan bir d seçiliyor. Sıfır yoğunluğu tahminleri uygun adayların bulunduğunu sağlıyor. Aksi
    halde bükülmüş bir L-fonksiyonunun sıfırı, dışlamak istediğimiz sıfırın analitik hesapta oluşturduğu
    <em>katkıyı</em> iptal edebilirdi; sıfırın kendisi ortadan kalkmaz, hesaptaki izi kaybolurdu.
    Pozitiflik tek başına bu iptali önlemiyor
    (<a href="https://github.com/XINMurat/sieve-to-spectrum/blob/main/docs/tr/15-deney-tohum7-pozitiflik-iptal.md">KS-07</a>).</p>
    <p><strong>Sağ yarıdan bütün şeride.</strong> Fonksiyonel denklem sıfırları Re s = ½ doğrusuna göre
    yansıtır. ρ = β + it, ζ'nin kritik şeritteki (0 &lt; Re s &lt; 1) bir sıfırıysa</p>
    <span class="math">1 − ρ̄  =  (1 − β) + it</span>
    <p>de sıfırdır; aynı yükseklikte, doğrunun öbür yanında. Örneğin 0,3 + 10i bir sıfır olsaydı, 0,7 + 10i
    de sıfır olmak zorundaydı. Dolayısıyla ½'nin sağında sıfır yoksa solunda da yoktur: soldaki bir sıfır,
    sağda dışlanmış bir sıfırı zorunlu kılardı. Geriye yalnız doğrunun kendisi kalır, çünkü ½ + it'nin
    yansıması yine ½ + it'dir.</p>
    <p>Simetri tek başına RH'yi ispatlamaz: doğrunun dışında, birbirinin yansıması olan sıfır çiftlerine izin
    verir. İspatın asıl işi sağ taraftaki sıfırları dışlamak; simetri bundan sonra sol tarafı da dışlıyor.
    ζ'nin −2, −4, −6, … noktalarındaki aşikâr sıfırları kritik şeridin dışındadır; bu sonuç onları
    kapsamaz.</p>
    <p class="status">Bir kesinlik notu: karmaşık değerli bir χ karakteri için yansıyan sıfır L(s, χ)'nin
    değil, eşlenik karakterin L(s, χ̄) fonksiyonunun sıfırıdır. İspat mod q₀'daki her karakteri kapsadığı
    için sonuç değişmez. ζ'nin aşikâr karakterin L-fonksiyonu olduğu, dolayısıyla RH'nin özel bir durum
    olduğu bilgisi okuma notlarında bir yorum; kaynaktan okunmadı.</p>
    <ul class="plain status">
      <li><span class="badge b-body">gövde okundu</span> Sınırın ölçütün hipotezine uygulanması ve sonucu (<code>OneSidedBound.lean</code>; <a href="/lean-reader/kisa/matematik/ispatlar/SONUC.html">kayıt</a>).</li>
      <li><span class="badge b-stmt">önerme okundu</span> Ölçütün kendisi, R(x)'in tanımı ve d'nin seçimi; önermeden ve dosya yorumlarından (<code>Criterion.lean</code>).</li>
      <li><span class="badge b-stmt">önerme okundu</span> <code>Main.lean</code>, RH dahil beş teoremi sıfırsızlık sonucundan fonksiyonel denklemin simetrisiyle türetiyor.</li>
      <li><span class="badge b-open">okunmadı</span> Kullanılan analitik lemmaların iç ispatları: Landau lemması, sıfır yoğunluğu tahmini, ortalama kare ve istisnai sıfır sınırları; ve <code>Main.lean</code>'deki simetri türetmesinin kendisi.</li>
    </ul>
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
          <tr><td>4 · Büyüklüğe karşı bölünebilirlik</td><td>Adım 1, 1½ ve 3</td></tr>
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
    <p>0 her asala bölünür; bölünebilirlikten büyüklüğe pozitif bir alt sınır elde edilemez. Adım 3'teki karşılaştırma sıfırdan farklı bir nesne gerektirir.</p></details>
    <details class="ans"><summary>Paydalar denetlenmeseydi hangi adım bozulurdu?</summary>
    <p>Adım 1'deki "sıfırdan farklı tamsayı, o halde büyüklüğü en az 1". Payı 30'a bölünen 30/D sayısı, payda D büyüdükçe istediğimiz kadar küçük olabilir. Payda denetlenmeden paydaki bölünebilirlik büyüklüğe yararlı bir alt sınır vermez; adım 3'teki alt sınır kaybolur.</p></details>
    <details class="ans"><summary>İki vektör de sıfırdan farklı, ama biri ötekinin iki katı. Hacim argümanı neden çalışmaz?</summary>
    <p>Bağımlıdırlar, determinantları 0'dır. Alt sınır sıfırdan farklı bir tamsayıya dayanıyor; 0 ile pozitif bir alt sınır elde edilemez (adım 1½).</p></details>
    <details class="ans"><summary>Hata 1/m ölçeğindeyse ve m ≈ x<sup>1/3</sup> seçilirse hangi üs çıkar?</summary>
    <p>x<sup>−1/3</sup>; yani β − 1 = −1/3 ve β = 2/3. 5. adımdaki kurala göre ölçüt o zaman sıfırları ½'nin değil, yalnız Re s = 2/3'ün sağında dışlardı. <span class="badge b-ill">örnek</span></p></details>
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
