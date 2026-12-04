---
layout: default
title: "Case study — from a map to a reading of the Lean proof"
description: "The sequel to the Lean case: the published proof terms were read without a build, the map became a source-backed reading route, and nine reader rounds measured it. The score stopped rising after three rounds; a ten-step plan then closed the gaps underneath, a separate reader moved Q3 for the first time, and Q5 was the one large gap left until a separate reading of the shortened proof reached it."
lang: en
---

<!--
  Two panes, one content model — same rule as index.md and the other case studies.
  Every section exists in BOTH languages with the same depth.

  SOURCE NOTE: sessions of 2026-11-28 and 2026-11-29, continuing case-study-lean.
  Numbers are taken from the run's own logs and result files. Scores are the
  author's coding of text content, not reader success rates; the page says so
  where each number appears.

  SCOPE NOTE: this page is about the tools and the method, not about the proof.
  It makes no claim that the proof is correct or incorrect.
-->

<style>
.scorechart{margin:1.5rem 0}.scorechart svg{width:100%;height:auto;max-width:640px;display:block}
.scorechart .ax{font-size:12px;fill:var(--ink-soft)}.scorechart .val{font-size:13px;font-weight:600;fill:var(--ink)}
.scorechart .sub2{font-size:11px;fill:var(--ink-faint)}.scorechart figcaption{font-size:.9rem;color:var(--ink-faint);margin-top:.5rem;max-width:62ch}
.quotes blockquote{margin:1rem 0;padding:.25rem 0 .25rem 1rem;border-left:3px solid var(--line)}
.quotes blockquote p{margin:.2rem 0}.quotes cite{font-size:.9rem;color:var(--ink-faint);font-style:normal}
</style>

<div id="pane-en" lang="en">

<section class="hero">
  <div class="wrap">
    <h1>From a map to a reading</h1>
    <p class="lede">The <a href="/case-study-lean.html">first Lean case</a> ended
    with a map of 175,187 files and an honest gap: which declarations the main
    theorem really uses needs the compiled proof, and a map is not an
    explanation. This sequel closes the first half of that gap without building
    anything, and measures how far the second half moved — nine rounds of
    reading, scored against the same eight questions.</p>
    <p class="canon">Sessions 2026-11-28 and 2026-11-29 · Lean 4.33.1 · source
    <code>tamnd/riemann-lean</code> at <code>746d36d</code> · this page does not
    assess the proof.</p>
    <p><a href="/lean-ispat-anlatimi.html#en"><strong>Only after the idea? What the reading shows about the proof, in plain language →</strong></a></p>
  </div>
</section>

<section class="block">
  <div class="wrap">
    <h2>Using the published proof terms instead of a build</h2>
    <p>A full build was still out of reach. But the proof's verification record
    publishes the exported proof terms — the output of the build, not its input.
    Reading that export answers "what does this theorem use" exactly, for every
    declaration, without re-checking anything.</p>
    <ul class="plain">
      <li>A 46.9 MB challenge file first, to test the format: 37 s to index, 182 MiB of memory. Its first query found <code>sorryAx</code> — correctly: the challenge is the statement with the proof left out, and the plan had written that down before the download.</li>
      <li>Then the full solution: <strong>7.70 GB</strong> compressed, SHA-256 checked before and after unpacking; <strong>1,065,214,335</strong> expression records, indexed on disk in <strong>94.4 minutes</strong>, never held in memory. Data and index: 74.2 GB, kept out of Git.</li>
      <li>The direct proof-body chain from the top: <code>riemannHypothesis</code> → <code>rhOfAll</code> → <code>allChi</code> → <code>everyCharacter</code> → <code>everyCharacter_of_row</code> and <code>galoisLocalGlobalStrong_recParameter</code>. Type links and body links are kept apart; they answer different questions.</li>
      <li>13 declarations queried in depth, <strong>12 matched</strong> to a source file and line by name, namespace and file hash. The thirteenth is a compiler-generated <code>_proof_1</code>: its type was recovered in full, its source line was <em>not invented</em>.</li>
    </ul>
    <p>The match is by name and hash, not by meaning. The page that came out of
    it says so on every card: "semantic equivalence not independently
    checked".</p>
  </div>
</section>

<section class="block">
  <div class="wrap">
    <h2>Turning the map into a route</h2>
    <p>The dashboard from the first case gained a declarations section: pick a
    declaration, see its inputs, its result, its role in the chain, its open
    question, and one step of type or body dependencies — 248 typed links, with
    96 targets marked as <em>not yet queried</em> rather than drawn as leaves.</p>
    <p>Beside it, source-backed <strong>transition cards</strong>: short
    explanations of one mathematical step each, every one pinned to a source
    file, a line range and that file's hash. They grew round by round, from 7 to
    <strong>33</strong>, each round preserving the previous one's inputs by
    hash so that nothing could be quietly improved after it was scored.</p>
  </div>
</section>

<section class="block">
  <div class="wrap">
    <h2>Nine rounds, eight fixed questions</h2>
    <p class="sub">Each round: write an article from the dashboard only, freeze it by hash, then score it. 0 = absent, 1 = named or partial, 2 = mechanism and conditions. The author scores; these are not comprehension rates.</p>
    <div class="tablewrap">
      <table>
        <thead><tr><th>Round</th><th>Cards</th><th>Q1–Q8</th><th>Total /16</th><th>What moved</th></tr></thead>
        <tbody>
          <tr><td>1</td><td>—</td><td style="white-space:nowrap">2 0 1 1 1 1 2 2</td><td>10</td><td>Baseline. Q2 — how an arithmetic bound becomes zero-freeness — was absent.</td></tr>
          <tr><td>2</td><td>7</td><td style="white-space:nowrap">2 <strong>2</strong> 1 1 1 1 2 2</td><td>12</td><td>Q2 0→2: the central mechanism was now in the text.</td></tr>
          <tr><td>3</td><td>13</td><td style="white-space:nowrap">2 2 1 1 1 <strong>2</strong> 2 2</td><td>13</td><td>Q6: the role of the parameter 401 (its use, not its optimality).</td></tr>
          <tr><td>4</td><td>19</td><td style="white-space:nowrap">2 2 1 <strong>2</strong> 1 2 2 2</td><td>14</td><td>Q4: what exactly is being counted and bounded.</td></tr>
          <tr><td>5–9</td><td>23 → 33</td><td style="white-space:nowrap">2 2 1 2 1 2 2 2</td><td><strong>14</strong></td><td>Nothing. Fourteen more cards, no score change.</td></tr>
        </tbody>
      </table>
    </div>
<figure class="scorechart"><svg viewBox="0 0 640 250" role="img" aria-label="Total score on the eight questions per round (out of 16)" xmlns="http://www.w3.org/2000/svg">
<defs><pattern id="hatch-en" width="6" height="6" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><rect width="6" height="6" fill="var(--bg)"/><line x1="0" y1="0" x2="0" y2="6" stroke="var(--accent-2)" stroke-width="3"/></pattern></defs>
<line x1="40" x2="630" y1="118" y2="118" stroke="var(--line)" stroke-width="1"/><text x="34" y="122" text-anchor="end" class="ax">8</text>
<line x1="40" x2="630" y1="46" y2="46" stroke="var(--line)" stroke-width="1"/><text x="34" y="50" text-anchor="end" class="ax">16</text>
<line x1="40" x2="630" y1="190" y2="190" stroke="var(--ink-faint)" stroke-width="1"/><text x="34" y="194" text-anchor="end" class="ax">0</text>
<g><title>Round 1: 10/16, — cards</title><rect x="48" y="94" width="52" height="130" fill="transparent"/><path d="M56,190 V104 Q56,100 60,100 H88 Q92,100 92,104 V190 Z" fill="var(--accent-2)" stroke="none" stroke-width="1.5"/></g>
<text x="74.0" y="94" text-anchor="middle" class="val">10</text>
<text x="74.0" y="206" text-anchor="middle" class="ax">1</text><text x="74.0" y="220" text-anchor="middle" class="sub2">—</text>
<g><title>Round 2: 12/16, 7 cards</title><rect x="104" y="76" width="52" height="148" fill="transparent"/><path d="M112,190 V86 Q112,82 116,82 H144 Q148,82 148,86 V190 Z" fill="var(--accent-2)" stroke="none" stroke-width="1.5"/></g>
<text x="130.0" y="76" text-anchor="middle" class="val">12</text>
<text x="130.0" y="206" text-anchor="middle" class="ax">2</text><text x="130.0" y="220" text-anchor="middle" class="sub2">7</text>
<g><title>Round 3: 13/16, 13 cards</title><rect x="160" y="67" width="52" height="157" fill="transparent"/><path d="M168,190 V77 Q168,73 172,73 H200 Q204,73 204,77 V190 Z" fill="var(--accent-2)" stroke="none" stroke-width="1.5"/></g>
<text x="186.0" y="67" text-anchor="middle" class="val">13</text>
<text x="186.0" y="206" text-anchor="middle" class="ax">3</text><text x="186.0" y="220" text-anchor="middle" class="sub2">13</text>
<g><title>Round 4: 14/16, 19 cards</title><rect x="216" y="58" width="52" height="166" fill="transparent"/><path d="M224,190 V68 Q224,64 228,64 H256 Q260,64 260,68 V190 Z" fill="var(--accent-2)" stroke="none" stroke-width="1.5"/></g>
<text x="242.0" y="58" text-anchor="middle" class="val">14</text>
<text x="242.0" y="206" text-anchor="middle" class="ax">4</text><text x="242.0" y="220" text-anchor="middle" class="sub2">19</text>
<g><title>Round 5: 14/16, 23 cards</title><rect x="272" y="58" width="52" height="166" fill="transparent"/><path d="M280,190 V68 Q280,64 284,64 H312 Q316,64 316,68 V190 Z" fill="var(--accent-2)" stroke="none" stroke-width="1.5"/></g>
<text x="298.0" y="206" text-anchor="middle" class="ax">5</text><text x="298.0" y="220" text-anchor="middle" class="sub2">23</text>
<g><title>Round 6: 14/16, 27 cards</title><rect x="328" y="58" width="52" height="166" fill="transparent"/><path d="M336,190 V68 Q336,64 340,64 H368 Q372,64 372,68 V190 Z" fill="var(--accent-2)" stroke="none" stroke-width="1.5"/></g>
<text x="354.0" y="206" text-anchor="middle" class="ax">6</text><text x="354.0" y="220" text-anchor="middle" class="sub2">27</text>
<g><title>Round 7: 14/16, 31 cards</title><rect x="384" y="58" width="52" height="166" fill="transparent"/><path d="M392,190 V68 Q392,64 396,64 H424 Q428,64 428,68 V190 Z" fill="var(--accent-2)" stroke="none" stroke-width="1.5"/></g>
<text x="410.0" y="206" text-anchor="middle" class="ax">7</text><text x="410.0" y="220" text-anchor="middle" class="sub2">31</text>
<g><title>Round 8: 14/16, 33 cards</title><rect x="440" y="58" width="52" height="166" fill="transparent"/><path d="M448,190 V68 Q448,64 452,64 H480 Q484,64 484,68 V190 Z" fill="var(--accent-2)" stroke="none" stroke-width="1.5"/></g>
<text x="466.0" y="206" text-anchor="middle" class="ax">8</text><text x="466.0" y="220" text-anchor="middle" class="sub2">33</text>
<g><title>Round 9: 14/16, 33 cards</title><rect x="496" y="58" width="52" height="166" fill="transparent"/><path d="M504,190 V68 Q504,64 508,64 H536 Q540,64 540,68 V190 Z" fill="var(--accent-2)" stroke="none" stroke-width="1.5"/></g>
<text x="522.0" y="206" text-anchor="middle" class="ax">9</text><text x="522.0" y="220" text-anchor="middle" class="sub2">33</text>
<g><title>P09: 15/16, separate-context reader; not the same measurement as the series</title><rect x="566" y="49" width="52" height="175" fill="transparent"/><path d="M574,190 V59 Q574,55 578,55 H606 Q610,55 610,59 V190 Z" fill="url(#hatch-en)" stroke="var(--accent-2)" stroke-width="1.5"/></g>
<text x="592.0" y="49" text-anchor="middle" class="val">15</text>
<text x="592.0" y="206" text-anchor="middle" class="ax">P09</text><text x="592.0" y="220" text-anchor="middle" class="sub2">33</text>
<line x1="554" x2="554" y1="46" y2="190" stroke="var(--line)" stroke-dasharray="3 3"/>
<text x="592.0" y="236" text-anchor="middle" class="sub2">separate reader</text>
<text x="50" y="220" text-anchor="end" class="sub2">cards</text><text x="50" y="206" text-anchor="end" class="sub2">Round</text>
</svg>
<figcaption>Rounds 1–9: coding of the article the same author wrote from the dashboard. P09: coding of a separate reader's answers; same scale, different measurement. Hover a bar for detail; the numbers are in the table above.</figcaption></figure>
    <p>The flat line is the result. After round 4, every new card explained
    something real — local chains, field mappings, weighted averages — but none
    of it answered Q3 (the auxiliary prime and field) or Q5 (what Galois
    representations and geometry contribute). Adding cards to the same questions
    had stopped paying; the record says so instead of reporting 33 cards as
    progress.</p>
  </div>
