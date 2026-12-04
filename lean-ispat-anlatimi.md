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
details.more{margin:1rem 0;padding:.5rem .9rem;border:1px dashed var(--line);border-radius:6px}
details.more summary{cursor:pointer;color:var(--ink-soft)}
.route{display:flex;flex-wrap:wrap;gap:.5rem;margin:.8rem 0}
.route button{font:inherit;font-size:.9rem;padding:.35rem .9rem;border-radius:999px;border:1px solid var(--line);background:var(--card);color:var(--ink-soft);cursor:pointer}
.route button[aria-pressed="true"]{color:var(--ink);border-color:var(--ink-soft);font-weight:600}
html.quick .deep{display:none}
figure.fig{margin:1.2rem 0}
figure.fig svg{width:100%;height:auto;max-width:640px;display:block}
figure.fig figcaption{font-size:.9rem;color:var(--ink-faint);margin-top:.4rem;max-width:62ch}
.fig .ax{stroke:var(--ink-faint);stroke-width:1;fill:none}
.fig .grid{fill:var(--ink-faint);fill-opacity:.55}
.fig .t{font-size:13px;fill:var(--ink-soft)}
.fig .ts{font-size:11.5px;fill:var(--ink-faint)}
.fig .tb{font-size:13px;fill:var(--ink);font-weight:600}
.fig .vec{stroke:var(--accent-4);stroke-width:2.2;fill:none}
.fig .vec2{stroke:var(--accent);stroke-width:2.2;fill:none}
.fig .par{fill:var(--accent-2);fill-opacity:.18;stroke:var(--accent-2);stroke-width:1}
.fig .lo{stroke:var(--accent-4);stroke-width:2.5}
.fig .hi{stroke:var(--accent);stroke-width:2.5}
.fig .dot{fill:var(--ink)}
.fig .read{stroke:var(--accent-2);stroke-width:2.5;fill:none}
.fig .model{stroke:var(--ink-faint);stroke-width:2;stroke-dasharray:6 5;fill:none}
.fig .band{fill:var(--accent-2);fill-opacity:.12}
.fig .ex{fill:var(--accent-2);fill-opacity:.2}
.fig .half{stroke:var(--ink);stroke-width:2}
.fig .bline{stroke:var(--accent-2);stroke-width:2.5}
.fig .pt{stroke:var(--accent);stroke-width:2;fill:var(--card)}
.fig .pt.in{fill:var(--accent)}
.slider{display:flex;flex-wrap:wrap;align-items:center;gap:.6rem 1rem;margin:.6rem 0}
.slider input[type=range]{flex:1 1 220px;accent-color:var(--accent-2)}
.slider button{font:inherit;font-size:.85rem;padding:.25rem .7rem;border-radius:999px;border:1px solid var(--line);background:var(--card);color:var(--ink-soft);cursor:pointer}
.slider output{font-family:var(--mono);font-size:.92rem;color:var(--ink)}
.readout{font-size:.95rem;color:var(--ink-soft);margin:.3rem 0 0}
figure.strip{margin:1.2rem 0}
figure.strip svg{width:100%;height:auto;max-width:640px;display:block}
figure.strip figcaption{font-size:.9rem;color:var(--ink-faint);margin-top:.4rem}
.strip .ax{stroke:var(--ink-faint);stroke-width:1}
.strip .t{font-size:13px;fill:var(--ink-soft)}
.strip .ts{font-size:11.5px;fill:var(--ink-faint)}
.strip .half{stroke:var(--ink);stroke-width:2}
.strip .right{fill:var(--accent-2);fill-opacity:.16}
.strip .left{fill:var(--accent-4);fill-opacity:.10}
.strip .hl{stroke:var(--accent-4);stroke-opacity:.45;stroke-width:1.2}
.strip .z{fill:var(--card);stroke:var(--accent);stroke-width:2}
.strip .zt{fill:var(--ink-faint)}
.strip .arr{stroke:var(--accent);stroke-width:1.5;fill:none}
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
    <h2>Two ways to read this page</h2>
    <div class="route" role="group" aria-label="Reading route">
      <button type="button" data-route="quick" aria-pressed="false">Quick route</button>
      <button type="button" data-route="full" aria-pressed="true">Full route</button>
    </div>
    <p><strong>Quick route:</strong> the three ideas below, then the steps without their technical
    side notes, and the road at the end. It is enough to tell the strategy in your own words.
    <strong>Full route:</strong> everything, including step 5b and the notes on what was read.</p>
  </div>
</section>

<section class="block" id="en-primer">
  <div class="wrap">
    <h2>Before you start: three ideas <span class="badge b-ill">illustration</span></h2>
    <p class="sub">Skip this if the words "prime counting", "complex plane" and "zero of a function" already mean something to you.</p>
    <h3>1 · Primes are regular on average, irregular in detail</h3>
    <p>Up to x there are roughly x / log x primes. The estimate is good on average but never exact:</p>
    <div class="tablewrap">
      <table class="prose">
        <thead><tr><th>x</th><th>primes up to x</th><th>x / log x</th></tr></thead>
        <tbody>
          <tr><td>1,000</td><td>168</td><td>≈ 145</td></tr>
          <tr><td>1,000,000</td><td>78,498</td><td>≈ 72,382</td></tr>
        </tbody>
      </table>
    </div>
    <p>RH is, among other things, a statement about how large this deviation can be: with a better main
    term, it stays near the scale of √x. "Bounding a deviation in the distribution of primes" means bounding this kind of gap.</p>
    <h3>2 · The complex plane and the critical strip</h3>
    <p>The zeta function takes complex numbers s = σ + it as input. Its interesting zeros lie in a vertical
    strip, 0 &lt; σ &lt; 1. RH says they all lie on the middle line σ = ½. The picture shows the plan of the proof on that strip:</p>
<figure class="strip">
<svg viewBox="0 0 640 330" role="img" aria-label="The critical strip with the line Re s = 1/2, the right half excluded by the bound, the left half by symmetry">
  <defs><marker id="ah-en" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="var(--accent)"/></marker></defs>
  <rect class="left" x="200" y="30" width="180" height="260"/>
  <g><line class="hl" x1="240" y1="30" x2="200" y2="290"/><line class="hl" x1="262" y1="30" x2="222" y2="290"/><line class="hl" x1="284" y1="30" x2="244" y2="290"/><line class="hl" x1="306" y1="30" x2="266" y2="290"/><line class="hl" x1="328" y1="30" x2="288" y2="290"/><line class="hl" x1="350" y1="30" x2="310" y2="290"/><line class="hl" x1="372" y1="30" x2="332" y2="290"/><line class="hl" x1="394" y1="30" x2="354" y2="290"/><line class="hl" x1="416" y1="30" x2="376" y2="290"/></g>
  <rect class="right" x="380" y="30" width="180" height="260"/>
  <line class="ax" x1="40" y1="290" x2="610" y2="290"/>
  <line class="ax" x1="200" y1="30" x2="200" y2="290" stroke-dasharray="3 3"/>
  <line class="ax" x1="560" y1="30" x2="560" y2="290" stroke-dasharray="3 3"/>
  <line class="half" x1="380" y1="30" x2="380" y2="290"/>
  <text class="t" x="200" y="308" text-anchor="middle">0</text>
  <text class="t" x="380" y="308" text-anchor="middle">½</text>
  <text class="t" x="560" y="308" text-anchor="middle">1</text>
  <text class="ts" x="606" y="308" text-anchor="end">Re s</text>
  <text class="t" x="380" y="22" text-anchor="middle">Re s = ½</text>
  <text class="t" x="470" y="60" text-anchor="middle">excluded by the bound</text>
  <text class="ts" x="470" y="76" text-anchor="middle">step 5a</text>
  <text class="t" x="290" y="60" text-anchor="middle">excluded by symmetry</text>
  <text class="ts" x="290" y="76" text-anchor="middle">mirror of the right</text>
  <path class="arr" d="M444,110 C410,88 346,88 316,110" marker-end="url(#ah-en)"/>
  <circle class="z" cx="308" cy="110" r="6"/>
  <circle class="z" cx="452" cy="110" r="6"/>
  <text class="ts" x="308" y="134" text-anchor="middle">0.3 + 10i</text>
  <text class="ts" x="452" y="134" text-anchor="middle">0.7 + 10i</text>
  <text class="ts" x="380" y="84" text-anchor="middle">mirror image</text>
  <circle cx="380" cy="200" r="5" fill="var(--ink)"/>
  <text class="ts" x="390" y="196">on the line:</text>
  <text class="ts" x="390" y="215">its own mirror</text>
  <text class="t" x="290" y="262" text-anchor="middle">critical strip  0 < Re s < 1</text>
  <circle class="zt" cx="70" cy="290" r="4"/><circle class="zt" cx="130" cy="290" r="4"/>
  <text class="ts" x="70" y="308" text-anchor="middle">−4</text>
  <text class="ts" x="130" y="308" text-anchor="middle">−2</text>
  <text class="ts" x="100" y="270" text-anchor="middle">trivial zeros</text>
  <path class="ax" d="M162,284 l6,12 M170,284 l6,12"/>
