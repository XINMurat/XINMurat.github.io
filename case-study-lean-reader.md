---
layout: default
title: "Case study — from a map to a reading of the Lean proof"
description: "The sequel to the Lean case: the published proof terms were downloaded and indexed without rebuilding, the map was turned into a source-backed reading route, and nine reader rounds measured what that route explains. The scores rose for three rounds and then stopped; the page says where and why."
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
  <div class="wrap">
    <h2>Where it stands</h2>
    <div class="tablewrap">
      <table class="prose">
        <colgroup><col style="width:42%"><col></colgroup>
        <thead><tr><th>Done, to a stated local criterion</th><th>Open</th></tr></thead>
        <tbody>
          <tr><td>Full export downloaded, hash-checked, indexed; the top of the dependency chain read from it.</td>
          <td>Semantic equivalence of the 12 name matches; the source of <code>_proof_1</code>; tactic traces, which the export does not contain.</td></tr>
          <tr><td>K01 (the main-term identity) and K02 (the direct producer of <code>Frame_at</code>) explained from source.</td>
          <td>K03–K08: geometry and character bounds, analytic infrastructure, the exponent 400. Closing two of eight does not mean a quarter is understood.</td></tr>
          <tr><td><code>Ga</code>, <code>gain</code> and <code>tau</code> formulas and the conditions under which they are filled.</td>
          <td>Their geometric lower bounds; the <code>lw</code> normalisation; the final family's construction path (in progress).</td></tr>
          <tr><td>The dashboard opens with no console errors, in both languages, on a narrow screen.</td>
          <td>Any human reader. No participant has used the dashboard or the route; no success rate can be quoted.</td></tr>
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
  </div>
</section>

<section class="block">
  <div class="wrap">
    <h2>What these sessions cannot show</h2>
    <ul class="plain">
      <li><strong>Correctness.</strong> The export was read, not re-checked by a kernel.</li>
      <li><strong>Human understanding.</strong> Every score is text content coded by its author, or a model reader scored by the editor. Not a probability, not a learning effect.</li>
      <li><strong>Coverage.</strong> 13 of about a million declarations were queried; 96 named targets remain unqueried.</li>
      <li><strong>Generality.</strong> One proof, one machine, one model family.</li>
    </ul>
  </div>
</section>

<section class="block">
  <div class="wrap">
    <h2>The artefacts</h2>
    <ul class="plain">
      <li>Export tools and the plan with its log: <code>scripts/lean_export/</code> and <code>docs/LEAN_EXPORT_PLAN.md</code> in the working copy of the mirror. Reader tests: 4/4; dashboard checks 20/20; declaration data 9/9.</li>
      <li>Rounds, frozen articles, hashes and comparisons: kept locally beside the 74 GB index; not yet published.</li>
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
  <div class="wrap">
    <h2>Neredeyiz</h2>
    <div class="tablewrap">
      <table class="prose">
        <colgroup><col style="width:42%"><col></colgroup>
        <thead><tr><th>Belirtilmiş yerel ölçüte göre tamam</th><th>Açık</th></tr></thead>
        <tbody>
          <tr><td>Tam dışa aktarım indirildi, hash'i denetlendi, indekslendi; bağımlılık zincirinin tepesi oradan okundu.</td>
          <td>12 ad eşleşmesinin anlamsal eşdeğerliği; <code>_proof_1</code>'in kaynağı; dışa aktarımda bulunmayan taktik izleri.</td></tr>
          <tr><td>K01 (ana terim özdeşliği) ve K02 (<code>Frame_at</code>'in doğrudan üreticisi) kaynaktan açıklandı.</td>
          <td>K03–K08: geometri ve karakter sınırları, analitik altyapı, 400 üssü. Sekizden ikisinin kapanması dörtte birin anlaşıldığı demek değil.</td></tr>
          <tr><td><code>Ga</code>, <code>gain</code> ve <code>tau</code> formülleri ve hangi koşullarda doldurulduğu.</td>
          <td>Geometrik alt sınırları; <code>lw</code> normalizasyonu; nihai ailenin kuruluş yolu (sürüyor).</td></tr>
          <tr><td>Pano iki dilde, dar ekranda, konsol hatası olmadan açılıyor.</td>
          <td>Herhangi bir insan okuyucu. Panoyu ya da rotayı hiçbir katılımcı kullanmadı; bir başarı oranı söylenemez.</td></tr>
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
  </div>
</section>

<section class="block">
  <div class="wrap">
    <h2>Bu oturumların gösteremedikleri</h2>
    <ul class="plain">
      <li><strong>Doğruluk.</strong> Dışa aktarım okundu, bir çekirdekle yeniden denetlenmedi.</li>
      <li><strong>İnsan anlayışı.</strong> Her puan, yazarının kodladığı metin içeriği ya da düzenleyicinin puanladığı bir model okuyucu. Olasılık değil, öğrenme etkisi değil.</li>
      <li><strong>Kapsam.</strong> Yaklaşık bir milyon bildirimin 13'ü sorgulandı; adı geçen 96 hedef sorgulanmadı.</li>
      <li><strong>Genellik.</strong> Tek ispat, tek makine, tek model ailesi.</li>
    </ul>
  </div>
</section>

<section class="block">
  <div class="wrap">
    <h2>Artefaktlar</h2>
    <ul class="plain">
      <li>Dışa aktarım araçları ve günlüğüyle plan: aynanın çalışma kopyasında <code>scripts/lean_export/</code> ve <code>docs/LEAN_EXPORT_PLAN.md</code>. Okuyucu testleri 4/4; pano denetimleri 20/20; bildirim verisi 9/9.</li>
      <li>Turlar, dondurulmuş makaleler, hash'ler ve karşılaştırmalar: 74 GB'lık indeksin yanında yerelde; henüz yayımlanmadı.</li>
      <li>Kaynaklar: <a href="https://math.mit.edu/~drew/grh/">doğrulama kaydı</a> ve <a href="https://lean-lang.org/doc/reference/latest/External-Kernels/">Lean'in dış çekirdek dışa aktarım biçimi</a>.</li>
      <li><a href="/case-study-lean.html#tr">İlk Lean vakası</a> · <a href="/">Beş fiile dön</a></li>
    </ul>
  </div>
</section>

</div>