</section>

<section class="block">
  <div class="wrap">
    <h2>A reader who had not seen the conversation</h2>
    <p>Every round so far had one flaw that no scoring could fix: the writer of
    the article was the same assistant that had built the cards. So the next
    step changed the reader. Two separate model sessions, with no access to the
    history, got frozen documents A (before) and B (after an edit) and the same
    six tasks; the questions, criteria and a held-back transfer question were
    hashed before the first answer.</p>
    <ul class="plain">
      <li><strong>No score increase.</strong> Reader A was already strong: T2–T6 were full marks for both. The edit made the answers cite the document more directly; it did not make them more correct.</li>
      <li>T1 — "what is <code>Ga</code>?" — stayed partial for both, and both said why: the document gave its type and role, not its definition. That is the reader being right about the text.</li>
      <li>The follow-up opened the definition: a finite sum over places of filtered <code>gain</code> terms minus <code>tau</code>, weighted. A separate reader applied it to new numbers correctly (+36 / −24) and correctly refused to conclude the sum is never negative.</li>
    </ul>
    <p>Same model family, same editor scoring: this is a reference measurement,
    not a causal effect of the skill and not a human result.</p>
  </div>
</section>

<section class="block">
  <div class="wrap quotes">
    <h2>What the readers wrote</h2>
    <p class="sub">One sentence from each frozen article, translated from the Turkish. The full texts are on the <a href="/lean-reader/">evidence pages</a>.</p>
    <blockquote><p>What cannot yet be done is to rebuild these layers into one finished mathematical argument.</p><cite>round 1 · 10/16 · <a href="/lean-reader/okuyucu-simulasyonu/MAKALE-RONTGEN-OKUMASI.html">full article (Turkish)</a></cite></blockquote>
    <blockquote><p>So the sentence "there is a bound" becomes the condition the analytic criterion actually asks for.</p><cite>round 4 · 14/16 · <a href="/lean-reader/okuyucu-simulasyonu/tur4/MAKALE-V4.html">full article (Turkish)</a></cite></blockquote>
    <blockquote><p>Since the full inner proof of Ga_bound5 was not opened in this round, we do not say "all the mathematics of the unit bound is solved".</p><cite>round 9 · 14/16 · <a href="/lean-reader/okuyucu-simulasyonu/tur9/MAKALE-V9.html">full article (Turkish)</a></cite></blockquote>
    <blockquote><p>Being able to follow the chain of uses is not the same as proving all the results it rests on.</p><cite>A/B reader · — · <a href="/lean-reader/okuyucu-simulasyonu/alti-gorev-v1/MAKALE.html">full article (Turkish)</a></cite></blockquote>
    <blockquote><p>That θ can be pushed towards 1/2 is the heart of the mechanism.</p><cite>P10 article · 15/16 · <a href="/lean-reader/okuyucu-simulasyonu/p10-makale-v1/MAKALE-P10.html">full article (Turkish)</a></cite></blockquote>
    <p>Read in order, the sentences show the same thing the scores do: the articles learned to say exactly what they had not explained before they learned to explain more of it.</p>
  </div>
</section>

<section class="block">
  <div class="wrap">
    <h2>Stop adding cards; close the gaps</h2>
    <p class="sub">The flat line said what to do next: not more cards on the same questions, but the specific gaps under them. A ten-step plan, each step with its own acceptance criterion written before the work.</p>
    <div class="tablewrap">
      <table class="prose">
        <colgroup><col style="width:30%"><col></colgroup>
        <thead><tr><th>Step</th><th>What the source showed</th></tr></thead>
        <tbody>
          <tr><td>P01 · where <code>fills</code> comes from</td>
          <td>Built once in <code>exists_refill</code>, carried by record maps to every point of the family. The path from <code>classSel</code> up to the main chain was found by text search and then confirmed, step by step, in the exported proof bodies.</td></tr>
          <tr><td>P02 · the gain and price terms</td>
          <td>The computable candidates never exceed the formal-group gains, and the price never falls below the formal price. Proved for every family once the constants are large enough.</td></tr>
          <tr><td>P03 · the place weight <code>lw</code></td>
          <td><code>log N(w) / [K:ℚ]</code>. Because <code>Σ e·f = [K:ℚ]</code>, the places over a prime always add up to <code>log p</code>, whatever the splitting.</td></tr>
          <tr><td>P04 · the auxiliary prime pair</td>
          <td>Residue classes and size windows are not enough. The pair must also be analytically good: zero-free boxes up to <code>1 − 1/400</code> for the twisted characters. Such pairs exist by a density argument.</td></tr>
          <tr><td>P05 · geometry and character layer</td>
          <td>Five local cards. One is pure counting. One is a short proof whose content sits in eleven hypotheses about mass, slopes and Hecke levels.</td></tr>
          <tr><td>P06 · Mellin and Landau</td>
          <td>The ramp transform, the sum/integral interchange, and Landau's four lemmas: Cauchy, dichotomy, nearest pole, pole asymptotics.</td></tr>
          <tr><td>P07 · 400 and 401</td>
          <td>400 is <code>377 + 22.67</code> rounded up, a sufficient exponent rather than the least one. 401 = 400 + 1 absorbs a constant, and the source allows any value ≥ 1 there.</td></tr>
          <tr><td>P08 · one reading route</td>
          <td>Prerequisites → seven steps → objects → examples → conditions → open limits, in one document linked from the dashboard.</td></tr>
          <tr><td>P09 · a new separate reader</td>
          <td>The eight questions: <code>2 2 <strong>2</strong> 2 1 2 2 2</code>. <strong>Q3 moved for the first time</strong>; Q5 stayed at 1, and the reader said why. New tasks: new numbers right, a removed-assumption task right, and three of five "established / refuted / open" calls right.</td></tr>
          <tr><td>P10 · article and three bases</td>
          <td>Against the mathematical exposition the article now matches on Q3 and still trails on Q5: 2 more, 5 same, 1 less. Against the verification record and the first case page nothing changed, because they answer different questions.</td></tr>
        </tbody>
      </table>
    </div>
    <p>One reader question deserved its own answer: to prove zero-freeness, the
    proof uses a zero-free box. Is that circular? In Lean a theorem cannot use
    itself. The box is far weaker than the result and comes from a
    "most candidates are good" argument. That argument uses mean-square bounds,
    the prime number theorem in progressions and an exceptional-zero bound. No
    RH-like hypothesis appears. Those tools were read by name and statement,
    not line by line, so the record calls it a strong signal, not a proof. The
    P09 reader classified it as "refuted", which is one step too strong.</p>
  </div>
</section>

<section class="block">
  <div class="wrap">
    <h2>An independent outline, read afterwards</h2>
    <p>On 27 November Michael Rubinstein published <a href="https://www.math.uwaterloo.ca/~mrubinst/alpoge_claude_grh/rh-outline.pdf">an outline of the shortened proof</a>
    (version 1.5.6 read here, 29 November, 48 pages). It describes the roughly
    76,000-line rewrite, not the original release mapped here, so it can be compared
    with this reading only at the level of ideas. It was read after the record was frozen.</p>
    <ul>
      <li><strong>Matches:</strong> the outline names the original's two-prime formulation (q, d)
      that this reading found; its zero-free box chosen by a zero-density estimate
      ("most d have no zero in the box") is the mechanism read here as <code>PairGood</code>,
      <code>pairEx</code> and <code>pair_share</code>; every character modulo Q must be zero-free,
      as with <code>EveryCharacter</code>; residue conditions select the auxiliary field.</li>
      <li><strong>Same gap:</strong> the outline also leaves Theorems A, B and C, with Galois
      representations and Euler systems, as sketches. That is where this reading's one large gap sits on the original (the next section reads it in the shortened proof).</li>
      <li><strong>Not confirmed:</strong> 400/401, the gain/tau and formal-group notes and <code>lw</code>
      belong to parts the rewrite replaced, so the outline neither confirms nor refutes them.</li>
    </ul>
    <p>This says the structure read from the code agrees with an expert's account of the
    analytic skeleton. It says nothing about whether the proof is correct.</p>
  </div>
</section>

<section class="block">
  <div class="wrap">
    <h2>The shortened proof, read on a separate path</h2>
    <p>On 25 November a shorter Lean proof was released: <a href="https://github.com/lsernau/grh-lean/tree/72fead102f663d5c7a407964a13dc0cf9d977207">grh-lean</a>, about 477,000 lines
    in its readable edition against 17 million. It was read on its own path, with its own map,
    notes and readers, and compared with this reading only in separate documents.</p>
    <ul>
      <li><strong>Same theorem:</strong> the file of statements, <code>Statements.lean</code>, is byte for byte
      the same in both proofs (SHA-256 <code>79ef7ca7…</code>).</li>
      <li><strong>Rewritten, not renamed:</strong> of about 23,000 declarations in the shorter proof, only the
      nine in <code>Main.lean</code> and <code>Statements.lean</code> share a name with the original. Every
      comparison is therefore by concept, never by name.</li>
      <li><strong>Six rounds, about 1,500 lines (0.3%):</strong> the main inequality and Theorems A, B and C;
      where the Galois side enters (only Theorem C, through the choice of twists); the second-moment
      argument behind B; the one-sided criterion; the single prime d and the field E; what the theta
      lifts and the geometry do.</li>
      <li><strong>"Known results" are proved inside, often in a weaker form.</strong> The repository says so
      itself. For example, Galois representations match Hecke polynomials only for most Frobenius
      elements. Whether these weaker forms agree with the literature has not been checked by anyone.</li>
    </ul>
    <p>The same eight questions, with criteria frozen before the answers, given to a reader that had not
    seen the work:</p>
    <div class="tablewrap">
      <table class="prose">
        <thead><tr><th></th><th>Q1</th><th>Q2</th><th>Q3</th><th>Q4</th><th>Q5</th><th>Q6</th><th>Q7</th><th>Q8</th></tr></thead>
        <tbody>
          <tr><td>Original, route (P09)</td><td>2</td><td>2</td><td>2</td><td>2</td><td>1</td><td>2</td><td>2</td><td>2</td></tr>
          <tr><td>Shorter, rounds 1–5</td><td>2</td><td>1</td><td>1</td><td>2</td><td>1</td><td>0*</td><td>2</td><td>2</td></tr>
          <tr><td>Shorter, after round 6</td><td>2</td><td>2</td><td>2</td><td>2</td><td>2</td><td>0*</td><td>2</td><td>2</td></tr>
        </tbody>
      </table>
    </div>
    <p>* 401 does not occur in the shorter proof; "not in the documents" was the right answer.</p>
    <p>Q5, the Galois and theta side, reached 2 for the first time on either path. Two limits apply.
    Round 6 was written for the gaps the first reader showed, so the rise means the notes now carry those
    answers, not that the method improved. And the notes describe the roles and the chain, not the proofs
    behind them. One model reader, one run, scored by the author of the notes.</p>
    <p><strong>Did the theory change?</strong> The outline names three parts the rewrite replaced. Each was read in both
    proofs, as statements and file comments, not proof bodies. In all three the principle stays and the tool gets
    simpler: lattice slopes and Harder–Narasimhan become one Gram determinant and the product formula; a bound on the
    whole Tate–Shafarevich group up to x<sup>400</sup> becomes an explicit bound on its odd part only; divisibility read
    off formal-group estimates becomes an explicit normal form for θ(ϖz). The shorter proof cites the slope-method
    literature itself (Bost, Gaudron). This is a reading finding, not a proof that the two steps are equivalent.</p>
    <p>Records: <a href="/lean-reader/kisa/">the six notes, both reader rounds and the comparisons</a> · reading route as a dashboard: <a href="https://xinmurat.github.io/rontgen/ornekler/grh-lean.html">grh-lean</a>.</p>
  </div>
</section>