</svg>
<figcaption>Illustration. The proof bounds the right half (shaded); the functional equation mirrors any zero on the left to the right, so the left goes too. Only the line Re s = ½ remains. The trivial zeros −2, −4, … are outside the strip.</figcaption>
</figure>
    <h3>3 · Why zeros talk about primes</h3>
    <p>A classical formula writes a weighted prime count as its main term plus one wave for each zero ρ.
    The wave of a zero with real part β has size about x<sup>β</sup>. A zero far to the right makes a big
    wave; if all deviations stay below x<sup>½+ε</sup>, no zero can sit to the right of ½ + ε. Step 5a gives
    the one-sided form of this link that the proof actually uses.</p>
  </div>
</section>

<section class="block deep">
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
<figure class="fig">
<svg viewBox="0 0 640 270" role="img" aria-label="Two integer vectors spanning a parallelogram of area 5, and two dependent vectors with area 0">
  <defs><marker id="a1en" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="context-stroke"/></marker></defs>
  <circle class="grid" cx="60" cy="220" r="2"/><circle class="grid" cx="60" cy="180" r="2"/><circle class="grid" cx="60" cy="140" r="2"/><circle class="grid" cx="60" cy="100" r="2"/><circle class="grid" cx="60" cy="60" r="2"/><circle class="grid" cx="100" cy="220" r="2"/><circle class="grid" cx="100" cy="180" r="2"/><circle class="grid" cx="100" cy="140" r="2"/><circle class="grid" cx="100" cy="100" r="2"/><circle class="grid" cx="100" cy="60" r="2"/><circle class="grid" cx="140" cy="220" r="2"/><circle class="grid" cx="140" cy="180" r="2"/><circle class="grid" cx="140" cy="140" r="2"/><circle class="grid" cx="140" cy="100" r="2"/><circle class="grid" cx="140" cy="60" r="2"/><circle class="grid" cx="180" cy="220" r="2"/><circle class="grid" cx="180" cy="180" r="2"/><circle class="grid" cx="180" cy="140" r="2"/><circle class="grid" cx="180" cy="100" r="2"/><circle class="grid" cx="180" cy="60" r="2"/><circle class="grid" cx="220" cy="220" r="2"/><circle class="grid" cx="220" cy="180" r="2"/><circle class="grid" cx="220" cy="140" r="2"/><circle class="grid" cx="220" cy="100" r="2"/><circle class="grid" cx="220" cy="60" r="2"/>
  <polygon class="par" points="60,220 140,180 180,60 100,100"/>
  <line class="vec" x1="60" y1="220" x2="138" y2="181" marker-end="url(#a1en)"/>
  <line class="vec2" x1="60" y1="220" x2="99" y2="103" marker-end="url(#a1en)"/>
  <text class="t" x="146" y="196">u = (2, 1)</text>
  <text class="t" x="20" y="96">v = (1, 3)</text>
  <text class="tb" x="140" y="250" text-anchor="middle">area = |2·3 − 1·1| = 5</text>
  <circle class="grid" cx="380" cy="220" r="2"/><circle class="grid" cx="380" cy="180" r="2"/><circle class="grid" cx="380" cy="140" r="2"/><circle class="grid" cx="380" cy="100" r="2"/><circle class="grid" cx="380" cy="60" r="2"/><circle class="grid" cx="420" cy="220" r="2"/><circle class="grid" cx="420" cy="180" r="2"/><circle class="grid" cx="420" cy="140" r="2"/><circle class="grid" cx="420" cy="100" r="2"/><circle class="grid" cx="420" cy="60" r="2"/><circle class="grid" cx="460" cy="220" r="2"/><circle class="grid" cx="460" cy="180" r="2"/><circle class="grid" cx="460" cy="140" r="2"/><circle class="grid" cx="460" cy="100" r="2"/><circle class="grid" cx="460" cy="60" r="2"/><circle class="grid" cx="500" cy="220" r="2"/><circle class="grid" cx="500" cy="180" r="2"/><circle class="grid" cx="500" cy="140" r="2"/><circle class="grid" cx="500" cy="100" r="2"/><circle class="grid" cx="500" cy="60" r="2"/><circle class="grid" cx="540" cy="220" r="2"/><circle class="grid" cx="540" cy="180" r="2"/><circle class="grid" cx="540" cy="140" r="2"/><circle class="grid" cx="540" cy="100" r="2"/><circle class="grid" cx="540" cy="60" r="2"/>
  <line class="vec2" x1="380" y1="220" x2="458" y2="141" marker-end="url(#a1en)"/>
  <line class="vec" x1="380" y1="220" x2="418" y2="182" marker-end="url(#a1en)"/>
  <text class="t" x="428" y="200">u = (1, 1)</text>
  <text class="t" x="468" y="140">v = 2u = (2, 2)</text>
  <text class="tb" x="460" y="250" text-anchor="middle">area = |1·2 − 1·2| = 0</text>
  <text class="ts" x="140" y="22" text-anchor="middle">independent</text>
  <text class="ts" x="460" y="22" text-anchor="middle">dependent: v is twice u</text>
</svg>
<figcaption>Illustration. Left: independent integer vectors span a parallelogram whose area is a nonzero integer, so at least 1. Right: when one vector is a multiple of the other the parallelogram collapses to a segment and the area is 0, so no positive lower bound is left.</figcaption>
</figure>
    <p class="status deep">This is only an illustration. The proof uses a more elaborate structure (step 2),
    but the same four notions meet there: independence, non-vanishing, determinant, volume.</p>
  </div>
</section>

<section class="block">
  <div class="wrap">
    <h2 class="q">2 · What does the proof put in place of N? <span class="badge b-stmt">statement read</span></h2>
    <p>The 1½ example got three things for free: objects to measure, independence, and integer entries.
    The proof has to earn each of them. Each job is done by a tool; the job comes first, the name in the last column:</p>
    <div class="tablewrap">
      <table class="prose">
        <thead><tr><th>Job</th><th>In the 1½ example</th><th>Tool in the proof</th></tr></thead>
        <tbody>
          <tr><td>Make objects that many primes must divide</td><td>the number N, the vectors u, v</td><td>special forms built from theta functions over an auxiliary quadratic field; their derivatives are forced to be divisible</td></tr>
          <tr><td>Make sure enough of the objects are independent, not merely different</td><td>u is not a multiple of v</td><td>a second-moment argument (Theorem B)</td></tr>
          <tr><td>Keep the denominators small</td><td>entries are integers, so area ≥ 1 (compare 30/D)</td><td>Galois representations and Selmer groups (Theorem C)</td></tr>
        </tbody>
      </table>
    </div>
    <p><strong>If this step feels dense:</strong> to follow the strategy it is enough to know two
    difficulties: enough of the objects must be independent (two different vectors can still be multiples of each other), and the denominators must stay small. The
    tool names are not needed in the later steps.</p>
    <details class="more deep"><summary>What the tools do, a little more</summary>
    <p><strong>Second moment.</strong> Two averages are needed together. If the average of a count is large
    enough (first moment) and the average of its <em>square</em> is under control (second moment), the total
    cannot be concentrated in a few cases; it has to be spread over many. A small second moment alone says
    nothing: a count that is zero everywhere has second moment zero. In the proof, this method, together with
    further structural information, serves to obtain enough independent objects, so that the volume in step 3
    is not zero.</p>
    <p><strong>Galois and Selmer.</strong> A fraction is harmless if its denominator is small. The proof chooses
    "twists" of its objects, guided by Galois representations, so that the group measuring the denominators
    (a piece of a Selmer / Tate–Shafarevich group) stays small. In the reading this enters only Theorem C.</p>
    <p>These are descriptions of the tools' roles, not of their proofs.</p>
    </details>
    <p class="status deep">Read: the statements of Theorems A, B, C and where Galois enters (only into C, through the choice of twists). The Theorem C file and the file that builds the twists were read to the body.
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
<figure class="fig">
<svg viewBox="0 0 640 250" role="img" aria-label="Number line: log V squeezed between a lower bound A + mR and an upper bound A + E; after removing A, mR is at most E">
  <text class="ts" x="20" y="30">both bounds contain the same huge term A</text>
  <line class="ax" x1="40" y1="80" x2="610" y2="80"/>
  <text class="ts" x="610" y="100" text-anchor="end">log V</text>
  <line class="lo" x1="240" y1="62" x2="240" y2="98"/>
  <line class="hi" x1="470" y1="62" x2="470" y2="98"/>
  <circle class="dot" cx="360" cy="80" r="5"/>
  <text class="t" x="240" y="54" text-anchor="middle">A + m·R</text>
  <text class="t" x="470" y="54" text-anchor="middle">A + E</text>
  <text class="ts" x="360" y="116" text-anchor="middle">log V</text>
  <text class="ts" x="240" y="116" text-anchor="middle">from divisibility</text>
  <text class="ts" x="470" y="116" text-anchor="middle">from size</text>
  <text class="ts" x="20" y="160">take A away from both sides</text>
  <line class="ax" x1="40" y1="205" x2="610" y2="205"/>
  <line class="ax" x1="100" y1="195" x2="100" y2="215"/>
  <text class="ts" x="100" y="232" text-anchor="middle">0</text>
  <line class="lo" x1="240" y1="187" x2="240" y2="223"/>
  <line class="hi" x1="470" y1="187" x2="470" y2="223"/>
  <text class="t" x="240" y="181" text-anchor="middle">m·R</text>
  <text class="t" x="470" y="181" text-anchor="middle">E</text>
  <text class="tb" x="355" y="240" text-anchor="middle">m·R ≤ E  ⟹  R ≤ E / m</text>
</svg>
<figcaption>Model. The same quantity log V is squeezed from below by divisibility and from above by size estimates. The common main term A is never computed; it is removed from both sides, and what is left bounds R by E / m.</figcaption>
</figure>
    <p class="deep">This is not the actual inequality written out; it shows how the common main term cancels and why
    1/m appears in step 4. In the source the inequality reads m · rem ≤ f · a · log⁵ b
    (<code>MainInequality.lean</code>).</p>
    <p>This is the turning point: a comparison about special objects becomes an inequality about primes.</p>
    <p class="deep">The shorter version itself names the tradition: its main-inequality file cites Bombieri 1973,
    the Stepanov–Bombieri method for curves over finite fields.</p>
    <p class="status deep">The main-inequality file was translated and checked blind, step by step:
    no wrong step found. <a href="/lean-reader/kisa/matematik/ispatlar/ana-esitsizlik/SONUC.html">Record</a>.</p>
  </div>
</section>

<section class="block">
  <div class="wrap">
    <h2 class="q">4 · Why does ½ come out? <span class="badge b-body">body read</span></h2>
    <p>In the calculation traced from the source, one key term of the bound contains 1/m, and m is
    chosen with √x ≤ m ≤ 2√x. These two facts explain the factor x<sup>−1/2</sup>:</p>
    <span class="math">1/m  ≤  1/√x  =  x<sup>−1/2</sup></span>
<figure class="fig">
<svg viewBox="0 0 640 270" role="img" aria-label="The curve 1/m with the window from root x to 2 root x; at m equal to root x its value is x to the minus one half. A dashed model curve has its minimum at root x.">
  <rect class="band" x="200" y="20" width="120" height="210"/>
  <text class="ts" x="260.0" y="34" text-anchor="middle">m chosen here</text>
  <line class="ax" x1="80" y1="230" x2="580" y2="230"/>
  <line class="ax" x1="80" y1="20" x2="80" y2="230"/>
  <line class="ax" x1="200" y1="230" x2="200" y2="236"/><text class="ts" x="200" y="250" text-anchor="middle">√x</text><line class="ax" x1="320" y1="230" x2="320" y2="236"/><text class="ts" x="320" y="250" text-anchor="middle">2√x</text><line class="ax" x1="440" y1="230" x2="440" y2="236"/><text class="ts" x="440" y="250" text-anchor="middle">3√x</text><line class="ax" x1="560" y1="230" x2="560" y2="236"/><text class="ts" x="560" y="250" text-anchor="middle">4√x</text>
  <text class="ts" x="590" y="250" text-anchor="end">m</text>
  <polyline class="model" points="110.0,38.8 116.0,66.5 122.0,85.7 128.0,99.5 134.0,109.7 140.0,117.5 146.0,123.4 152.0,128.0 158.0,131.5 164.0,134.2 170.0,136.2 176.0,137.8 182.0,138.8 188.0,139.5 194.0,139.9 200.0,140.0 206.0,139.9 212.0,139.6 218.0,139.1 224.0,138.5 230.0,137.8 236.0,136.9 242.0,135.9 248.0,134.9 254.0,133.7 260.0,132.5 266.0,131.2 272.0,129.9 278.0,128.5 284.0,127.0 290.0,125.5 296.0,124.0 302.0,122.4 308.0,120.8 314.0,119.2 320.0,117.5 326.0,115.8 332.0,114.1 338.0,112.3 344.0,110.5 350.0,108.7 356.0,106.9 362.0,105.1 368.0,103.3 374.0,101.4 380.0,99.5 386.0,97.6 392.0,95.7 398.0,93.8 404.0,91.8 410.0,89.9 416.0,87.9 422.0,86.0 428.0,84.0 434.0,82.0 440.0,80.0 446.0,78.0 452.0,76.0 458.0,74.0 464.0,71.9 470.0,69.9 476.0,67.9 482.0,65.8 488.0,63.8 494.0,61.7 500.0,59.6 506.0,57.6 512.0,55.5 518.0,53.4 524.0,51.3 530.0,49.2 536.0,47.2 542.0,45.1 548.0,43.0 554.0,40.9 560.0,38.8"/>
  <polyline class="read" points="110.0,50.0 116.0,80.0 122.0,101.4 128.0,117.5 134.0,130.0 140.0,140.0 146.0,148.2 152.0,155.0 158.0,160.8 164.0,165.7 170.0,170.0 176.0,173.8 182.0,177.1 188.0,180.0 194.0,182.6 200.0,185.0 206.0,187.1 212.0,189.1 218.0,190.9 224.0,192.5 230.0,194.0 236.0,195.4 242.0,196.7 248.0,197.9 254.0,199.0 260.0,200.0 266.0,201.0 272.0,201.9 278.0,202.7 284.0,203.5 290.0,204.3 296.0,205.0 302.0,205.7 308.0,206.3 314.0,206.9 320.0,207.5 326.0,208.0 332.0,208.6 338.0,209.1 344.0,209.5 350.0,210.0 356.0,210.4 362.0,210.9 368.0,211.2 374.0,211.6 380.0,212.0 386.0,212.4 392.0,212.7 398.0,213.0 404.0,213.3 410.0,213.6 416.0,213.9 422.0,214.2 428.0,214.5 434.0,214.7 440.0,215.0 446.0,215.2 452.0,215.5 458.0,215.7 464.0,215.9 470.0,216.2 476.0,216.4 482.0,216.6 488.0,216.8 494.0,217.0 500.0,217.1 506.0,217.3 512.0,217.5 518.0,217.7 524.0,217.8 530.0,218.0 536.0,218.2 542.0,218.3 548.0,218.5 554.0,218.6 560.0,218.8"/>
  <line class="ax" x1="80" y1="185" x2="200" y2="185" stroke-dasharray="3 3"/>
  <circle class="dot" cx="200" cy="185" r="4.5"/>
  <text class="t" x="74" y="189" text-anchor="end">x<tspan dy="-6" font-size="10">−1/2</tspan></text>
  <text class="t" x="464.0" y="205.9375" text-anchor="middle" fill="var(--accent-2)">1/m · read from the source</text>
  <text class="t" x="440.0" y="70.0" text-anchor="middle">model: 1/m + m/x</text>