<section class="block">
  <div class="wrap">
    <h2>One skeleton under both proofs</h2>
    <p>If two formalisations reach the same theorem with different tools, what stays the same is the idea of the proof.
    Six ideas were written down from both readings, each with its counterpart and source in each proof and with what breaks
    if it is removed:</p>
    <ol>
      <li><strong>A one-sided bound is enough</strong> (Landau): an upper bound on the prime-counting error already rules out zeros.</li>
      <li><strong>An auxiliary quadratic field</strong>, and a d chosen by zero density so that twisted zeros cannot cancel.</li>
      <li><strong>Forced divisibility</strong>: derivatives of CM theta functions are divisible by the inert primes.</li>
      <li><strong>Size against divisibility</strong>: a nonzero integral object has volume bounded below, its analytic size is bounded
      above, and the clash bounds the prime sum. The huge main term cancels and is never evaluated.</li>
      <li><strong>Iteration and the square root</strong>: m lifts, gain linear in m, costs quadratic; m ≈ √x gives the exponent ½.</li>
      <li><strong>Side guarantees</strong>: enough independent objects (second moment) and small denominators (Galois, Selmer).</li>
    </ol>
    <p>The shorter proof names the tradition itself: for the size-against-divisibility method its main-inequality file cites
    Bombieri 1973, the Stepanov–Bombieri proof of the Riemann hypothesis for curves over finite fields.</p>
    <p>Two tests, each with a new reader that saw only the six ideas and no names from either proof, and criteria frozen first:</p>
    <div class="tablewrap">
      <table class="prose">
        <colgroup><col style="width:46%"><col></colgroup>
        <thead><tr><th>Test</th><th>Result</th></tr></thead>
        <tbody>
          <tr><td>Twelve concrete steps from both proofs, shuffled, described in one line each by the editor</td>
          <td><strong>12/12</strong> placed on the right idea; all four pairs of different tools for one idea put together. Eight questions: 2 2 2 2 1 0* 2 0*.</td></tr>
          <tr><td>The same twelve steps as raw Lean declarations from the source, no file names; the five from the original have no comments at all</td>
          <td><strong>11/12</strong>; 5/5 on the uncommented original. The one miss sits where two ideas meet (the main inequality), at medium confidence. Unasked, the reader also split the excerpts into the two formalisations without an error.</td></tr>
        </tbody>
      </table>
    </div>
    <p>* Q6 (401) and Q8 (back to a source line) cannot be answered from a layer with no names; "not in the document" was right.</p>
    <p>What this does not show: the editor chose the twelve steps and the lines; one model reader per test, one run; the two proofs
    are not independent (both were made with model help, one from the other). The skeleton explains what is done, not why the error
    budget closes, and says nothing about correctness.</p>
    <p>Records: <a href="/lean-reader/kisa/">the invariant layer and both tests</a>.</p>
  </div>
</section>

<section class="block">
  <div class="wrap">
    <h2>Back to the research record</h2>
    <p>The first case handed the map to <a href="https://github.com/XINMurat/sieve-to-spectrum">sieve-to-spectrum</a>.
    The reading went back the same way. <strong>Kıyas</strong> turned mechanisms
    from the route, and later from the invariant layer, into seeds, and each became
    a small experiment with a protocol written before it ran:</p>
    <div class="tablewrap">
      <table class="prose">
        <colgroup><col style="width:30%"><col></colgroup>
        <thead><tr><th>Experiment</th><th>What it showed, and what it cannot</th></tr></thead>
        <tbody>
          <tr><td><a href="https://github.com/XINMurat/sieve-to-spectrum/blob/main/docs/en/13-experiment-seed5-ramp-mellin.md">KS-05 · ramp and Mellin</a></td>
          <td>The finite Λχ ramp sum and its transform agree to 1.6×10⁻⁴² in 10 cases; corrupted controls are caught. A finite sum at Re s = 2, not the critical strip.</td></tr>
          <tr><td><a href="https://github.com/XINMurat/sieve-to-spectrum/blob/main/docs/en/14-experiment-seed6-frequency-growth.md">KS-06 · frequency vs growth</a></td>
          <td>An FFT peak finds the frequency of a synthetic signal but not its growth; a separate envelope does (48/48). The growth bound is a different kind of information. Synthetic only.</td></tr>
          <tr><td><a href="https://github.com/XINMurat/sieve-to-spectrum/blob/main/docs/en/15-experiment-seed7-positivity-cancellation.md">KS-07 · positivity and cancellation</a></td>
          <td>Positive weights alone do not stop opposite residues cancelling (14/14 exact). This is why the Lean argument also needs the same pole and nonnegative multiplicities. Both proofs have the counterpart: twisted zeros enter the residue with the opposite sign, so d is chosen with a box free of them.</td></tr>
          <tr><td><a href="https://github.com/XINMurat/sieve-to-spectrum/blob/main/docs/en/16-experiment-seed8-window-blindness.md">KS-08 · good windows</a></td>
          <td>Two functions equal on every good window can grow differently between them (18/18 exact). A window condition is not a global bound. Not a counterexample to Landau.</td></tr>
          <tr><td><a href="https://github.com/XINMurat/sieve-to-spectrum/blob/main/docs/en/17-experiment-seed9-chebyshev-principle.md">KS-09 · Chebyshev's principle</a></td>
          <td>Every prime in (n, 2n] divides C(2n, n) and C(2n, n) &lt; 4<sup>n</sup>, so the prime sum is bounded above (5/5, exact integers): idea 4 in one dimension. One control is weak (it fails at n = 1 by equality); the record says so.</td></tr>
          <tr><td><a href="https://github.com/XINMurat/sieve-to-spectrum/blob/main/docs/en/18-experiment-seed10-stepanov-ingredients.md">KS-10 · Stepanov's ingredients</a></td>
          <td>The four stones of the method over 𝔽<sub>p</sub> hold (4/4; Hasse bound on 173 curves). The auxiliary polynomial itself, and so Stepanov's bound, was not built. The first run stopped at its gate because the protocol's own known value was wrong; kept and amended.</td></tr>
          <tr><td><a href="https://github.com/XINMurat/sieve-to-spectrum/blob/main/docs/en/19-experiment-seed11-gain-cost.md">KS-11 · gain against cost</a></td>
          <td>With gain linear in m and cost quadratic, the exponent is −½ (4/4); cost m³ gives −⅓, gain √m gives −¼. A cartoon of idea 5, not the proof's error terms.</td></tr>
          <tr><td><a href="https://github.com/XINMurat/sieve-to-spectrum/blob/main/docs/en/20-experiment-seed12-auxiliary-primes.md">KS-12 · auxiliary primes</a></td>
          <td>The original's 43 prime pairs come down to Seed 3's family of four characters; the shortened proof's claim that every prime dividing q₀ splits in ℚ(√−d) held for 256 primes and failed, as it should, in the neighbouring class (5/5). Residue arithmetic only.</td></tr>
        </tbody>
      </table>
    </div>
    <p>KS-05–08 were rerun from their scripts in a clean copy and gave the
    recorded results. KS-09–11 came from the invariant layer and KS-12 from a
    proposal of article 11 that had waited since 26 November. They are teaching
    checks of classical mechanisms. None of them tests RH or this proof, and each
    says what it cannot show.</p>
    <p>The shorter proof also adds a branch to the record's own story. Article 01
    of sieve-to-spectrum argues that Weil's route to RH for curves is blocked over
    ℚ, because it needs the surface C×C. The shorter proof cites Bombieri 1973,
    Stepanov's route, which needs no such surface and plays divisibility against
    size instead. The obstruction stays true; it is not the only road. See the
    <a href="https://github.com/XINMurat/sieve-to-spectrum/blob/main/docs/en/11-alpoge-proof-and-the-ladder.md">addendum to article 11</a>.</p>
  </div>
</section>

<section class="block">
  <div class="wrap">
    <h2>How the work went</h2>
    <p class="sub">Each step was started by what the one before it could not answer.</p>
    <div class="tablewrap">
      <table class="prose">
        <colgroup><col style="width:30%"><col></colgroup>
        <thead><tr><th>Step</th><th>What it found, and what it left open</th></tr></thead>
        <tbody>
          <tr><td>1 · A map of 175,187 files</td><td>The structure without a build; which declarations carry the argument was still unknown (<a href="/case-study-lean.html">first case</a>).</td></tr>
          <tr><td>2 · The proof terms, without a build</td><td>The 1.07-billion-expression export read directly: the top of the chain by its real references.</td></tr>
          <tr><td>3 · A route and 33 cards</td><td>Source-pinned transitions from arithmetic to zero-freeness, then one question and seven steps.</td></tr>
          <tr><td>4 · Nine reader rounds</td><td>The score rose from 10 to 14 of 16 and then stayed flat while the notes kept growing.</td></tr>
          <tr><td>5 · Ten steps under the gaps</td><td>A separate reader moved Q3 for the first time; Q5, the Galois and theta side, stayed at 1.</td></tr>
          <tr><td>6 · An expert's outline</td><td>Read afterwards: the analytic skeleton agreed; the same gap was a sketch there too.</td></tr>
          <tr><td>7 · The shortened proof, on its own path</td><td>Same statements byte for byte, no shared names; six rounds; Q5 reached 2 after notes written for the gaps.</td></tr>
          <tr><td>8 · Three replaced parts, read in both</td><td>Slopes → one determinant, all of Sha → its odd part, formal-group estimates → a normal form. The theory stays.</td></tr>
          <tr><td>9 · One skeleton, tested twice</td><td>Six ideas without names; 12/12 with summaries, 11/12 with raw declarations.</td></tr>
          <tr><td>10 · Back to the research record</td><td>Four more experiments in sieve-to-spectrum (KS-09–12) and a second branch beside Weil's: Stepanov's. Stepanov's bound itself is still unbuilt.</td></tr>
          <tr><td>11 · Two one-page guides</td><td>Each claim tagged as read in source, interpretation or unread; 37 citations checked. A first reader round found two gaps (the five theorems and the step to RH; why the zero-free box). After two added paragraphs a second round gave 2 on every question on both paths, Q5 included. A harder set (new numbers, version matching, read versus unread), scored by a separate model that never saw the guides, gave 10/10 to two readers: the guides carry the answers, so the ceiling is reached again. Where ½ comes from is now computed from source in the shortened proof (<a href="/lean-reader/kisa/moduller/yarim-uss-turetimi.html">note</a>). Guides: <a href="/lean-reader/rehber/LONG-GUIDE.en.html">original</a>, <a href="/lean-reader/kisa/rehber/SHORT-GUIDE.en.html">shortened</a>.</td></tr>
        <tr><td>12 · Lean as mathematics, then tested</td><td>Ten statements of the shortened proof written as mathematics and checked against the source by a separate model (7 match, 3 small differences, fixed). Numeric tests and paper mutations answered three "why this choice?" questions (ε &lt; 1/100, x₁, the constant 64). Two prediction rounds whose answers are not in the text, including unlabelled source excerpts: both readers full marks, scored by a separate model; the ceiling is reached again. Open-ended tasks with three reader models were scored three ways: a fixed answer list separated them but was biased, an open rubric was fair but hit the ceiling, and pairwise comparison by two blind graders agreed on 14 of 15 decisions and ranked the three models the same way. <a href="/lean-reader/kisa/matematik/SONUC.html">Records (Turkish)</a>, <a href="/lean-reader/kisa/matematik/acik-uclu-v1/SONUC.html">open-ended round</a>.</td></tr>
        <tr><td>13 · Proof bodies, and how much is explained</td><td>The same reader read three text versions; a combined guide + mathematics beat each alone (<a href="/lean-reader/kisa/matematik/metin-karsilastirma-v1/SONUC.html">comparison</a>). The Lean-to-mathematics translation kept 84% of 129 measured statement elements (130 listed), 97% after a revision (<a href="/lean-reader/kisa/matematik/ogeler/SONUC.html">element coverage</a>). Proof-body translations of four files (three elementary proofs, the main inequality, the Theorem C file, the Galois file), about 1,000 lines and 252 Lean steps (60 + 41 + 49 + 102), checked blind step by step: no step wrong, 97–100% fully kept, every testable algebraic step verified (<a href="/lean-reader/kisa/matematik/ispatlar/SONUC.html">elementary</a>, <a href="/lean-reader/kisa/matematik/ispatlar/ana-esitsizlik/SONUC.html">main inequality</a>, <a href="/lean-reader/kisa/matematik/ispatlar/teorem-c/SONUC.html">Theorem C</a>, <a href="/lean-reader/kisa/matematik/ispatlar/galois-bukmeler/SONUC.html">Galois side</a>). Fidelity dropped only where definitions lived in other files; supplying them, by hand or with Röntgen's new context bundle, closed the gap (<a href="/lean-reader/kisa/matematik/ispatlar/galois-bukmeler/v3/SONUC.html">three versions</a>). What was read is explained faithfully; what was read is about 0.2% of the 477,000 lines.</td></tr>
        </tbody>
      </table>
    </div>
    <p>Two habits ran through every step: the inputs were frozen and hashed before a reader saw them, and each result was written
    with what it cannot show. No human reader has tried any of it yet (P11).</p>
  </div>