</svg>
<figcaption>Solid: the term 1/m from the source; m is chosen between √x and 2√x, so the term is at most x^(−1/2). Dashed: a toy model (illustrative, not from the proof) in which a cost grows with m; its minimum is at m = √x. The model makes the choice plausible; it does not explain it.</figcaption>
</figure>
    <p>With the other terms controlled, the normalized remainder is at most x<sup>−1/2+ε</sup>
    (<a href="/lean-reader/kisa/moduller/yarim-uss-turetimi.html">note</a>, <code>OneSidedBound.lean</code>).</p>
    <p class="status deep"><strong>Calculation and reason are different things.</strong> "Linear gain balanced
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
    <h2 class="q">5a · How can a bound on primes speak about zeros?</h2>
    <p>The distribution of primes and L-functions are tied together by analytic transforms.
    The criterion used here (in Landau's tradition) is one-sided: an <em>upper</em> bound alone is
    enough to rule out zeros to the right of a line.</p>
    <p><strong>What is bounded, in words.</strong> A remainder R(x) that measures how far a weighted count of
    primes rises above what is expected. It is <em>not</em> the error in π(x); its exact form is in step 5b.
    The criterion only needs an <em>upper</em> bound on it.</p>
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
<figure class="fig" id="exp-en">
<svg viewBox="0 0 640 190" role="img" aria-label="Interactive: choose the exponent of the remainder; the strip to the right of beta is shaded as zero-free">
  <line class="ax" x1="140" y1="30" x2="140" y2="150" stroke-dasharray="3 3"/>
  <line class="ax" x1="540" y1="30" x2="540" y2="150" stroke-dasharray="3 3"/>
  <rect class="ex" data-ex x="406.8" y="30" width="133.2" height="120"/>
  <line class="half" x1="340.0" y1="22" x2="340.0" y2="150"/>
  <line class="bline" data-b x1="406.8" y1="30" x2="406.8" y2="150"/>
  <line class="ax" x1="120" y1="150" x2="610" y2="150"/>
  <text class="t" x="140" y="170" text-anchor="middle">0</text>
  <text class="t" x="340.0" y="170" text-anchor="middle">½</text>
  <text class="t" x="540" y="170" text-anchor="middle">1</text>
  <text class="ts" x="610" y="170" text-anchor="end">Re s</text>
  <text class="t" data-bl x="406.8" y="18" text-anchor="middle">β</text>
  <circle class="pt" data-pt cx="344.0" cy="90" r="6"/>
  <text class="ts" x="334.0" y="94" text-anchor="end">0.51 + 10i</text>
  <text class="ts" x="473.4" y="48" text-anchor="middle" data-exl>zero-free</text>
</svg>
<div class="slider">
  <label for="rng-en">Exponent of the normalized remainder</label>
  <input type="range" id="rng-en" min="-0.495" max="-0.05" step="0.001" value="-0.333">
  <output for="rng-en" data-out></output>
</div>
<div class="slider">
  <button type="button" data-set="-0.333">x<sup>−1/3</sup></button>
  <button type="button" data-set="-0.48">x<sup>−1/2+0.02</sup></button>
  <button type="button" data-set="-0.495">x<sup>−1/2+0.005</sup></button>
</div>
<p class="readout" data-read aria-live="polite"></p>
<figcaption>Illustration of the rule in step 5a: a remainder of size x^(β−1) excludes zeros right of β. Move the slider towards −1/2: the shaded region grows towards ½. A bound for every ε > 0 reaches every point to the right of ½, but never the line itself.</figcaption>
</figure>
<script>
(function () {
  var f = document.getElementById('exp-en'); if (!f) return;
  var r = f.querySelector('input'), out = f.querySelector('[data-out]'), rd = f.querySelector('[data-read]');
  var ex = f.querySelector('[data-ex]'), bl = f.querySelector('[data-b]'), bt = f.querySelector('[data-bl]'),
      exl = f.querySelector('[data-exl]'), pt = f.querySelector('[data-pt]');
  function X(v) { return 140 + v * 400; }
  function fmt(v, d) { return v.toFixed(d).replace('-', '−'); }
  function upd() {
    var e = parseFloat(r.value), b = 1 + e;
    ex.setAttribute('x', X(b)); ex.setAttribute('width', X(1) - X(b));
    bl.setAttribute('x1', X(b)); bl.setAttribute('x2', X(b));
    bt.setAttribute('x', X(b)); bt.textContent = 'β = ' + fmt(b, 3);
    exl.setAttribute('x', (X(b) + X(1)) / 2); exl.style.display = (X(1) - X(b)) > 120 ? '' : 'none';
    out.textContent = 'exponent ' + fmt(e, 3);
    var inside = 0.51 > b;
    pt.classList.toggle('in', inside);
    rd.textContent = 'The criterion excludes zeros with Re s > ' + fmt(b, 3) + '. The point 0.51 + 10i is ' + (inside ? 'inside the excluded region.' : 'not yet excluded.');
  }
  r.addEventListener('input', upd);
  f.querySelectorAll('[data-set]').forEach(function (btn) {
    btn.addEventListener('click', function () { r.value = btn.dataset.set; upd(); });
  });
  upd();
})();
</script>
    <p>Since step 4 gives the first row for every ε &gt; 0, there are no zeros with Re s &gt; ½. For example,
    suppose a zero had real part 0.51. Choose ε = 0.005: the criterion makes everything right of 0.505
    zero-free, and 0.51 lies there. The same choice works for any point to the right of ½.</p>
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
    <p>The picture in <a href="#en-primer">"Before you start"</a> shows this plan on the strip.</p>
    <ul class="plain status deep">
      <li><span class="badge b-body">body read</span> Applying the bound to obtain the criterion's hypothesis and its conclusion (<code>OneSidedBound.lean</code>; <a href="/lean-reader/kisa/matematik/ispatlar/SONUC.html">record</a>).</li>
      <li><span class="badge b-stmt">statement read</span> <code>Main.lean</code> derives the five theorems, RH among them, from the zero-freeness result by the symmetry of the functional equation.</li>
      <li><span class="badge b-open">not read</span> The symmetry derivation in <code>Main.lean</code> itself.</li>
    </ul>
  </div>
</section>

<section class="block deep">
  <div class="wrap">
    <h2 class="q">5b · The technical conditions behind the rule</h2>
    <p>Step 5a is enough to follow the strategy. This step says exactly what R(x) is, why its weights are
    never negative, and why the auxiliary prime d has to be chosen with care.</p>
    <p><strong>R(x) exactly.</strong> The source bounds a weighted, normalized
    remainder R(x): a sum of Λ(n)·(1 − (n/d)) over n ≤ x with n ≡ 1 (mod q₀), each term weighted by
    (1/n − 1/x), minus its expected main term log x / φ(q₀) and a constant. Λ is the usual prime weight
    (log p at prime powers); the factor (1 − (n/d)) uses the auxiliary prime d below.</p>
    <p>Here (n/d) is <strong>not division</strong>. It is the Legendre symbol: it is 0 if d divides n;
    if d does not divide n, it is 1 when n is a square modulo d, and −1 otherwise. So 1 − (n/d) is 1, 0
    or 2, never negative.
    The <em>weights</em> in the sum are non-negative; R(x) itself, after the main term is subtracted, can
    be negative. A one-sided bound only says R(x) cannot be too <em>large</em>; that is all the criterion needs.</p>
    <p><strong>Choosing d.</strong> Among the candidate auxiliary primes, a d is chosen whose twisted
    L-functions have no zero in a fixed box of the complex plane (Re s ≥ β, bounded height). Zero-density
    estimates guarantee that suitable candidates exist. Otherwise a zero of a twisted L-function could
    cancel the <em>contribution</em> that the zero we want to exclude makes to the analytic calculation;
    the zero itself would not disappear, its trace in the calculation would. Positivity alone does not
    prevent such cancellation (<a href="https://github.com/XINMurat/sieve-to-spectrum/blob/main/docs/tr/15-deney-tohum7-pozitiflik-iptal.md">KS-07</a>).</p>
    <p class="status deep">For complex characters two maps have to be kept apart. The functional equation links
    a zero ρ of L(s, χ) to the zero 1 − ρ of L(s, χ̄), the L-function of the conjugate character. Combined with
    complex conjugation, L(s̄, χ̄) = conj L(s, χ), this gives the zero 1 − ρ̄ of the <em>same</em> L(s, χ). That
    second map is the same-height reflection in the picture. (Standard; see
    <a href="https://dlmf.nist.gov/25.15">DLMF §25.15</a>.) That ζ is the L-function of the trivial character
    <em>modulo 1</em>, so RH is a special case, is an interpretation in the reading notes, not read from the
    source; for the principal character modulo q, L(s, χ₀) = ζ(s) · ∏<sub>p | q</sub>(1 − p<sup>−s</sup>).</p>
    <ul class="plain status deep">
      <li><span class="badge b-stmt">statement read</span> The criterion itself, the definition of R(x) and the choice of d, from the statement and the file's comments (<code>Criterion.lean</code>).</li>
      <li><span class="badge b-open">not read</span> The internal proofs of the analytic lemmas used: Landau's lemma, the zero-density estimate, mean-square and exceptional-zero bounds.</li>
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
          <tr><td>1 · A one-sided bound is enough</td><td>Step 5a</td></tr>
          <tr><td>2 · Auxiliary quadratic field, d chosen by zero density</td><td>Steps 2 and 5b</td></tr>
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
    <p>x<sup>−1/3</sup>, so β − 1 = −1/3 and β = 2/3. By the rule in step 5a, the criterion would then exclude zeros only to the right of Re s = 2/3, not ½. <span class="badge b-ill">illustration</span></p></details>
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
    <h2>Bu sayfayı okumanın iki yolu</h2>
    <div class="route" role="group" aria-label="Okuma yolu">
      <button type="button" data-route="quick" aria-pressed="false">Hızlı yol</button>
      <button type="button" data-route="full" aria-pressed="true">Tam yol</button>
    </div>
    <p><strong>Hızlı yol:</strong> aşağıdaki üç kavram, teknik yan notları olmadan adımlar ve sondaki yol.
    Stratejiyi kendi cümlelerinizle anlatmaya yeter. <strong>Tam yol:</strong> hepsi; 5b adımı ve neyin
    okunduğuna dair notlar dahil.</p>
  </div>
</section>

<section class="block" id="tr-primer">
  <div class="wrap">
    <h2>Başlamadan önce: üç kavram <span class="badge b-ill">örnek</span></h2>
    <p class="sub">"Asal sayma", "karmaşık düzlem" ve "bir fonksiyonun sıfırı" size zaten bir şey ifade ediyorsa bu bölümü atlayabilirsiniz.</p>
    <h3>1 · Asallar ortalamada düzenli, ayrıntıda düzensiz</h3>
    <p>x'e kadar yaklaşık x / log x asal vardır. Tahmin ortalamada iyidir ama hiçbir zaman tam değildir:</p>
    <div class="tablewrap">
      <table class="prose">
        <thead><tr><th>x</th><th>x'e kadar asal sayısı</th><th>x / log x</th></tr></thead>
        <tbody>
          <tr><td>1.000</td><td>168</td><td>≈ 145</td></tr>
          <tr><td>1.000.000</td><td>78.498</td><td>≈ 72.382</td></tr>
        </tbody>
      </table>
    </div>
    <p>RH, başka şeylerin yanında, bu sapmanın ne kadar büyük olabileceği hakkında bir önermedir: daha iyi
    bir ana terimle sapma √x ölçeğinin yakınında kalır. "Asalların dağılımındaki bir sapmayı sınırlamak" bu türden bir farkı sınırlamak demek.</p>
    <h3>2 · Karmaşık düzlem ve kritik şerit</h3>
    <p>Zeta fonksiyonu girdi olarak s = σ + it biçiminde karmaşık sayılar alır. İlginç sıfırları 0 &lt; σ &lt; 1
    dikey şeridinde bulunur. RH hepsinin orta doğruda, σ = ½ üzerinde olduğunu söyler. Resim, ispatın bu şerit üzerindeki planını gösteriyor:</p>
<figure class="strip">
<svg viewBox="0 0 640 330" role="img" aria-label="Kritik şerit, Re s = 1/2 doğrusu, sınırla dışlanan sağ yarı ve simetriyle dışlanan sol yarı">
  <defs><marker id="ah-tr" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="var(--accent)"/></marker></defs>
  <rect class="left" x="200" y="30" width="180" height="260"/>
  <g><line class="hl" x1="240" y1="30" x2="200" y2="290"/><line class="hl" x1="262" y1="30" x2="222" y2="290"/><line class="hl" x1="284" y1="30" x2="244" y2="290"/><line class="hl" x1="306" y1="30" x2="266" y2="290"/><line class="hl" x1="328" y1="30" x2="288" y2="290"/><line class="hl" x1="350" y1="30" x2="310" y2="290"/><line class="hl" x1="372" y1="30" x2="332" y2="290"/><line class="hl" x1="394" y1="30" x2="354" y2="290"/><line class="hl" x1="416" y1="30" x2="376" y2="290"/></g>
  <rect class="right" x="380" y="30" width="180" height="260"/>
  <line class="ax" x1="40" y1="290" x2="610" y2="290"/>
  <line class="ax" x1="200" y1="30" x2="200" y2="290" stroke-dasharray="3 3"/>
  <line class="ax" x1="560" y1="30" x2="560" y2="290" stroke-dasharray="3 3"/>
  <line class="half" x1="380" y1="30" x2="380" y2="290"/>
  <text class="t" x="200" y="308" text-anchor="middle">0</text>
  <text class="t" x="380" y="308" text-anchor="middle">½</text>
  <text class="t" x="560" y="308" text-anchor="middle">1</text>
  <text class="ts" x="606" y="308" text-anchor="end">Re s</text>
  <text class="t" x="380" y="22" text-anchor="middle">Re s = ½</text>
  <text class="t" x="470" y="60" text-anchor="middle">sınırla dışlanan</text>
  <text class="ts" x="470" y="76" text-anchor="middle">adım 5a</text>
  <text class="t" x="290" y="60" text-anchor="middle">simetriyle dışlanan</text>
  <text class="ts" x="290" y="76" text-anchor="middle">sağın yansıması</text>
  <path class="arr" d="M444,110 C410,88 346,88 316,110" marker-end="url(#ah-tr)"/>
  <circle class="z" cx="308" cy="110" r="6"/>
  <circle class="z" cx="452" cy="110" r="6"/>
  <text class="ts" x="308" y="134" text-anchor="middle">0,3 + 10i</text>
  <text class="ts" x="452" y="134" text-anchor="middle">0,7 + 10i</text>
  <text class="ts" x="380" y="84" text-anchor="middle">yansıma</text>
  <circle cx="380" cy="200" r="5" fill="var(--ink)"/>
  <text class="ts" x="390" y="196">doğru üstünde:</text>
  <text class="ts" x="390" y="215">kendi yansıması</text>
  <text class="t" x="290" y="262" text-anchor="middle">kritik şerit  0 < Re s < 1</text>
  <circle class="zt" cx="70" cy="290" r="4"/><circle class="zt" cx="130" cy="290" r="4"/>
  <text class="ts" x="70" y="308" text-anchor="middle">−4</text>
  <text class="ts" x="130" y="308" text-anchor="middle">−2</text>
  <text class="ts" x="100" y="270" text-anchor="middle">aşikâr sıfırlar</text>
  <path class="ax" d="M162,284 l6,12 M170,284 l6,12"/>
</svg>
<figcaption>Örnek resim. İspat sağ yarıyı (gölgeli) sınırlıyor; fonksiyonel denklem soldaki her sıfırı sağa yansıttığı için sol yarı da dışlanıyor. Geriye yalnız Re s = ½ doğrusu kalıyor. −2, −4, … aşikâr sıfırları şeridin dışında.</figcaption>
</figure>
    <h3>3 · Sıfırlar neden asallar hakkında konuşur</h3>
    <p>Klasik bir formül, ağırlıklı bir asal sayımını ana terimi artı her ρ sıfırı için bir dalga olarak yazar.
    Gerçel kısmı β olan bir sıfırın dalgası yaklaşık x<sup>β</sup> büyüklüğündedir. Çok sağdaki bir sıfır
    büyük bir dalga yapar; bütün sapmalar x<sup>½+ε</sup>'un altında kalıyorsa, ½ + ε'un sağında hiçbir sıfır
    olamaz. 5a adımı, ispatın gerçekte kullandığı tek yönlü biçimi veriyor.</p>
  </div>
</section>

<section class="block deep">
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
<figure class="fig">
<svg viewBox="0 0 640 270" role="img" aria-label="Alanı 5 olan bir paralelkenar kuran iki tamsayı vektörü ve alanı 0 olan iki bağımlı vektör">
  <defs><marker id="a1tr" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="context-stroke"/></marker></defs>
  <circle class="grid" cx="60" cy="220" r="2"/><circle class="grid" cx="60" cy="180" r="2"/><circle class="grid" cx="60" cy="140" r="2"/><circle class="grid" cx="60" cy="100" r="2"/><circle class="grid" cx="60" cy="60" r="2"/><circle class="grid" cx="100" cy="220" r="2"/><circle class="grid" cx="100" cy="180" r="2"/><circle class="grid" cx="100" cy="140" r="2"/><circle class="grid" cx="100" cy="100" r="2"/><circle class="grid" cx="100" cy="60" r="2"/><circle class="grid" cx="140" cy="220" r="2"/><circle class="grid" cx="140" cy="180" r="2"/><circle class="grid" cx="140" cy="140" r="2"/><circle class="grid" cx="140" cy="100" r="2"/><circle class="grid" cx="140" cy="60" r="2"/><circle class="grid" cx="180" cy="220" r="2"/><circle class="grid" cx="180" cy="180" r="2"/><circle class="grid" cx="180" cy="140" r="2"/><circle class="grid" cx="180" cy="100" r="2"/><circle class="grid" cx="180" cy="60" r="2"/><circle class="grid" cx="220" cy="220" r="2"/><circle class="grid" cx="220" cy="180" r="2"/><circle class="grid" cx="220" cy="140" r="2"/><circle class="grid" cx="220" cy="100" r="2"/><circle class="grid" cx="220" cy="60" r="2"/>
  <polygon class="par" points="60,220 140,180 180,60 100,100"/>
  <line class="vec" x1="60" y1="220" x2="138" y2="181" marker-end="url(#a1tr)"/>
  <line class="vec2" x1="60" y1="220" x2="99" y2="103" marker-end="url(#a1tr)"/>
  <text class="t" x="146" y="196">u = (2, 1)</text>
  <text class="t" x="20" y="96">v = (1, 3)</text>
  <text class="tb" x="140" y="250" text-anchor="middle">alan = |2·3 − 1·1| = 5</text>
  <circle class="grid" cx="380" cy="220" r="2"/><circle class="grid" cx="380" cy="180" r="2"/><circle class="grid" cx="380" cy="140" r="2"/><circle class="grid" cx="380" cy="100" r="2"/><circle class="grid" cx="380" cy="60" r="2"/><circle class="grid" cx="420" cy="220" r="2"/><circle class="grid" cx="420" cy="180" r="2"/><circle class="grid" cx="420" cy="140" r="2"/><circle class="grid" cx="420" cy="100" r="2"/><circle class="grid" cx="420" cy="60" r="2"/><circle class="grid" cx="460" cy="220" r="2"/><circle class="grid" cx="460" cy="180" r="2"/><circle class="grid" cx="460" cy="140" r="2"/><circle class="grid" cx="460" cy="100" r="2"/><circle class="grid" cx="460" cy="60" r="2"/><circle class="grid" cx="500" cy="220" r="2"/><circle class="grid" cx="500" cy="180" r="2"/><circle class="grid" cx="500" cy="140" r="2"/><circle class="grid" cx="500" cy="100" r="2"/><circle class="grid" cx="500" cy="60" r="2"/><circle class="grid" cx="540" cy="220" r="2"/><circle class="grid" cx="540" cy="180" r="2"/><circle class="grid" cx="540" cy="140" r="2"/><circle class="grid" cx="540" cy="100" r="2"/><circle class="grid" cx="540" cy="60" r="2"/>
  <line class="vec2" x1="380" y1="220" x2="458" y2="141" marker-end="url(#a1tr)"/>
  <line class="vec" x1="380" y1="220" x2="418" y2="182" marker-end="url(#a1tr)"/>
  <text class="t" x="428" y="200">u = (1, 1)</text>
  <text class="t" x="468" y="140">v = 2u = (2, 2)</text>
  <text class="tb" x="460" y="250" text-anchor="middle">alan = |1·2 − 1·2| = 0</text>
  <text class="ts" x="140" y="22" text-anchor="middle">bağımsız</text>
  <text class="ts" x="460" y="22" text-anchor="middle">bağımlı: v, u'nun iki katı</text>
</svg>
<figcaption>Örnek. Solda: bağımsız tamsayı vektörleri alanı sıfırdan farklı bir tamsayı, yani en az 1 olan bir paralelkenar kurar. Sağda: bir vektör ötekinin katıysa paralelkenar bir doğru parçasına çöker, alan 0 olur; pozitif bir alt sınır kalmaz.</figcaption>
</figure>
    <p class="status deep">Bu yalnız açıklayıcı bir örnek. İspat daha gelişmiş bir yapı kullanıyor (2. adım),
    ama orada da aynı dört kavram buluşuyor: bağımsızlık, sıfır olmama, determinant, hacim.</p>
  </div>
</section>

<section class="block">
  <div class="wrap">
    <h2 class="q">2 · İspat N'nin yerine ne koyuyor? <span class="badge b-stmt">önerme okundu</span></h2>
    <p>1½ örneği üç şeyi bedavaya aldı: ölçülecek nesneler, bağımsızlık ve tamsayı girdiler. İspat
    her birini kazanmak zorunda. Her işi bir araç yapıyor; önce iş, ad son sütunda:</p>
    <div class="tablewrap">
      <table class="prose">
        <thead><tr><th>İş</th><th>1½ örneğinde</th><th>İspattaki araç</th></tr></thead>
        <tbody>
          <tr><td>Pek çok asalın bölmek zorunda olduğu nesneler üretmek</td><td>N sayısı, u ve v vektörleri</td><td>yardımcı bir kuadratik cisimde theta fonksiyonlarından kurulan özel formlar; türevleri bölünmek zorunda</td></tr>
          <tr><td>Nesnelerin yeterince çoğunun yalnız farklı değil, bağımsız olmasını sağlamak</td><td>u, v'nin katı değil</td><td>ikinci moment argümanı (Teorem B)</td></tr>
          <tr><td>Paydaları küçük tutmak</td><td>girdiler tamsayı, alan ≥ 1 (30/D ile karşılaştırın)</td><td>Galois temsilleri ve Selmer grupları (Teorem C)</td></tr>
        </tbody>
      </table>
    </div>
    <p><strong>Bu adım yoğun geldiyse:</strong> stratejiyi takip etmek için iki güçlüğü bilmek yeterli:
    nesnelerin yeterince çoğu bağımsız olmalı (iki farklı vektör yine de birbirinin katı olabilir), paydalar küçük kalmalı. Araçların adları sonraki adımlarda gerekmiyor.</p>
    <details class="more deep"><summary>Araçlar ne yapıyor, biraz daha</summary>
    <p><strong>İkinci moment.</strong> İki ortalama birlikte gerekiyor. Bir sayımın ortalaması yeterince büyükken
    (birinci moment) karesinin ortalaması da denetim altındaysa (ikinci moment), toplam katkı yalnız birkaç
    örnekte toplanamaz; yeterince çok örneğe yayılmak zorundadır. İkinci momentin küçük olması tek başına bir şey
    söylemez: her yerde sıfır olan bir sayımın ikinci momenti de sıfırdır. İspatta bu yöntem, ek yapısal
    bilgilerle birlikte, yeterli sayıda bağımsız nesne elde etmeye ve böylece 3. adımdaki hacmin sıfır
    olmamasına hizmet ediyor.</p>
    <p><strong>Galois ve Selmer.</strong> Paydası küçük bir kesir zararsızdır. İspat nesnelerinin "bükmelerini",
    Galois temsillerinin yol göstermesiyle, paydaları ölçen grup (bir Selmer / Tate–Shafarevich grubunun bir
    parçası) küçük kalacak biçimde seçiyor. Okumada bu yalnız Teorem C'ye giriyor.</p>
    <p>Bunlar araçların görevlerinin tarifi, ispatlarının değil.</p>
    </details>
    <p class="status deep">Okunan: A, B, C teoremlerinin önermeleri ve Galois tarafının nereye girdiği (yalnız C'ye, bükmelerin seçimiyle). Teorem C dosyası ve bükmeleri kuran dosya gövdesine kadar okundu.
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
<figure class="fig">
<svg viewBox="0 0 640 250" role="img" aria-label="Sayı doğrusu: log V, alttan A + mR ve üstten A + E ile sıkışıyor; A çıkarılınca mR en çok E">
  <text class="ts" x="20" y="30">iki sınırda da aynı dev A terimi var</text>
  <line class="ax" x1="40" y1="80" x2="610" y2="80"/>
  <text class="ts" x="610" y="100" text-anchor="end">log V</text>
  <line class="lo" x1="240" y1="62" x2="240" y2="98"/>
  <line class="hi" x1="470" y1="62" x2="470" y2="98"/>
  <circle class="dot" cx="360" cy="80" r="5"/>
  <text class="t" x="240" y="54" text-anchor="middle">A + m·R</text>
  <text class="t" x="470" y="54" text-anchor="middle">A + E</text>
  <text class="ts" x="360" y="116" text-anchor="middle">log V</text>
  <text class="ts" x="240" y="116" text-anchor="middle">bölünebilirlikten</text>
  <text class="ts" x="470" y="116" text-anchor="middle">büyüklükten</text>
  <text class="ts" x="20" y="160">A iki taraftan çıkarılır</text>
  <line class="ax" x1="40" y1="205" x2="610" y2="205"/>
  <line class="ax" x1="100" y1="195" x2="100" y2="215"/>
  <text class="ts" x="100" y="232" text-anchor="middle">0</text>
  <line class="lo" x1="240" y1="187" x2="240" y2="223"/>
  <line class="hi" x1="470" y1="187" x2="470" y2="223"/>
  <text class="t" x="240" y="181" text-anchor="middle">m·R</text>
  <text class="t" x="470" y="181" text-anchor="middle">E</text>
  <text class="tb" x="355" y="240" text-anchor="middle">m·R ≤ E  ⟹  R ≤ E / m</text>
</svg>
<figcaption>Model. Aynı log V büyüklüğü alttan bölünebilirlikle, üstten büyüklük tahminleriyle sıkışıyor. Ortak ana terim A hiç hesaplanmıyor; iki taraftan çıkarılıyor ve geriye R'yi E / m ile sınırlayan eşitsizlik kalıyor.</figcaption>
</figure>
    <p class="deep">Bu gerçek eşitsizliğin birebir yazımı değil; ortak ana terimin nasıl sadeleştiğini ve 4. adımdaki
    1/m'nin neden ortaya çıktığını gösteriyor. Kaynakta eşitsizlik m · rem ≤ f · a · log⁵ b biçiminde
    (<code>MainInequality.lean</code>).</p>
    <p>Dönüm noktası bu: özel nesneler hakkındaki bir karşılaştırma, asallar hakkında bir eşitsizliğe
    dönüşüyor.</p>
    <p class="deep">Kısa sürüm geleneğini kendisi adlandırıyor: ana eşitsizlik dosyası Bombieri 1973'ü,
    yani sonlu cisimler üzerindeki eğriler için Stepanov–Bombieri yöntemini gösteriyor.</p>
    <p class="status deep">Ana eşitsizlik dosyası çevrildi ve kör olarak adım adım denetlendi: yanlış adım
    bulunmadı. <a href="/lean-reader/kisa/matematik/ispatlar/ana-esitsizlik/SONUC.html">Kayıt</a>.</p>
  </div>
</section>

<section class="block">
  <div class="wrap">
    <h2 class="q">4 · Sonuçta neden ½ çıkıyor? <span class="badge b-body">gövde okundu</span></h2>
    <p>Kaynaktan izlenen hesapta sınırın önemli bir terimi 1/m içeriyor ve m, √x ≤ m ≤ 2√x olacak
    biçimde seçiliyor. Bu iki bilgi x<sup>−1/2</sup> çarpanını açıklıyor:</p>
    <span class="math">1/m  ≤  1/√x  =  x<sup>−1/2</sup></span>
<figure class="fig">
<svg viewBox="0 0 640 270" role="img" aria-label="1/m eğrisi, √x ile 2√x arasındaki pencere; m = √x noktasında değer x üzeri eksi bir bölü iki. Kesikli model eğrisinin en küçük değeri √x'te.">
  <rect class="band" x="200" y="20" width="120" height="210"/>
  <text class="ts" x="260.0" y="34" text-anchor="middle">m burada seçiliyor</text>
  <line class="ax" x1="80" y1="230" x2="580" y2="230"/>
  <line class="ax" x1="80" y1="20" x2="80" y2="230"/>
  <line class="ax" x1="200" y1="230" x2="200" y2="236"/><text class="ts" x="200" y="250" text-anchor="middle">√x</text><line class="ax" x1="320" y1="230" x2="320" y2="236"/><text class="ts" x="320" y="250" text-anchor="middle">2√x</text><line class="ax" x1="440" y1="230" x2="440" y2="236"/><text class="ts" x="440" y="250" text-anchor="middle">3√x</text><line class="ax" x1="560" y1="230" x2="560" y2="236"/><text class="ts" x="560" y="250" text-anchor="middle">4√x</text>
  <text class="ts" x="590" y="250" text-anchor="end">m</text>
  <polyline class="model" points="110.0,38.8 116.0,66.5 122.0,85.7 128.0,99.5 134.0,109.7 140.0,117.5 146.0,123.4 152.0,128.0 158.0,131.5 164.0,134.2 170.0,136.2 176.0,137.8 182.0,138.8 188.0,139.5 194.0,139.9 200.0,140.0 206.0,139.9 212.0,139.6 218.0,139.1 224.0,138.5 230.0,137.8 236.0,136.9 242.0,135.9 248.0,134.9 254.0,133.7 260.0,132.5 266.0,131.2 272.0,129.9 278.0,128.5 284.0,127.0 290.0,125.5 296.0,124.0 302.0,122.4 308.0,120.8 314.0,119.2 320.0,117.5 326.0,115.8 332.0,114.1 338.0,112.3 344.0,110.5 350.0,108.7 356.0,106.9 362.0,105.1 368.0,103.3 374.0,101.4 380.0,99.5 386.0,97.6 392.0,95.7 398.0,93.8 404.0,91.8 410.0,89.9 416.0,87.9 422.0,86.0 428.0,84.0 434.0,82.0 440.0,80.0 446.0,78.0 452.0,76.0 458.0,74.0 464.0,71.9 470.0,69.9 476.0,67.9 482.0,65.8 488.0,63.8 494.0,61.7 500.0,59.6 506.0,57.6 512.0,55.5 518.0,53.4 524.0,51.3 530.0,49.2 536.0,47.2 542.0,45.1 548.0,43.0 554.0,40.9 560.0,38.8"/>
  <polyline class="read" points="110.0,50.0 116.0,80.0 122.0,101.4 128.0,117.5 134.0,130.0 140.0,140.0 146.0,148.2 152.0,155.0 158.0,160.8 164.0,165.7 170.0,170.0 176.0,173.8 182.0,177.1 188.0,180.0 194.0,182.6 200.0,185.0 206.0,187.1 212.0,189.1 218.0,190.9 224.0,192.5 230.0,194.0 236.0,195.4 242.0,196.7 248.0,197.9 254.0,199.0 260.0,200.0 266.0,201.0 272.0,201.9 278.0,202.7 284.0,203.5 290.0,204.3 296.0,205.0 302.0,205.7 308.0,206.3 314.0,206.9 320.0,207.5 326.0,208.0 332.0,208.6 338.0,209.1 344.0,209.5 350.0,210.0 356.0,210.4 362.0,210.9 368.0,211.2 374.0,211.6 380.0,212.0 386.0,212.4 392.0,212.7 398.0,213.0 404.0,213.3 410.0,213.6 416.0,213.9 422.0,214.2 428.0,214.5 434.0,214.7 440.0,215.0 446.0,215.2 452.0,215.5 458.0,215.7 464.0,215.9 470.0,216.2 476.0,216.4 482.0,216.6 488.0,216.8 494.0,217.0 500.0,217.1 506.0,217.3 512.0,217.5 518.0,217.7 524.0,217.8 530.0,218.0 536.0,218.2 542.0,218.3 548.0,218.5 554.0,218.6 560.0,218.8"/>
  <line class="ax" x1="80" y1="185" x2="200" y2="185" stroke-dasharray="3 3"/>
  <circle class="dot" cx="200" cy="185" r="4.5"/>
  <text class="t" x="74" y="189" text-anchor="end">x<tspan dy="-6" font-size="10">−1/2</tspan></text>
  <text class="t" x="464.0" y="205.9375" text-anchor="middle" fill="var(--accent-2)">1/m · kaynaktan okundu</text>
  <text class="t" x="440.0" y="70.0" text-anchor="middle">model: 1/m + m/x</text>
</svg>
<figcaption>Düz çizgi: kaynaktaki 1/m terimi; m, √x ile 2√x arasında seçildiği için terim en fazla x^(−1/2). Kesikli çizgi: m ile büyüyen bir maliyetin eklendiği oyuncak bir model (açıklayıcı, ispattan değil); en küçük değeri m = √x'te. Model seçimi sezdiriyor, açıklamıyor.</figcaption>
</figure>
    <p>Diğer terimler de denetlenince normalize kalan en fazla x<sup>−1/2+ε</sup> oluyor
    (<a href="/lean-reader/kisa/moduller/yarim-uss-turetimi.html">not</a>, <code>OneSidedBound.lean</code>).</p>
    <p class="status deep"><strong>Hesabı bilmek ile gerekçeyi bilmek ayrı şeyler.</strong> "Doğrusal kazanç ile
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
    <h2 class="q">5a · Asallar hakkındaki bir sınır sıfırlar hakkında nasıl konuşabiliyor?</h2>
    <p>Asalların dağılımı ile L-fonksiyonları analitik dönüşümlerle birbirine bağlı. Burada
    kullanılan ölçüt (Landau geleneğinde) tek yönlü: yalnız bir <em>üst</em> sınır, bir doğrunun
    sağındaki sıfırları dışlamaya yetiyor.</p>
    <p><strong>Sınırlanan şey, sözle.</strong> Ağırlıklı bir asal sayımının beklenenin ne kadar üstüne
    çıktığını ölçen bir R(x) kalanı. π(x)'in hatası <em>değil</em>; tam biçimi 5b adımında. Ölçütün ihtiyacı
    yalnız onun için bir <em>üst</em> sınır.</p>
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
<figure class="fig" id="exp-tr">
<svg viewBox="0 0 640 190" role="img" aria-label="Etkileşimli: kalanın üssünü seçin; β'nın sağındaki şerit sıfırsız olarak gölgelenir">
  <line class="ax" x1="140" y1="30" x2="140" y2="150" stroke-dasharray="3 3"/>
  <line class="ax" x1="540" y1="30" x2="540" y2="150" stroke-dasharray="3 3"/>
  <rect class="ex" data-ex x="406.8" y="30" width="133.2" height="120"/>
  <line class="half" x1="340.0" y1="22" x2="340.0" y2="150"/>
  <line class="bline" data-b x1="406.8" y1="30" x2="406.8" y2="150"/>
  <line class="ax" x1="120" y1="150" x2="610" y2="150"/>
  <text class="t" x="140" y="170" text-anchor="middle">0</text>
  <text class="t" x="340.0" y="170" text-anchor="middle">½</text>
  <text class="t" x="540" y="170" text-anchor="middle">1</text>
  <text class="ts" x="610" y="170" text-anchor="end">Re s</text>
  <text class="t" data-bl x="406.8" y="18" text-anchor="middle">β</text>
  <circle class="pt" data-pt cx="344.0" cy="90" r="6"/>
  <text class="ts" x="334.0" y="94" text-anchor="end">0,51 + 10i</text>
  <text class="ts" x="473.4" y="48" text-anchor="middle" data-exl>sıfırsız</text>
</svg>
<div class="slider">
  <label for="rng-tr">Normalize kalanın üssü</label>
  <input type="range" id="rng-tr" min="-0.495" max="-0.05" step="0.001" value="-0.333">
  <output for="rng-tr" data-out></output>
</div>
<div class="slider">
  <button type="button" data-set="-0.333">x<sup>−1/3</sup></button>
  <button type="button" data-set="-0.48">x<sup>−1/2+0,02</sup></button>
  <button type="button" data-set="-0.495">x<sup>−1/2+0,005</sup></button>
</div>
<p class="readout" data-read aria-live="polite"></p>
<figcaption>5a adımındaki kuralın örneği: x^(β−1) büyüklüğünde bir kalan, β'nın sağındaki sıfırları dışlar. Kaydırıcıyı −1/2'ye doğru çekin: gölgeli bölge ½'ye yaklaşır. Her ε > 0 için geçerli bir sınır ½'nin sağındaki her noktaya ulaşır, doğrunun kendisine hiçbir zaman.</figcaption>
</figure>
<script>
(function () {
  var f = document.getElementById('exp-tr'); if (!f) return;
  var r = f.querySelector('input'), out = f.querySelector('[data-out]'), rd = f.querySelector('[data-read]');
  var ex = f.querySelector('[data-ex]'), bl = f.querySelector('[data-b]'), bt = f.querySelector('[data-bl]'),
      exl = f.querySelector('[data-exl]'), pt = f.querySelector('[data-pt]');
  function X(v) { return 140 + v * 400; }
  function fmt(v, d) { return v.toFixed(d).replace('-', '−').replace(".", ","); }
  function upd() {
    var e = parseFloat(r.value), b = 1 + e;
    ex.setAttribute('x', X(b)); ex.setAttribute('width', X(1) - X(b));
    bl.setAttribute('x1', X(b)); bl.setAttribute('x2', X(b));
    bt.setAttribute('x', X(b)); bt.textContent = 'β = ' + fmt(b, 3);
    exl.setAttribute('x', (X(b) + X(1)) / 2); exl.style.display = (X(1) - X(b)) > 120 ? '' : 'none';
    out.textContent = 'üs ' + fmt(e, 3);
    var inside = 0.51 > b;
    pt.classList.toggle('in', inside);
    rd.textContent = 'Ölçüt Re s > ' + fmt(b, 3) + ' bölgesindeki sıfırları dışlıyor. 0,51 + 10i noktası ' + (inside ? 'dışlanan bölgenin içinde.' : 'henüz dışlanmadı.');
  }
  r.addEventListener('input', upd);
  f.querySelectorAll('[data-set]').forEach(function (btn) {
    btn.addEventListener('click', function () { r.value = btn.dataset.set; upd(); });
  });
  upd();
})();
</script>
    <p>4. adım ilk satırı her ε &gt; 0 için verdiğinden, Re s &gt; ½ bölgesinde sıfır yok. Örneğin gerçel
    kısmı 0,51 olan bir sıfır bulunduğunu varsayalım. ε = 0,005 seçilirse ölçüt 0,505'in sağını sıfırsız
    kılar; 0,51 de bu bölgededir. Aynı seçim ½'nin sağındaki her nokta için yapılabilir.</p>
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
    <p><a href="#tr-primer">"Başlamadan önce"</a> bölümündeki resim bu planı şerit üzerinde gösteriyor.</p>
    <ul class="plain status deep">
      <li><span class="badge b-body">gövde okundu</span> Sınırın ölçütün hipotezine uygulanması ve sonucu (<code>OneSidedBound.lean</code>; <a href="/lean-reader/kisa/matematik/ispatlar/SONUC.html">kayıt</a>).</li>
      <li><span class="badge b-stmt">önerme okundu</span> <code>Main.lean</code>, RH dahil beş teoremi sıfırsızlık sonucundan fonksiyonel denklemin simetrisiyle türetiyor.</li>
      <li><span class="badge b-open">okunmadı</span> <code>Main.lean</code>'deki simetri türetmesinin kendisi.</li>
    </ul>
  </div>
</section>

<section class="block deep">
  <div class="wrap">
    <h2 class="q">5b · Kuralın arkasındaki teknik koşullar</h2>
    <p>Stratejiyi takip etmek için 5a adımı yeterli. Bu adım R(x)'in tam olarak ne olduğunu, ağırlıklarının
    neden hiç negatif olmadığını ve yardımcı d asalının neden dikkatle seçilmesi gerektiğini söylüyor.</p>
    <p><strong>R(x) tam olarak.</strong> Kaynak, ağırlıklı ve normalize bir
    R(x) kalanını sınırlıyor: n ≤ x ve n ≡ 1 (mod q₀) için Λ(n)·(1 − (n/d)) terimlerinin, her biri
    (1/n − 1/x) ile ağırlıklanmış toplamından beklenen ana terim log x / φ(q₀) ve bir sabit çıkarılıyor.
    Λ alışılmış asal ağırlığı (asal kuvvetlerinde log p); (1 − (n/d)) çarpanı aşağıdaki yardımcı d
    asalını kullanıyor.</p>
    <p>Buradaki (n/d) <strong>sıradan bölme değil</strong>, Legendre sembolüdür: d, n'yi bölüyorsa 0; bölmüyorsa
    ve n, d modunda bir kareyse 1; kalan durumda −1 değerini alır. Bu yüzden 1 − (n/d) sırasıyla 1, 0 ya da
    2 olur; hiçbir zaman negatif değildir. Negatif olmayan, toplamdaki <em>ağırlıklardır</em>; ana terim
    çıkarıldıktan sonra R(x)'in kendisi negatif olabilir. Tek yönlü sınır yalnız R(x)'in fazla
    <em>büyük</em> olamayacağını söyler; ölçütün ihtiyacı da yalnız budur.</p>
    <p><strong>d'nin seçimi.</strong> Aday yardımcı asallar arasından, ilgili bükülmüş
    L-fonksiyonlarının karmaşık düzlemde belirlenmiş bir kutuda (Re s ≥ β, sınırlı yükseklik) sıfırı
    bulunmayan bir d seçiliyor. Sıfır yoğunluğu tahminleri uygun adayların bulunduğunu sağlıyor. Aksi
    halde bükülmüş bir L-fonksiyonunun sıfırı, dışlamak istediğimiz sıfırın analitik hesapta oluşturduğu
    <em>katkıyı</em> iptal edebilirdi; sıfırın kendisi ortadan kalkmaz, hesaptaki izi kaybolurdu.
    Pozitiflik tek başına bu iptali önlemiyor
    (<a href="https://github.com/XINMurat/sieve-to-spectrum/blob/main/docs/tr/15-deney-tohum7-pozitiflik-iptal.md">KS-07</a>).</p>
    <p class="status deep">Karmaşık karakterlerde iki dönüşümü ayırmak gerekir. Fonksiyonel denklem, L(s, χ)'nin
    ρ sıfırını eşlenik karakterin L(s, χ̄) fonksiyonundaki 1 − ρ sıfırına bağlar. Karmaşık eşlenik alma
    ilişkisi, L(s̄, χ̄) = eşlenik L(s, χ), de kullanıldığında <em>aynı</em> L(s, χ) fonksiyonunda 1 − ρ̄ sıfırı
    elde edilir. Bu ikinci dönüşüm, şekildeki aynı yükseklikte yansımadır. (Standart; bkz.
    <a href="https://dlmf.nist.gov/25.15">DLMF §25.15</a>.) ζ'nin <em>modül 1'deki</em> aşikâr karakterin
    L-fonksiyonu olduğu, dolayısıyla RH'nin özel bir durum olduğu bilgisi okuma notlarında bir yorum; kaynaktan
    okunmadı. Genel q modülündeki esas karakter için L(s, χ₀) = ζ(s) · ∏<sub>p | q</sub>(1 − p<sup>−s</sup>).</p>
    <ul class="plain status deep">
      <li><span class="badge b-stmt">önerme okundu</span> Ölçütün kendisi, R(x)'in tanımı ve d'nin seçimi; önermeden ve dosya yorumlarından (<code>Criterion.lean</code>).</li>
      <li><span class="badge b-open">okunmadı</span> Kullanılan analitik lemmaların iç ispatları: Landau lemması, sıfır yoğunluğu tahmini, ortalama kare ve istisnai sıfır sınırları.</li>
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
          <tr><td>1 · Tek yönlü sınır yeter</td><td>Adım 5a</td></tr>
          <tr><td>2 · Yardımcı kuadratik cisim, sıfır yoğunluğuyla seçilen d</td><td>Adım 2 ve 5b</td></tr>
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
    <p>x<sup>−1/3</sup>; yani β − 1 = −1/3 ve β = 2/3. 5a adımındaki kurala göre ölçüt o zaman sıfırları ½'nin değil, yalnız Re s = 2/3'ün sağında dışlardı. <span class="badge b-ill">örnek</span></p></details>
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

<script>
(function () {
  var btns = document.querySelectorAll('.route button');
  function set(r) {
    document.documentElement.classList.toggle('quick', r === 'quick');
    btns.forEach(function (b) { b.setAttribute('aria-pressed', String(b.dataset.route === r)); });
    try { localStorage.setItem('route', r); } catch (e) {}
  }
  var r = 'full';
  try { r = localStorage.getItem('route') || 'full'; } catch (e) {}
  set(r);
  btns.forEach(function (b) { b.addEventListener('click', function () { set(b.dataset.route); }); });
})();
</script>