</section>

<section class="block">
  <div class="wrap">
    <h2>Where it stands</h2>
    <div class="tablewrap">
      <table class="prose">
        <colgroup><col style="width:42%"><col></colgroup>
        <thead><tr><th>Done, to a stated local criterion</th><th>Open</th></tr></thead>
        <tbody>
          <tr><td>Full export downloaded, hash-checked, indexed; the top of the dependency chain read from it.</td>
          <td>Semantic equivalence of the 12 name matches; the source of <code>_proof_1</code>; tactic traces, which the export does not contain.</td></tr>
          <tr><td>K01–K08 and P01–P07: each closed against the criterion written before it. The family path, gain/price comparison, <code>lw</code>, the prime pair, the geometry cards, Mellin/Landau and 400/401 are now read from source.</td>
          <td>Inner proofs of the tools named in those steps: the Landau lemmas, the mean-square and exceptional-zero bounds, the eleven geometry hypotheses. Why 377, and why 1/400.</td></tr>
          <tr><td>Q3, the auxiliary prime and field, now carried by the document and passed on by a separate reader.</td>
          <td><strong>Q5</strong>: what the Galois representations and the theta lift do. Nine rounds and seven steps did not open it on this path. On the separate path through the shortened proof it reached 2 after six rounds. Its place in the original is now located in source: Sha lengths → <code>HypV</code> → <code>DIVinN</code> → <code>LinkDIV</code>, six cases, one integer that traps every prime (<a href="/lean-reader/moduller/rehber-iddia-denetimi.html">source audit</a>). Carried into the one-page guide, it reached 2 with a separate reader on this path too. In the original the proofs behind the roles are still unread; in the shortened proof the Theorem C file and the file that builds the twists were read, the Selmer count, odd Sha and Galois-representation files were not.</td></tr>
          <tr><td>The dashboard opens on one question and one route, in three tabs, in both languages, with no console errors and no overflow on a narrow screen.</td>
          <td>Any human reader. No participant has used the dashboard or the route; no success rate can be quoted (P11).</td></tr>
          <tr><td>The shortened proof read on its own path: six rounds, about 1,500 lines, two reader rounds, its own dashboard and 142 frozen records.</td>
          <td>Its proof bodies: four files were translated and checked blind (OneSidedBound, MainInequality, LongForms, FitTwistsExist; about 1,000 lines, 0.2% of the code); the rest only as statements and file comments. No export query and no build for this version. Whether its weakened forms of Galois-representation and Iwasawa-type results agree with the literature: unchecked, by anyone.</td></tr>
          <tr><td>Both proofs compared: the same statements, three replaced parts read in both, a six-idea skeleton tested twice (12/12, 11/12).</td>
          <td>Equivalence of the replaced parts: matched by concept, not proved. Idea 5 (where ½ comes from): in the original the chain length is m ≈ x^(1/2−ε/16), now read from source; how the exponents are derived is unread there. In the shortened proof the derivation was computed from source (m ≥ √x, log b ≈ x^ε). The two versions are not independent: both were made with model help, one from the other.</td></tr>
          <tr><td>Back in sieve-to-spectrum: eight experiments (KS-05–12) with protocols written first.</td>
          <td>Stepanov's bound itself (KS-10 built only its ingredients); a (q, d) experiment with PairGood's analytic conditions, deliberately left for later.</td></tr>
        </tbody>
      </table>
    </div>
  </div>
</section>

<section class="block">
  <div class="wrap">
    <h2>What the dashboard got wrong</h2>
    <p>Opened in a browser as a reader would, the page is ten thousand pixels
    tall, has 38 collapsible blocks, and starts with the declarations explorer
    before "Where to start". It was built to hold the evidence, and it shows:
    every card repeats seven labelled fields, a card can say "Inputs to read
    next" over an empty list, and the reader has to know what a proof body is
    before choosing it in a filter. The next version should lead with one
    question and one route, keep the evidence one click away, and be tried by
    someone who did not build it.</p>
    <p>The first two of those are done. The page now has three tabs:
    reading route, declarations, and charts and structure. The route tab
    opens on one question and seven numbered steps with previous/next links,
    and the declarations tab shows a one-line summary before the evidence.
    The route tab is 3,700 pixels instead of 10,300. Larger type and card
    sections came after the person reading said the words ran together. Two
    bugs turned up only in a real browser: a stylesheet kept hidden sections
    visible, and the sticky tab bar covered the opened card. The third item,
    someone who did not build it, is still open.</p>
  </div>
</section>

<section class="block">
  <div class="wrap">
    <h2>What these sessions cannot show</h2>
    <ul class="plain">
      <li><strong>Correctness.</strong> The export was read, not re-checked by a kernel.</li>
      <li><strong>Human understanding.</strong> Every score is text content coded by its author, or a model reader scored by the editor or by a separate model. Not a probability, not a learning effect.</li>
      <li><strong>Coverage.</strong> 13 of about a million declarations were queried; 96 named targets remain unqueried.</li>
      <li><strong>Generality.</strong> One proof in two formalisations, one machine, one model family.</li>
      <li><strong>Independent confirmation.</strong> The two formalisations share their origin; a skeleton common to both may partly reflect that, not only the mathematics.</li>
      <li><strong>The literature behind the weak forms.</strong> The shorter proof proves weaker versions of known results; that they agree with the published theorems is a claim no one here or in the repository has checked.</li>
    </ul>
  </div>
</section>

<section class="block">
  <div class="wrap">
    <h2>The artefacts</h2>
    <ul class="plain">
      <li>Export tools and the plan with its log: <code>scripts/lean_export/</code> and <code>docs/LEAN_EXPORT_PLAN.md</code> in the working copy of the mirror. Reader tests: 4/4; dashboard checks 20/20; declaration data 9/9.</li>
      <li>Reading logs, intermediate articles and the 74 GB index: kept locally; not published.</li>
      <li><a href="/lean-reader/kisa/"><strong>Evidence for the shortened proof</strong></a>: 142 frozen records in Turkish (the six reading notes, both reader rounds with their frozen tasks and criteria, the comparison documents, the invariant layer with its two tests, the two guides and their reader rounds, the mathematics text with its tests and prediction rounds, and the proof-body translations), with SHA-256 of every original. Its reading route as a dashboard: <a href="https://xinmurat.github.io/rontgen/ornekler/grh-lean.html">grh-lean</a>.</li>
      <li><a href="/lean-reader/"><strong>Evidence pages</strong></a>: 42 frozen records in Turkish (method, every round's result, the articles of rounds 1, 4 and 9, the A/B reader, the ten-step plan, the P09 answers and the P10 article), with SHA-256 of every original.</li>
      <li>Sources: <a href="https://math.mit.edu/~drew/grh/">the verification record</a> and <a href="https://lean-lang.org/doc/reference/latest/External-Kernels/">Lean's external-kernel export format</a>.</li>
      <li><a href="/case-study-lean.html">The first Lean case</a> · <a href="/">Back to the five verbs</a></li>
    </ul>
  </div>
</section>

</div>

<div id="pane-tr" lang="tr" class="pane-init">

<section class="hero">
  <div class="wrap">
    <h1>Haritadan okumaya</h1>
    <p class="lede"><a href="/case-study-lean.html#tr">İlk Lean vakası</a>
    175.187 dosyalık bir haritayla ve dürüst bir boşlukla bitmişti: ana teoremin
    hangi bildirimleri gerçekten kullandığı derlenmiş ispatı ister, harita da bir
    açıklama değildir. Bu devam vakası boşluğun ilk yarısını hiçbir şey
    derlemeden kapatıyor ve ikinci yarısının ne kadar ilerlediğini ölçüyor —
    aynı sekiz soruya karşı puanlanan dokuz okuma turu.</p>
    <p class="canon">Oturumlar 2026-11-28 ve 2026-11-29 · Lean 4.33.1 · kaynak
    <code>tamnd/riemann-lean</code>, <code>746d36d</code> · bu sayfa ispatı
    değerlendirmez.</p>
    <p><a href="/lean-ispat-anlatimi.html#tr"><strong>Yalnız fikri mi merak ediyorsunuz? Okumanın ispat hakkında gösterdikleri, sade dille →</strong></a></p>
  </div>
</section>

<section class="block">
  <div class="wrap">
    <h2>Derleme yerine yayımlanmış ispat terimleri</h2>
    <p>Tam derleme hâlâ erişilemezdi. Ama ispatın doğrulama kaydı dışa aktarılmış
    ispat terimlerini yayımlıyor — derlemenin girdisi değil, çıktısı. Bu
    dışa aktarımı okumak "bu teorem neyi kullanıyor" sorusunu her bildirim için
    tam olarak cevaplıyor, hiçbir şeyi yeniden denetlemeden.</p>
    <ul class="plain">
      <li>Önce biçimi sınamak için 46,9 MB'lık bir challenge dosyası: indeksleme 37 sn, bellek 182 MiB. İlk sorgu <code>sorryAx</code> buldu — doğru olarak: challenge, ispatı çıkarılmış önermedir ve plan bunu indirmeden önce yazmıştı.</li>
      <li>Sonra tam çözüm: sıkıştırılmış <strong>7,70 GB</strong>, açmadan önce ve sonra SHA-256 denetimi; <strong>1.065.214.335</strong> ifade kaydı, diskte <strong>94,4 dakikada</strong> indekslendi, hiç belleğe alınmadı. Veri ve indeks: 74,2 GB, Git dışında.</li>
      <li>Tepeden doğrudan ispat gövdesi zinciri: <code>riemannHypothesis</code> → <code>rhOfAll</code> → <code>allChi</code> → <code>everyCharacter</code> → <code>everyCharacter_of_row</code> ve <code>galoisLocalGlobalStrong_recParameter</code>. Tip bağları ile gövde bağları ayrı tutuldu; farklı soruları cevaplıyorlar.</li>
      <li>13 bildirim derinlemesine sorgulandı, <strong>12'si</strong> ad, namespace ve dosya hash'iyle bir kaynak dosyaya ve satıra eşlendi. On üçüncüsü derleyicinin ürettiği bir <code>_proof_1</code>: tipi eksiksiz çıkarıldı, kaynak satırı <em>uydurulmadı</em>.</li>
    </ul>
    <p>Eşleşme anlama göre değil, ad ve hash'e göre. Ortaya çıkan sayfa bunu her
    kartta söylüyor: "anlamsal eşdeğerlik bağımsız denetlenmedi".</p>
  </div>
</section>

<section class="block">
  <div class="wrap">
    <h2>Haritayı bir rotaya çevirmek</h2>
    <p>İlk vakanın panosuna bir bildirimler bölümü eklendi: bir bildirim seçin;
    girdilerini, sonucunu, zincirdeki rolünü, açık sorusunu ve bir adımlık tip
    ya da gövde bağımlılıklarını görün — türü belirtilmiş 248 bağ, yaprak gibi
    çizilmek yerine <em>henüz sorgulanmadı</em> diye işaretlenmiş 96 hedef.</p>
    <p>Yanında kaynak dayanaklı <strong>geçiş kartları</strong>: her biri tek bir
    matematiksel adımı anlatan, bir kaynak dosyaya, satır aralığına ve o dosyanın
    hash'ine bağlı kısa açıklamalar. Turdan tura 7'den <strong>33'e</strong>
    çıktılar; her tur bir öncekinin girdilerini hash'le korudu, böylece puanlanan
    hiçbir şey sonradan sessizce iyileştirilemedi.</p>
  </div>
</section>

<section class="block">
  <div class="wrap">
    <h2>Dokuz tur, sabit sekiz soru</h2>
    <p class="sub">Her tur: yalnız panodan bir makale yaz, hash'le dondur, sonra puanla. 0 = yok, 1 = adı geçiyor ya da kısmi, 2 = mekanizma ve koşullar. Puanlayan yazar; bunlar anlama oranı değil.</p>
    <div class="tablewrap">
      <table>
        <thead><tr><th>Tur</th><th>Kart</th><th>S1–S8</th><th>Toplam /16</th><th>Ne değişti</th></tr></thead>
        <tbody>
          <tr><td>1</td><td>—</td><td style="white-space:nowrap">2 0 1 1 1 1 2 2</td><td>10</td><td>Başlangıç. S2 — aritmetik bir sınırın nasıl sıfırsızlığa dönüştüğü — yoktu.</td></tr>
          <tr><td>2</td><td>7</td><td style="white-space:nowrap">2 <strong>2</strong> 1 1 1 1 2 2</td><td>12</td><td>S2 0→2: merkezi mekanizma artık metindeydi.</td></tr>
          <tr><td>3</td><td>13</td><td style="white-space:nowrap">2 2 1 1 1 <strong>2</strong> 2 2</td><td>13</td><td>S6: 401 parametresinin rolü (kullanımı, en iyiliği değil).</td></tr>
          <tr><td>4</td><td>19</td><td style="white-space:nowrap">2 2 1 <strong>2</strong> 1 2 2 2</td><td>14</td><td>S4: tam olarak neyin sayıldığı ve sınırlandığı.</td></tr>
          <tr><td>5–9</td><td>23 → 33</td><td style="white-space:nowrap">2 2 1 2 1 2 2 2</td><td><strong>14</strong></td><td>Hiçbir şey. On dört kart daha, puan değişmedi.</td></tr>
        </tbody>
      </table>
    </div>
<figure class="scorechart"><svg viewBox="0 0 640 250" role="img" aria-label="Tur başına sekiz sorunun toplam puanı (16 üzerinden)" xmlns="http://www.w3.org/2000/svg">
<defs><pattern id="hatch-tr" width="6" height="6" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><rect width="6" height="6" fill="var(--bg)"/><line x1="0" y1="0" x2="0" y2="6" stroke="var(--accent-2)" stroke-width="3"/></pattern></defs>
<line x1="40" x2="630" y1="118" y2="118" stroke="var(--line)" stroke-width="1"/><text x="34" y="122" text-anchor="end" class="ax">8</text>
<line x1="40" x2="630" y1="46" y2="46" stroke="var(--line)" stroke-width="1"/><text x="34" y="50" text-anchor="end" class="ax">16</text>
<line x1="40" x2="630" y1="190" y2="190" stroke="var(--ink-faint)" stroke-width="1"/><text x="34" y="194" text-anchor="end" class="ax">0</text>
<g><title>Tur 1: 10/16, — kart</title><rect x="48" y="94" width="52" height="130" fill="transparent"/><path d="M56,190 V104 Q56,100 60,100 H88 Q92,100 92,104 V190 Z" fill="var(--accent-2)" stroke="none" stroke-width="1.5"/></g>
<text x="74.0" y="94" text-anchor="middle" class="val">10</text>
<text x="74.0" y="206" text-anchor="middle" class="ax">1</text><text x="74.0" y="220" text-anchor="middle" class="sub2">—</text>
<g><title>Tur 2: 12/16, 7 kart</title><rect x="104" y="76" width="52" height="148" fill="transparent"/><path d="M112,190 V86 Q112,82 116,82 H144 Q148,82 148,86 V190 Z" fill="var(--accent-2)" stroke="none" stroke-width="1.5"/></g>
<text x="130.0" y="76" text-anchor="middle" class="val">12</text>
<text x="130.0" y="206" text-anchor="middle" class="ax">2</text><text x="130.0" y="220" text-anchor="middle" class="sub2">7</text>
<g><title>Tur 3: 13/16, 13 kart</title><rect x="160" y="67" width="52" height="157" fill="transparent"/><path d="M168,190 V77 Q168,73 172,73 H200 Q204,73 204,77 V190 Z" fill="var(--accent-2)" stroke="none" stroke-width="1.5"/></g>
<text x="186.0" y="67" text-anchor="middle" class="val">13</text>
<text x="186.0" y="206" text-anchor="middle" class="ax">3</text><text x="186.0" y="220" text-anchor="middle" class="sub2">13</text>
<g><title>Tur 4: 14/16, 19 kart</title><rect x="216" y="58" width="52" height="166" fill="transparent"/><path d="M224,190 V68 Q224,64 228,64 H256 Q260,64 260,68 V190 Z" fill="var(--accent-2)" stroke="none" stroke-width="1.5"/></g>
<text x="242.0" y="58" text-anchor="middle" class="val">14</text>
<text x="242.0" y="206" text-anchor="middle" class="ax">4</text><text x="242.0" y="220" text-anchor="middle" class="sub2">19</text>
<g><title>Tur 5: 14/16, 23 kart</title><rect x="272" y="58" width="52" height="166" fill="transparent"/><path d="M280,190 V68 Q280,64 284,64 H312 Q316,64 316,68 V190 Z" fill="var(--accent-2)" stroke="none" stroke-width="1.5"/></g>
<text x="298.0" y="206" text-anchor="middle" class="ax">5</text><text x="298.0" y="220" text-anchor="middle" class="sub2">23</text>
<g><title>Tur 6: 14/16, 27 kart</title><rect x="328" y="58" width="52" height="166" fill="transparent"/><path d="M336,190 V68 Q336,64 340,64 H368 Q372,64 372,68 V190 Z" fill="var(--accent-2)" stroke="none" stroke-width="1.5"/></g>
<text x="354.0" y="206" text-anchor="middle" class="ax">6</text><text x="354.0" y="220" text-anchor="middle" class="sub2">27</text>
<g><title>Tur 7: 14/16, 31 kart</title><rect x="384" y="58" width="52" height="166" fill="transparent"/><path d="M392,190 V68 Q392,64 396,64 H424 Q428,64 428,68 V190 Z" fill="var(--accent-2)" stroke="none" stroke-width="1.5"/></g>
<text x="410.0" y="206" text-anchor="middle" class="ax">7</text><text x="410.0" y="220" text-anchor="middle" class="sub2">31</text>
<g><title>Tur 8: 14/16, 33 kart</title><rect x="440" y="58" width="52" height="166" fill="transparent"/><path d="M448,190 V68 Q448,64 452,64 H480 Q484,64 484,68 V190 Z" fill="var(--accent-2)" stroke="none" stroke-width="1.5"/></g>
<text x="466.0" y="206" text-anchor="middle" class="ax">8</text><text x="466.0" y="220" text-anchor="middle" class="sub2">33</text>
<g><title>Tur 9: 14/16, 33 kart</title><rect x="496" y="58" width="52" height="166" fill="transparent"/><path d="M504,190 V68 Q504,64 508,64 H536 Q540,64 540,68 V190 Z" fill="var(--accent-2)" stroke="none" stroke-width="1.5"/></g>
<text x="522.0" y="206" text-anchor="middle" class="ax">9</text><text x="522.0" y="220" text-anchor="middle" class="sub2">33</text>
<g><title>P09: 15/16, ayrı bağlamlı okuyucu; tarihsel seriyle aynı ölçüm değil</title><rect x="566" y="49" width="52" height="175" fill="transparent"/><path d="M574,190 V59 Q574,55 578,55 H606 Q610,55 610,59 V190 Z" fill="url(#hatch-tr)" stroke="var(--accent-2)" stroke-width="1.5"/></g>
<text x="592.0" y="49" text-anchor="middle" class="val">15</text>
<text x="592.0" y="206" text-anchor="middle" class="ax">P09</text><text x="592.0" y="220" text-anchor="middle" class="sub2">33</text>
<line x1="554" x2="554" y1="46" y2="190" stroke="var(--line)" stroke-dasharray="3 3"/>
<text x="592.0" y="236" text-anchor="middle" class="sub2">ayrı okuyucu</text>
<text x="50" y="220" text-anchor="end" class="sub2">kart</text><text x="50" y="206" text-anchor="end" class="sub2">Tur</text>
</svg>
<figcaption>Tur 1–9: aynı yazarın panodan yazdığı makalenin kodlaması. P09: konuşmayı görmemiş ayrı bir okuyucunun cevaplarının kodlaması; aynı ölçek, farklı ölçüm. Çubukların üzerine gelince ayrıntı görünür; sayılar yukarıdaki tabloda.</figcaption></figure>
    <p>Düz çizgi sonucun kendisi. 4. turdan sonra her yeni kart gerçek bir şey
    açıkladı — yerel zincirler, alan eşlemeleri, ağırlıklı ortalamalar — ama
    hiçbiri S3'ü (yardımcı asal ve cisim) ya da S5'i (Galois temsillerinin ve
    geometrinin katkısı) cevaplamadı. Aynı sorulara kart eklemek artık kazanç
    getirmiyordu; kayıt 33 kartı ilerleme diye raporlamak yerine bunu
    söylüyor.</p>
  </div>
</section>

<section class="block">
  <div class="wrap">
    <h2>Konuşmayı görmemiş bir okuyucu</h2>
    <p>O ana kadarki her turun hiçbir puanlamanın düzeltemeyeceği bir kusuru
    vardı: makaleyi yazan, kartları kuran asistanın ta kendisiydi. Bu yüzden
    sonraki adım okuyucuyu değiştirdi. Geçmişe erişimi olmayan iki ayrı model
    oturumu, dondurulmuş A (önce) ve B (bir düzenlemeden sonra) belgelerini ve
    aynı altı görevi aldı; sorular, ölçütler ve saklı bir aktarım sorusu ilk
    cevaptan önce hash'lendi.</p>
    <ul class="plain">
      <li><strong>Puan artışı yok.</strong> A okuyucusu zaten güçlüydü: T2–T6 ikisinde de tam puan. Düzenleme cevapların belgeye daha doğrudan dayanmasını sağladı; daha doğru olmalarını değil.</li>
      <li>T1 — "<code>Ga</code> nedir?" — ikisinde de kısmi kaldı ve ikisi de nedenini söyledi: belge tipini ve rolünü veriyordu, tanımını değil. Bu, okuyucunun metin hakkında haklı olması.</li>
      <li>Takip çalışması tanımı açtı: yerler üzerinde, filtreden geçen <code>gain</code> terimlerinden <code>tau</code> çıkarılarak ağırlıklandırılan sonlu bir toplam. Ayrı bir okuyucu bunu yeni sayılara doğru uyguladı (+36 / −24) ve toplamın hiç negatif olmadığı sonucunu doğru olarak reddetti.</li>
    </ul>
    <p>Aynı model ailesi, puanlayan aynı düzenleyici: bu bir referans ölçümü;
    skill'in nedensel etkisi değil, bir insan sonucu da değil.</p>
  </div>
</section>

<section class="block">
  <div class="wrap quotes">
    <h2>Okuyucuların yazdıkları</h2>
    <p class="sub">Her dondurulmuş makaleden tek bir cümle, özgün hâliyle. Tam metinler <a href="/lean-reader/#tr">kanıt sayfalarında</a>.</p>
    <blockquote><p>Henüz elde edilemeyen şey ise bu katmanları tek bir tamamlanmış matematiksel argüman olarak yeniden kurabilmek.</p><cite>tur 1 · 10/16 · <a href="/lean-reader/okuyucu-simulasyonu/MAKALE-RONTGEN-OKUMASI.html#tr">tam makale</a></cite></blockquote>
    <blockquote><p>Böylece “bir sınır var” cümlesi, analitik kriterin gerçekten istediği koşula dönüşmüş olur.</p><cite>tur 4 · 14/16 · <a href="/lean-reader/okuyucu-simulasyonu/tur4/MAKALE-V4.html#tr">tam makale</a></cite></blockquote>
    <blockquote><p>Ga_bound5'in bütün iç ispatı bu turda açılmadığından “birim sınırının tüm matematiği çözüldü” demiyoruz.</p><cite>tur 9 · 14/16 · <a href="/lean-reader/okuyucu-simulasyonu/tur9/MAKALE-V9.html#tr">tam makale</a></cite></blockquote>
    <blockquote><p>Kullanım zincirini anlayabilmek, zincirin bütün temel sonuçlarını ispatlamakla aynı şey değildir.</p><cite>A/B okuyucusu · — · <a href="/lean-reader/okuyucu-simulasyonu/alti-gorev-v1/MAKALE.html#tr">tam makale</a></cite></blockquote>
    <blockquote><p>θ'nın 1/2'ye yaklaşabilmesi mekanizmanın özü.</p><cite>P10 makalesi · 15/16 · <a href="/lean-reader/okuyucu-simulasyonu/p10-makale-v1/MAKALE-P10.html#tr">tam makale</a></cite></blockquote>
    <p>Sırayla okununca cümleler puanların gösterdiğini gösteriyor: makaleler, daha çoğunu açıklamayı öğrenmeden önce, neyi açıklamadıklarını tam olarak söylemeyi öğrendi.</p>
  </div>
</section>

<section class="block">
  <div class="wrap">
    <h2>Kart eklemeyi bırak, boşlukları kapat</h2>
    <p class="sub">Düz çizgi sıradaki işi söylüyordu: aynı sorulara daha çok kart değil, onların altındaki belirli boşluklar. On adımlık bir plan; her adımın kabul ölçütü işten önce yazıldı.</p>
    <div class="tablewrap">
      <table class="prose">
        <colgroup><col style="width:30%"><col></colgroup>
        <thead><tr><th>Adım</th><th>Kaynağın gösterdiği</th></tr></thead>
        <tbody>
          <tr><td>P01 · <code>fills</code> nereden geliyor</td>
          <td><code>exists_refill</code>'de bir kez kuruluyor, kayıt dönüşümleriyle ailenin her noktasına taşınıyor. <code>classSel</code>'den ana zincire giden yol metin aramasıyla bulundu, sonra adım adım dışa aktarılmış ispat gövdelerinde doğrulandı.</td></tr>
          <tr><td>P02 · kazanç ve bedel terimleri</td>
          <td>Hesaplanabilir adaylar formal grup kazançlarını hiç aşmıyor, bedel de formal bedelin altına hiç düşmüyor. Sabitler yeterince büyük seçildiğinde her ailede kanıtlı.</td></tr>
          <tr><td>P03 · yer ağırlığı <code>lw</code></td>
          <td><code>log N(w) / [K:ℚ]</code>. <code>Σ e·f = [K:ℚ]</code> olduğundan, bir asalın üstündeki yerler ayrışma nasıl olursa olsun toplamda hep <code>log p</code> ediyor.</td></tr>
          <tr><td>P04 · yardımcı asal çifti</td>
          <td>Kalan sınıfları ve büyüklük pencereleri yetmiyor. Çift ayrıca analitik olarak iyi olmalı: bükülmüş karakterlerde <code>1 − 1/400</code>'e kadar sıfırsız kutular. Böyle çiftler bir yoğunluk argümanıyla var.</td></tr>
          <tr><td>P05 · geometri ve karakter katmanı</td>
          <td>Beş yerel kart. Biri saf sayma. Biri, içeriği kütle, eğim ve Hecke seviyesi hakkında on bir varsayımda duran kısa bir kanıt.</td></tr>
          <tr><td>P06 · Mellin ve Landau</td>
          <td>Rampa dönüşümü, toplam/integral değişimi ve Landau'nun dört lemması: Cauchy, dikotomi, en yakın kutup, kutup asimptotiği.</td></tr>
          <tr><td>P07 · 400 ve 401</td>
          <td>400, yukarı yuvarlanmış <code>377 + 22,67</code>; en küçük değil, yeterli bir üs. 401 = 400 + 1 bir sabiti emiyor; kaynak orada 1 ya da daha büyük her değere izin veriyor.</td></tr>
          <tr><td>P08 · tek okuma yolu</td>
          <td>Önkoşullar → yedi adım → nesneler → örnekler → koşullar → açık sınırlar; panodan bağlantılı tek bir belgede.</td></tr>
          <tr><td>P09 · yeni ve ayrı bir okuyucu</td>
          <td>Sekiz soru: <code>2 2 <strong>2</strong> 2 1 2 2 2</code>. <strong>Q3 ilk kez kıpırdadı</strong>; Q5 1'de kaldı ve okuyucu nedenini söyledi. Yeni görevler: yeni sayılar doğru, kaldırılan varsayım görevi doğru; "kurulmuş / reddedilmiş / açık" ayrımında beşte üç doğru.</td></tr>
          <tr><td>P10 · makale ve üç taban</td>
          <td>Matematik anlatımına karşı makale artık Q3'te eşit, Q5'te hâlâ geride: 2 fazla, 5 aynı, 1 az. Doğrulama kaydına ve ilk vaka sayfasına karşı değişiklik yok, çünkü onlar farklı sorulara cevap veriyor.</td></tr>
        </tbody>
      </table>
    </div>
    <p>Bir okuyucu sorusu kendi cevabını hak etti: sıfırsızlığı kanıtlamak için
    ispat bir sıfırsız kutu kullanıyor; bu döngüsel mi? Lean'de bir teorem
    kendini kullanamaz. Kutu sonuçtan çok daha zayıf ve "adayların çoğu iyi"
    argümanından geliyor. Bu argüman ortalama kare sınırları, aritmetik
    dizilerde asal sayı teoremi ve istisnai sıfır sınırı kullanıyor. RH benzeri
    bir varsayım görünmüyor. Bu araçlar satır satır değil, ad ve önerme
    düzeyinde okundu; kayıt bu yüzden buna kanıt değil, güçlü bir işaret diyor.
    P09 okuyucusu bunu "reddedildi" diye sınıfladı; bu bir adım fazla güçlü.</p>
  </div>
</section>

<section class="block">
  <div class="wrap">
    <h2>Sonradan okunan bağımsız bir özet</h2>
    <p>27 Kasım'da Michael Rubinstein <a href="https://www.math.uwaterloo.ca/~mrubinst/alpoge_claude_grh/rh-outline.pdf">kısaltılmış ispatın bir özetini</a> yayınladı
    (burada okunan sürüm 1.5.6, 29 Kasım, 48 sayfa). Özet, burada haritası çıkarılan özgün
    sürümü değil, yaklaşık 76 bin satırlık yeniden yazımı anlatıyor; bu yüzden bu okumayla
    ancak fikir düzeyinde karşılaştırılabilir. Kayıt dondurulduktan sonra okundu.</p>
    <ul>
      <li><strong>Örtüşen:</strong> özet, özgün sürümün bu okumada bulunan iki asallı (q, d)
      formülasyonunu anıyor; sıfır yoğunluğuyla seçilen sıfırsız kutu ("d'lerin çoğunun kutuda
      sıfırı yok"), burada <code>PairGood</code>, <code>pairEx</code> ve <code>pair_share</code> olarak
      okunan mekanizma; mod Q'daki her karakter sıfırsız olmalı (<code>EveryCharacter</code>);
      yardımcı cismi kalan koşulları seçiyor.</li>
      <li><strong>Aynı boşluk:</strong> özet de A, B, C teoremlerini, Galois temsilleri ve Euler
      sistemleriyle birlikte taslak olarak bırakıyor. Bu okumanın özgün sürümdeki tek büyük boşluğu da orada (sonraki bölüm onu kısa ispatta okuyor).</li>
      <li><strong>Doğrulanmayan:</strong> 400/401, gain/tau ve formal grup notları ile <code>lw</code>,
      yeniden yazımda değiştirilen kısımlara ait; özet bunları ne doğruluyor ne çürütüyor.</li>
    </ul>
    <p>Bu, koddan okunan yapının analitik iskelet konusunda bir uzmanın anlatımıyla tutarlı
    olduğunu söylüyor. İspatın doğruluğu hakkında bir şey söylemiyor.</p>
  </div>
</section>

<section class="block">
  <div class="wrap">
    <h2>Kısa ispat, ayrı bir yolda okundu</h2>
    <p>25 Kasım'da daha kısa bir Lean ispatı yayınlandı: <a href="https://github.com/lsernau/grh-lean/tree/72fead102f663d5c7a407964a13dc0cf9d977207">grh-lean</a>, okunabilir baskısı
    17 milyona karşı yaklaşık 477 bin satır. Kendi haritası, notları ve okuyucularıyla ayrı bir yolda okundu;
    bu okumayla yalnız ayrı belgelerde karşılaştırıldı.</p>
    <ul>
      <li><strong>Aynı teorem:</strong> ifadelerin dosyası <code>Statements.lean</code> iki ispatta bayt bayt aynı
      (SHA-256 <code>79ef7ca7…</code>).</li>
      <li><strong>Yeniden adlandırılmamış, yeniden yazılmış:</strong> kısa ispattaki yaklaşık 23 bin bildirimden yalnız
      <code>Main.lean</code> ve <code>Statements.lean</code>'deki dokuzu özgünle aynı adı taşıyor. Bu yüzden her
      karşılaştırma ad düzeyinde değil, kavram düzeyinde.</li>
      <li><strong>Altı tur, yaklaşık 1.500 satır (%0,3):</strong> ana eşitsizlik ile A, B, C teoremleri; Galois tarafının
      nereye girdiği (yalnız C'ye, bükmelerin seçimiyle); B'nin arkasındaki ikinci moment argümanı; tek yönlü ölçüt;
      tek asal d ve E cismi; theta yükseltmelerinin ve geometrinin görevi.</li>
      <li><strong>"Bilinen sonuçlar" içeride, çoğu zaman daha zayıf biçimde ispatlı.</strong> Bunu deponun kendisi söylüyor.
      Örneğin Galois temsilleri Hecke polinomlarıyla yalnızca Frobenius elemanlarının çoğunda uyuşuyor. Bu zayıf biçimlerin
      literatürle tutarlı olup olmadığını henüz kimse kontrol etmedi.</li>
    </ul>
    <p>Aynı sekiz soru, ölçütleri cevaplardan önce dondurularak, çalışmayı görmemiş bir okuyucuya verildi:</p>
    <div class="tablewrap">
      <table class="prose">
        <thead><tr><th></th><th>Q1</th><th>Q2</th><th>Q3</th><th>Q4</th><th>Q5</th><th>Q6</th><th>Q7</th><th>Q8</th></tr></thead>
        <tbody>
          <tr><td>Özgün, rota (P09)</td><td>2</td><td>2</td><td>2</td><td>2</td><td>1</td><td>2</td><td>2</td><td>2</td></tr>
          <tr><td>Kısa, tur 1–5</td><td>2</td><td>1</td><td>1</td><td>2</td><td>1</td><td>0*</td><td>2</td><td>2</td></tr>
          <tr><td>Kısa, tur 6 sonrası</td><td>2</td><td>2</td><td>2</td><td>2</td><td>2</td><td>0*</td><td>2</td><td>2</td></tr>
        </tbody>
      </table>
    </div>
    <p>* Kısa ispatta 401 yok; "belgede yok" doğru cevaptı.</p>
    <p>Galois ve theta tarafını soran Q5, iki yoldan herhangi birinde ilk kez 2 oldu. İki sınır geçerli. Tur 6, ilk okuyucunun gösterdiği
    boşluklar için yazıldı; artış notların artık bu cevapları taşıdığını gösteriyor, yöntemin iyileştiğini değil. Notlar
    görevleri ve zinciri anlatıyor, arkalarındaki ispatları değil. Tek model okuyucu, tek koşum; puanlayan notların yazarı.</p>
    <p><strong>Teori değişti mi?</strong> Özet, yeniden yazımın değiştirdiği üç parçayı adıyla veriyor. Her biri iki ispatta
    da okundu; önermeler ve dosya yorumları düzeyinde, ispat gövdeleri değil. Üçünde de ilke aynı kalıyor, araç sadeleşiyor:
    kafes eğimleri ve Harder–Narasimhan yerini tek bir Gram determinantına ve çarpım formülüne bırakıyor; x<sup>400</sup>'e
    kadar bütün Tate–Shafarevich grubu için bir sınır, yalnız tek parçası için açık bir sınıra iniyor; formal grup
    tahminlerinden okunan bölünebilirlik, θ(ϖz) için açık bir normal forma dönüşüyor. Kısa ispat eğim yönteminin literatürüne
    (Bost, Gaudron) kendisi atıf yapıyor. Bu bir okuma bulgusu; iki adımın denk olduğunun ispatı değil.</p>
    <p>Kayıtlar: <a href="/lean-reader/kisa/#tr">altı not, iki okuyucu turu ve karşılaştırmalar</a> · okuma rotası pano olarak: <a href="https://xinmurat.github.io/rontgen/ornekler/grh-lean.html#tr">grh-lean</a>.</p>
  </div>
</section>

<section class="block">
  <div class="wrap">
    <h2>İki ispatın altında tek iskelet</h2>
    <p>İki biçimlendirme aynı teoreme farklı araçlarla varıyorsa, aynı kalan şey ispatın fikridir. İki okumadan altı fikir
    çıkarıldı; her biri iki ispattaki karşılığı ve kaynağıyla, ve kaldırılırsa neyin bozulduğuyla:</p>
    <ol>
      <li><strong>Tek yönlü sınır yeter</strong> (Landau): asal sayma hatasına bir üst sınır, sıfırları zaten dışlıyor.</li>
      <li><strong>Yardımcı kuadratik cisim</strong> ve bükülmüş sıfırlar iptal edemesin diye sıfır yoğunluğuyla seçilen bir d.</li>
      <li><strong>Zorunlu bölünebilirlik</strong>: CM theta fonksiyonlarının türevleri asal kalan asallarla bölünür.</li>
      <li><strong>Boyut ile bölünebilirlik çatışması</strong>: sıfırdan farklı tam bir nesnenin hacmi aşağıdan, analitik boyutu yukarıdan
      sınırlı; çatışma asal toplamını sınırlıyor. Dev ana terim sadeleşiyor, hiç hesaplanmıyor.</li>
      <li><strong>Yineleme ve karekök</strong>: m yükseltme, kazanç m ile doğrusal, maliyet karesel; m ≈ √x, ½ üssünü veriyor.</li>
      <li><strong>Yardımcı garantiler</strong>: yeterince bağımsız nesne (ikinci moment) ve küçük paydalar (Galois, Selmer).</li>
    </ol>
    <p>Kısa ispat geleneğini kendisi adlandırıyor: boyuta karşı bölünebilirlik yöntemi için ana eşitsizlik dosyası Bombieri 1973'ü,
    yani sonlu cisimler üzerindeki eğriler için Riemann hipotezinin Stepanov–Bombieri ispatını gösteriyor.</p>
    <p>İki sınama; her birinde yalnız altı fikri gören, iki ispattan hiçbir ad görmeyen yeni bir okuyucu, ölçütler önceden dondurulmuş:</p>
    <div class="tablewrap">
      <table class="prose">
        <colgroup><col style="width:46%"><col></colgroup>
        <thead><tr><th>Sınama</th><th>Sonuç</th></tr></thead>
        <tbody>
          <tr><td>İki ispattan karışık on iki somut adım, düzenleyicinin birer satırlık özetleriyle</td>
          <td><strong>12/12</strong> doğru fikre; aynı fikrin farklı araçlarından oluşan dört çiftin dördü birlikte. Sekiz soru: 2 2 2 2 1 0* 2 0*.</td></tr>
          <tr><td>Aynı on iki adım, kaynaktan ham Lean bildirimleri olarak, dosya adı yok; özgünden gelen beşinde hiç yorum yok</td>
          <td><strong>11/12</strong>; yorumsuz özgün parçalarda 5/5. Tek kayıp iki fikrin buluştuğu yerde (ana eşitsizlik), orta güvenle. Okuyucu ayrıca, sorulmadan, parçaları iki biçimlendirmeye hatasız ayırdı.</td></tr>
        </tbody>
      </table>
    </div>
    <p>* Q6 (401) ve Q8 (kaynak satırına dönüş) ad taşımayan bir katmandan cevaplanamaz; "belgede yok" doğru cevaptı.</p>
    <p>Bunun göstermediği: on iki adımı ve satırları düzenleyici seçti; her sınamada tek model okuyucu, tek koşum; iki ispat bağımsız
    değil (ikisi de model yardımıyla, biri ötekinden yapıldı). İskelet ne yapıldığını açıklıyor, hata bütçesinin neden kapandığını değil;
    doğruluk hakkında bir şey söylemiyor.</p>
    <p>Kayıtlar: <a href="/lean-reader/kisa/#tr">değişmez katman ve iki sınaması</a>.</p>
  </div>
</section>

<section class="block">
  <div class="wrap">
    <h2>Araştırma kaydına dönüş</h2>
    <p>İlk vaka haritayı <a href="https://github.com/XINMurat/sieve-to-spectrum">sieve-to-spectrum</a>'a devretmişti.
    Okuma da aynı yoldan geri döndü. <strong>Kıyas</strong> önce rotadaki, sonra değişmez
    katmandaki mekanizmaları tohuma çevirdi; her biri, çalışmadan önce protokolü
    yazılmış küçük bir deney oldu:</p>
    <div class="tablewrap">
      <table class="prose">
        <colgroup><col style="width:30%"><col></colgroup>
        <thead><tr><th>Deney</th><th>Gösterdiği ve gösteremediği</th></tr></thead>
        <tbody>
          <tr><td><a href="https://github.com/XINMurat/sieve-to-spectrum/blob/main/docs/tr/13-deney-tohum5-ramp-mellin.md">KS-05 · rampa ve Mellin</a></td>
          <td>Sonlu Λχ ramp toplamı ile dönüşümü 10 birleşimde 1,6×10⁻⁴² farkla uyuşuyor; bozuk kontroller yakalanıyor. Re s = 2'de sonlu bir toplam; kritik şerit değil.</td></tr>
          <tr><td><a href="https://github.com/XINMurat/sieve-to-spectrum/blob/main/docs/tr/14-deney-tohum6-frekans-buyume.md">KS-06 · frekans ve büyüme</a></td>
          <td>FFT tepesi sentetik sinyalin frekansını buluyor, büyümesini bulmuyor; ayrı bir zarf ölçümü buluyor (48/48). Büyüme sınırı başka türden bir bilgi. Yalnız sentetik.</td></tr>
          <tr><td><a href="https://github.com/XINMurat/sieve-to-spectrum/blob/main/docs/tr/15-deney-tohum7-pozitiflik-iptal.md">KS-07 · pozitiflik ve iptal</a></td>
          <td>Pozitif ağırlıklar tek başına zıt rezidülerin iptalini durdurmuyor (14/14 tam). Lean'deki argüman bu yüzden ayrıca aynı kutup ve negatif olmayan çokluk istiyor. İki ispatta da karşılığı var: bükülmüş sıfırlar kalıntıya ters işaretle giriyor, bu yüzden d onlardan arınmış bir kutuyla seçiliyor.</td></tr>
          <tr><td><a href="https://github.com/XINMurat/sieve-to-spectrum/blob/main/docs/tr/16-deney-tohum8-pencere-korlugu.md">KS-08 · iyi pencereler</a></td>
          <td>Her iyi pencerede eşit iki fonksiyon aralarda farklı büyüyebilir (18/18 tam). Pencere koşulu küresel bir sınır değil. Landau'nun karşıörneği değil.</td></tr>
          <tr><td><a href="https://github.com/XINMurat/sieve-to-spectrum/blob/main/docs/tr/17-deney-tohum9-chebyshev-ilkesi.md">KS-09 · Chebyshev ilkesi</a></td>
          <td>(n, 2n] aralığındaki her asal C(2n, n)'yi böler ve C(2n, n) &lt; 4<sup>n</sup>; asal toplamı yukarıdan sınırlanır (5/5, tam tamsayı): 4. fikir tek boyutta. Bir kontrol zayıf (n = 1'de eşitlikle çöküyor); kayıt bunu söylüyor.</td></tr>
          <tr><td><a href="https://github.com/XINMurat/sieve-to-spectrum/blob/main/docs/tr/18-deney-tohum10-stepanov-parcalari.md">KS-10 · Stepanov'un parçaları</a></td>
          <td>Yöntemin dört taşı 𝔽<sub>p</sub> üzerinde yerinde (4/4; 173 eğride Hasse sınırı). Yardımcı polinomun kendisi, dolayısıyla Stepanov sınırı kurulmadı. İlk koşu kapıda durdu, çünkü protokolün bilinen değeri yanlıştı; saklandı ve düzeltildi.</td></tr>
          <tr><td><a href="https://github.com/XINMurat/sieve-to-spectrum/blob/main/docs/tr/19-deney-tohum11-kazanc-maliyet.md">KS-11 · kazanç ve maliyet</a></td>
          <td>Kazanç m ile doğrusal, maliyet karesel olunca üs −½ (4/4); maliyet m³ ise −⅓, kazanç √m ise −¼. 5. fikrin karikatürü, ispatın hata terimleri değil.</td></tr>
          <tr><td><a href="https://github.com/XINMurat/sieve-to-spectrum/blob/main/docs/tr/20-deney-tohum12-yardimci-asallar.md">KS-12 · yardımcı asallar</a></td>
          <td>Özgün sürümün 43 asal çifti Tohum 3'ün dört karakterlik ailesine iniyor; kısa ispatın "q₀'ı bölen her asal ℚ(√−d)'de ayrışır" iddiası 256 asalda tuttu, komşu sınıfta beklendiği gibi tutmadı (5/5). Yalnız kalan aritmetiği.</td></tr>
        </tbody>
      </table>
    </div>
    <p>KS-05–08 temiz bir kopyada betiklerinden yeniden çalıştırıldı ve kayıtlı
    sonuçları verdi. KS-09–11 değişmez katmandan, KS-12 ise 11. yazının 26 Kasım'dan
    beri bekleyen bir önerisinden geldi. Klasik mekanizmaların öğretici kontrolleri
    bunlar. Hiçbiri RH'yi ya da bu ispatı sınamıyor; her biri neyi gösteremediğini yazıyor.</p>
    <p>Kısa ispat, kaydın kendi hikâyesine de bir kol ekliyor. sieve-to-spectrum'un 01.
    yazısı, Weil'in eğriler için RH yolunun ℚ'da tıkandığını savunuyor, çünkü C×C
    yüzeyine ihtiyaç duyuyor. Kısa ispat Bombieri 1973'e, yani Stepanov'un yoluna atıf
    yapıyor; bu yol öyle bir yüzey istemiyor, onun yerine bölünebilirliği boyutla
    çatıştırıyor. Engel tespiti doğru kalıyor; ama tek yol o değil. Bkz.
    <a href="https://github.com/XINMurat/sieve-to-spectrum/blob/main/docs/tr/11-alpoge-ispati-ve-merdiven.md">11. yazının eki</a>.</p>
  </div>
</section>

<section class="block">
  <div class="wrap">
    <h2>Çalışma nasıl ilerledi</h2>
    <p class="sub">Her adımı, bir öncekinin cevaplayamadığı soru başlattı.</p>
    <div class="tablewrap">
      <table class="prose">
        <colgroup><col style="width:30%"><col></colgroup>
        <thead><tr><th>Adım</th><th>Ne buldu, neyi açık bıraktı</th></tr></thead>
        <tbody>
          <tr><td>1 · 175.187 dosyalık harita</td><td>Derlemesiz yapı; argümanı hangi bildirimlerin taşıdığı hâlâ bilinmiyordu (<a href="/case-study-lean.html#tr">ilk vaka</a>).</td></tr>
          <tr><td>2 · Derlemesiz ispat terimleri</td><td>1,07 milyar ifadelik dışa aktarım doğrudan okundu: zincirin tepesi gerçek referanslarıyla.</td></tr>
          <tr><td>3 · Bir rota ve 33 kart</td><td>Aritmetikten sıfırsızlığa kaynağa bağlı geçişler; sonra tek soru ve yedi adım.</td></tr>
          <tr><td>4 · Dokuz okuyucu turu</td><td>Puan 16'da 10'dan 14'e çıktı, sonra notlar büyürken düz kaldı.</td></tr>
          <tr><td>5 · Boşlukların altına on adım</td><td>Ayrı bir okuyucu Q3'ü ilk kez kıpırdattı; Galois ve theta tarafını soran Q5 1'de kaldı.</td></tr>
          <tr><td>6 · Bir uzmanın özeti</td><td>Sonradan okundu: analitik iskelet örtüştü; aynı boşluk orada da taslaktı.</td></tr>
          <tr><td>7 · Kısa ispat, kendi yolunda</td><td>İfadeler bayt bayt aynı, ortak ad yok; altı tur; boşluklar için yazılan notlardan sonra Q5 2 oldu.</td></tr>
          <tr><td>8 · Değişen üç parça, ikisinde de okundu</td><td>Eğimler → tek determinant, bütün Sha → tek parçası, formal grup tahminleri → normal form. Teori aynı kalıyor.</td></tr>
          <tr><td>9 · Tek iskelet, iki kez sınandı</td><td>Adsız altı fikir; özetlerle 12/12, ham bildirimlerle 11/12.</td></tr>
          <tr><td>10 · Araştırma kaydına dönüş</td><td>sieve-to-spectrum'da dört deney daha (KS-09–12) ve Weil'in yanında ikinci bir kol: Stepanov'unki. Stepanov sınırının kendisi hâlâ kurulmadı.</td></tr>
          <tr><td>11 · Tek sayfalık iki rehber</td><td>Her iddia "kaynakta okundu", "yorum" ya da "okunmadı" diye etiketli; 37 atıf denetlendi. İlk okuyucu turu iki boşluk buldu (beş teorem ve RH'ye geçiş; sıfırsız kutunun nedeni). İki paragraf eklendikten sonra ikinci tur iki yolda da her soruda 2 verdi, Q5 dahil. Daha zor bir set (yeni sayılar, sürüm eşleştirme, okunan ve okunmayan), rehberleri hiç görmemiş ayrı bir modelce puanlandı ve iki okuyucuya 10/10 verdi: cevaplar rehberde olduğu için tavana yine dayanıldı. ½'nin nereden geldiği kısa ispatta artık kaynaktan hesaplandı (<a href="/lean-reader/kisa/moduller/yarim-uss-turetimi.html">not</a>). Rehberler: <a href="/lean-reader/rehber/UZUN-REHBER.html">özgün</a>, <a href="/lean-reader/kisa/rehber/KISA-REHBER.html">kısa</a>.</td></tr>
        <tr><td>12 · Lean'den matematiğe, sonra test</td><td>Kısa ispatın on önermesi matematik notasyonuyla yazıldı ve ayrı bir modelce kaynakla karşılaştırıldı (7 uyuşuyor, 3 küçük fark, düzeltildi). Sayısal testler ve kâğıt mutasyonları üç "neden bu seçim?" sorusunu cevapladı (ε &lt; 1/100, x₁, 64 sabiti). Cevapları metinde yazmayan iki tahmin turu, adsız kaynak parçaları dahil: iki okuyucu da tam puan, puanlayan ayrı bir model; tavana yine ulaşıldı. Üç farklı model okuyucuyla açık uçlu görevler üç yolla puanlandı: sabit cevap listesi ayırt etti ama yanlıydı, açık ölçüt adildi ama tavana dayandı, iki kör puanlayıcıyla çift karşılaştırma 15 kararın 14'ünde uyuştu ve üç modeli aynı sırayla dizdi. <a href="/lean-reader/kisa/matematik/SONUC.html">Kayıtlar</a>, <a href="/lean-reader/kisa/matematik/acik-uclu-v1/SONUC.html">açık uçlu tur</a>.</td></tr>
        <tr><td>13 · İspat gövdeleri ve ne kadarının açıklandığı</td><td>Aynı okuyucu üç metin sürümünü okudu; rehber ile matematik metnini birleştiren belge ikisini de geçti (<a href="/lean-reader/kisa/matematik/metin-karsilastirma-v1/SONUC.html">karşılaştırma</a>). Lean'den matematiğe çeviri ölçülen 129 önerme öğesinin (130 listelendi) %84'ünü, düzeltmeden sonra %97'sini taşıdı (<a href="/lean-reader/kisa/matematik/ogeler/SONUC.html">öğe kapsamı</a>). Dört dosyanın ispat gövdesi çevirisi (üç elementer ispat, ana eşitsizlik, Teorem C dosyası, Galois dosyası), yaklaşık 1.000 satır ve 252 Lean adımı (60 + 41 + 49 + 102), kör olarak adım adım denetlendi: yanlış adım yok, %97–100 tam korunmuş, sınanabilen her cebirsel adım doğrulandı (<a href="/lean-reader/kisa/matematik/ispatlar/SONUC.html">elementer</a>, <a href="/lean-reader/kisa/matematik/ispatlar/ana-esitsizlik/SONUC.html">ana eşitsizlik</a>, <a href="/lean-reader/kisa/matematik/ispatlar/teorem-c/SONUC.html">Teorem C</a>, <a href="/lean-reader/kisa/matematik/ispatlar/galois-bukmeler/SONUC.html">Galois tarafı</a>). Sadakat yalnız tanımların başka dosyalarda olduğu yerde düştü; tanımları vermek, elle ya da Röntgen'in yeni bağlam paketiyle, açığı kapattı (<a href="/lean-reader/kisa/matematik/ispatlar/galois-bukmeler/v3/SONUC.html">üç sürüm</a>). Okunan yer sadakatle açıklanıyor; okunan yer 477.000 satırın yaklaşık %0,2'si.</td></tr>
        </tbody>
      </table>
    </div>
    <p>Her adımda iki alışkanlık sürdü: girdiler okuyucu görmeden önce donduruldu ve hash'lendi, ve her sonuç gösteremediğiyle birlikte
    yazıldı. Bunların hiçbirini henüz bir insan okuyucu denemedi (P11).</p>
  </div>
</section>

<section class="block">
  <div class="wrap">
    <h2>Neredeyiz</h2>
    <div class="tablewrap">
      <table class="prose">
        <colgroup><col style="width:42%"><col></colgroup>
        <thead><tr><th>Belirtilmiş yerel ölçüte göre tamam</th><th>Açık</th></tr></thead>
        <tbody>
          <tr><td>Tam dışa aktarım indirildi, hash'i denetlendi, indekslendi; bağımlılık zincirinin tepesi oradan okundu.</td>
          <td>12 ad eşleşmesinin anlamsal eşdeğerliği; <code>_proof_1</code>'in kaynağı; dışa aktarımda bulunmayan taktik izleri.</td></tr>
          <tr><td>K01–K08 ve P01–P07: her biri, işten önce yazılmış ölçütüne göre kapandı. Aile yolu, kazanç/bedel karşılaştırması, <code>lw</code>, asal çifti, geometri kartları, Mellin/Landau ve 400/401 artık kaynaktan okunmuş durumda.</td>
          <td>Bu adımlarda adı geçen araçların iç kanıtları: Landau lemmaları, ortalama kare ve istisnai sıfır sınırları, on bir geometri varsayımı. Neden 377, neden 1/400.</td></tr>
          <tr><td>Q3, yardımcı asal ve cisim: belge artık taşıyor, ayrı bir okuyucu da aktardı.</td>
          <td><strong>Q5</strong>: Galois temsillerinin ve theta yükseltmesinin ne yaptığı. Bu yolda dokuz tur ve yedi adım bunu açamadı. Kısa ispattaki ayrı yolda altı turdan sonra 2 oldu. Özgündeki yeri artık kaynakta bulundu: Sha uzunlukları → <code>HypV</code> → <code>DIVinN</code> → <code>LinkDIV</code>, altı vaka, bütün asalları hapseden tek bir tamsayı (<a href="/lean-reader/moduller/rehber-iddia-denetimi.html">kaynak denetimi</a>). Tek sayfalık rehbere taşınınca bu yolda da ayrı bir okuyucuyla 2 oldu. Özgünde görevlerin arkasındaki ispatlar hâlâ okunmadı; kısa ispatta Teorem C dosyası ve bükmeleri kuran dosya okundu, Selmer sayımı, tek Sha ve Galois temsillerinin dosyaları okunmadı.</td></tr>
          <tr><td>Pano tek bir soru ve tek bir rotayla, üç sekmede, iki dilde, konsol hatası olmadan ve dar ekranda taşmadan açılıyor.</td>
          <td>Herhangi bir insan okuyucu. Panoyu ya da rotayı hiçbir katılımcı kullanmadı; bir başarı oranı söylenemez (P11).</td></tr>
          <tr><td>Kısa ispat kendi yolunda okundu: altı tur, yaklaşık 1.500 satır, iki okuyucu turu, kendi panosu ve 142 dondurulmuş kayıt.</td>
          <td>İspat gövdeleri: dört dosya çevrildi ve kör denetlendi (OneSidedBound, MainInequality, LongForms, FitTwistsExist; yaklaşık 1.000 satır, kodun %0,2'si); geri kalanı yalnız önerme ve dosya yorumu düzeyinde. Bu sürüm için export sorgusu ve derleme yapılmadı. Galois temsilleri ve Iwasawa tipi sonuçların zayıflatılmış biçimlerinin literatürle tutarlılığı: kimse tarafından denetlenmedi.</td></tr>
          <tr><td>İki ispat karşılaştırıldı: aynı ifadeler, değişen üç parça ikisinde de okundu, altı fikirlik iskelet iki kez sınandı (12/12, 11/12).</td>
          <td>Değişen parçaların denkliği: kavram düzeyinde eşleşti, ispatlanmadı. Fikir 5 (½'nin nereden geldiği): özgünde zincir uzunluğu m ≈ x^(1/2−ε/16), artık kaynaktan okundu; orada üslerin nasıl türetildiği okunmadı. Kısa ispatta türetme kaynaktan hesaplandı (m ≥ √x, log b ≈ x^ε). İki sürüm bağımsız değil: ikisi de model yardımıyla, biri ötekinden yapıldı.</td></tr>
          <tr><td>sieve-to-spectrum'a dönüş: protokolleri önceden yazılmış sekiz deney (KS-05–12).</td>
          <td>Stepanov sınırının kendisi (KS-10 yalnız parçalarını kurdu); PairGood'un analitik koşullarıyla bir (q, d) deneyi, bilerek sonraya bırakıldı.</td></tr>
        </tbody>
      </table>
    </div>
  </div>
</section>

<section class="block">
  <div class="wrap">
    <h2>Panonun yanlış yaptığı</h2>
    <p>Bir okuyucunun açacağı gibi tarayıcıda açıldığında sayfa on bin piksel
    uzunluğunda, 38 katlanır blok içeriyor ve "Nereden başlamalı"dan önce
    bildirim gezginiyle açılıyor. Kanıtı taşımak için kuruldu ve bu belli
    oluyor: her kart yedi etiketli alanı tekrarlıyor, bir kart boş bir listenin
    üstünde "Sonra okunacak girdiler" diyebiliyor, okuyucu filtrede seçmeden
    önce ispat gövdesinin ne olduğunu bilmek zorunda. Sonraki sürüm tek bir soru
    ve tek bir rotayla açılmalı, kanıtı bir tık uzakta tutmalı ve onu kurmamış
    biri tarafından denenmeli.</p>
    <p>İlk ikisi yapıldı. Sayfa artık üç sekmeli: okuma rotası, bildirimler,
    grafikler ve yapı. Rota sekmesi tek bir soru ve önceki/sonraki
    bağlantılı yedi numaralı adımla açılıyor; bildirimler sekmesi kanıttan önce
    tek satırlık bir özet gösteriyor. Rota sekmesi 10.300 yerine 3.700 piksel.
    Daha büyük yazı ve kart bölümler, okuyan kişi sözcüklerin birbirine
    karıştığını söyleyince geldi. İki hata ancak gerçek bir tarayıcıda çıktı:
    bir stil kuralı gizli bölümleri görünür tutuyordu ve yapışkan sekme çubuğu
    açılan kartı örtüyordu. Üçüncüsü, onu kurmamış birinin denemesi, hâlâ
    açık.</p>
  </div>
</section>

<section class="block">
  <div class="wrap">
    <h2>Bu oturumların gösteremedikleri</h2>
    <ul class="plain">
      <li><strong>Doğruluk.</strong> Dışa aktarım okundu, bir çekirdekle yeniden denetlenmedi.</li>
      <li><strong>İnsan anlayışı.</strong> Her puan, yazarının kodladığı metin içeriği ya da düzenleyicinin veya ayrı bir modelin puanladığı bir model okuyucu. Olasılık değil, öğrenme etkisi değil.</li>
      <li><strong>Kapsam.</strong> Yaklaşık bir milyon bildirimin 13'ü sorgulandı; adı geçen 96 hedef sorgulanmadı.</li>
      <li><strong>Genellik.</strong> İki biçimlendirmede tek ispat, tek makine, tek model ailesi.</li>
      <li><strong>Bağımsız doğrulama.</strong> İki biçimlendirme aynı kökenden geliyor; ikisinde ortak çıkan iskelet kısmen bunu yansıtıyor olabilir, yalnız matematiği değil.</li>
      <li><strong>Zayıf biçimlerin arkasındaki literatür.</strong> Kısa ispat bilinen sonuçların daha zayıf biçimlerini kanıtlıyor; bunların yayımlanmış teoremlerle tutarlı olduğu, ne burada ne depoda denetlenmiş bir iddia.</li>
    </ul>
  </div>
</section>

<section class="block">
  <div class="wrap">
    <h2>Artefaktlar</h2>
    <ul class="plain">
      <li>Dışa aktarım araçları ve günlüğüyle plan: aynanın çalışma kopyasında <code>scripts/lean_export/</code> ve <code>docs/LEAN_EXPORT_PLAN.md</code>. Okuyucu testleri 4/4; pano denetimleri 20/20; bildirim verisi 9/9.</li>
      <li>Okuma günlükleri, ara makaleler ve 74 GB'lık indeks: yerelde; yayımlanmadı.</li>
      <li><a href="/lean-reader/kisa/#tr"><strong>Kısa ispatın kanıtları</strong></a>: 142 dondurulmuş kayıt (altı okuma notu, dondurulmuş görev ve ölçütleriyle iki okuyucu turu, karşılaştırma belgeleri, değişmez katman ve iki sınaması, iki rehber ve okuyucu turları, matematik metni ile testleri ve tahmin turları, ispat gövdesi çevirileri), her özgünün SHA-256'sıyla. Okuma rotası pano olarak: <a href="https://xinmurat.github.io/rontgen/ornekler/grh-lean.html#tr">grh-lean</a>.</li>
      <li><a href="/lean-reader/#tr"><strong>Kanıt sayfaları</strong></a>: 42 dondurulmuş kayıt (yöntem, her turun sonucu, tur 1, 4 ve 9 makaleleri, A/B okuyucusu, on adımlık plan, P09 cevapları ve P10 makalesi); her özgün dosyanın SHA-256'sıyla.</li>
      <li>Kaynaklar: <a href="https://math.mit.edu/~drew/grh/">doğrulama kaydı</a> ve <a href="https://lean-lang.org/doc/reference/latest/External-Kernels/">Lean'in dış çekirdek dışa aktarım biçimi</a>.</li>
      <li><a href="/case-study-lean.html#tr">İlk Lean vakası</a> · <a href="/">Beş fiile dön</a></li>
    </ul>
  </div>
</section>

</div>
