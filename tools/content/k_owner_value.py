"""Owner value: what the business is worth, and what moves it.

The Irish business valuation calculator plus the two articles that feed it.
They exist because /value-calculator already ranks at the top of page one for
"ebitda business valuation calculator uk", and Irish owners convert far better
than UK visitors on this site, so an Irish version is the cheapest win we have.

Every multiple on these pages comes from one source, stated on the page:
Dealsuite European M&A Monitor, September 2025 (Edition 6), UK & Ireland,
H1 2025. Where the calculator goes beyond that source (interpolating between
the published size points, the +/-20% range), the page says so in plain words.
"""

PARENT = ('Insights', '/insights')

DEALSUITE = ('<a href="https://www.dealsuite.com/en/blogs/european-monitor-september-2025" '
             'target="_blank" rel="noopener">Dealsuite European M&amp;A Monitor, September 2025</a>')

# UK & Ireland EBITDA multiples by sector, H1 2025 (Dealsuite, Figure 8).
SECTORS = [
    ('Software development', 8.2),
    ('IT services', 7.6),
    ('Healthcare and pharmaceuticals', 7.6),
    ('E-commerce and webshops', 6.4),
    ('Business and professional services', 5.9),
    ('Agri and food', 5.3),
    ('Industrial and manufacturing', 5.3),
    ('Media and communication', 4.1),
    ('Hospitality and tourism', 4.1),
    ('Transport and logistics', 4.0),
    ('Construction and engineering', 3.8),
    ('Wholesale and distribution', 3.5),
    ('Retail', 3.4),
]

_opts = ''.join(
    f'<option value="{m}"{" selected" if n.startswith("Business and") else ""}>{n} ({m}x)</option>'
    for n, m in SECTORS)

_sector_rows = ''.join(f'<tr><td>{n}</td><td>{m}x</td></tr>' for n, m in SECTORS)

CALC = '''
<style>
.bv{background:#fff;border:1px solid var(--border);border-radius:14px;padding:1.8rem;margin:1.5rem 0;box-shadow:0 10px 30px rgba(26,25,23,.05)}
.bv label{display:block;font-weight:600;font-size:.95rem;margin:1.1rem 0 .4rem;color:var(--text-dark)}
.bv input[type=number],.bv select{width:100%;padding:.75rem .9rem;border:1px solid var(--border);border-radius:8px;font:inherit;font-size:1rem;background:#fff}
.bv .hint{font-size:.85rem;color:var(--text-muted);margin:.3rem 0 0}
.bv fieldset{border:0;padding:0;margin:1.4rem 0 0}
.bv legend{font-weight:600;font-size:.95rem;color:var(--text-dark);margin-bottom:.5rem}
.bv .q{display:flex;gap:.7rem;align-items:flex-start;padding:.55rem 0;border-bottom:1px solid var(--border);font-size:.97rem;line-height:1.5;font-weight:400;margin:0;cursor:pointer}
.bv .q input{margin-top:.25rem;width:18px;height:18px;flex-shrink:0;accent-color:var(--accent-green)}
.bv-out{margin-top:1.6rem;background:var(--off-white);border:1px solid var(--border);border-radius:12px;padding:1.4rem 1.5rem}
.bv-out .big{font-family:var(--font-display);font-size:clamp(1.8rem,4vw,2.5rem);line-height:1.15;color:var(--text-dark);margin:.2rem 0 .4rem}
.bv-out .row{display:flex;flex-wrap:wrap;gap:1rem 2rem;margin-top:.8rem}
.bv-out .row div{min-width:150px}
.bv-out .k{font-size:.75rem;letter-spacing:.08em;text-transform:uppercase;color:var(--text-muted);font-weight:700}
.bv-out .v{font-size:1.15rem;font-weight:600;color:var(--text-dark)}
.bv-out p{font-size:.97rem;margin:.9rem 0 0}
.bv-cta{margin-top:1.2rem;display:flex;flex-wrap:wrap;gap:.6rem 1rem;align-items:center}
.bv-cta span{font-size:.9rem;color:var(--text-muted);flex:1 1 240px}
.bv-warn{display:none;margin-top:.9rem;font-size:.93rem;color:var(--warn)}
</style>
<div class="bv" id="bv">
  <label for="bv-ebitda">Your EBITDA for the last full year (&euro;)</label>
  <input type="number" id="bv-ebitda" min="0" step="10000" value="500000" inputmode="numeric">
  <p class="hint">Profit before interest, tax, depreciation and amortisation. Add back anything a buyer would not inherit, such as a one-off legal bill, and adjust your own pay to what it would cost to replace you.</p>

  <label for="bv-sector">Your sector</label>
  <select id="bv-sector">''' + _opts + '''</select>

  <label for="bv-debt">Net debt: loans minus surplus cash (&euro;, optional)</label>
  <input type="number" id="bv-debt" step="10000" value="0" inputmode="numeric">
  <p class="hint">Enter a negative number if you hold more cash than debt. This turns the value of the business into what you would actually receive for your shares.</p>

  <fieldset>
    <legend>Five things a buyer checks. Tick the ones that are true today.</legend>
    <label class="q"><input type="checkbox" class="bv-q" value="owner"> The business would run normally for a month without you: customers, suppliers and decisions included.</label>
    <label class="q"><input type="checkbox" class="bv-q" value="recurring"> More than half of revenue is recurring or under contract.</label>
    <label class="q"><input type="checkbox" class="bv-q" value="concentration"> No single customer is more than about a fifth of revenue.</label>
    <label class="q"><input type="checkbox" class="bv-q" value="financials"> You have monthly management accounts and clean, reviewed year-end accounts.</label>
    <label class="q"><input type="checkbox" class="bv-q" value="systems"> Your systems, suppliers and passwords are documented, backups are tested, and you could show a buyer how the business is protected from a cyber attack.</label>
  </fieldset>

  <div class="bv-out" aria-live="polite">
    <div class="k">Where you would likely sit today</div>
    <div class="big" id="bv-ev">&ndash;</div>
    <div class="row">
      <div><div class="k">Likely range</div><div class="v" id="bv-range">&ndash;</div></div>
      <div><div class="k">Multiple applied</div><div class="v" id="bv-mult">&ndash;</div></div>
      <div><div class="k">To you, after net debt</div><div class="v" id="bv-eq">&ndash;</div></div>
    </div>
    <p id="bv-gap"></p>
    <div class="bv-cta"><a class="btn green" href="https://calendly.com/dividendit/an-honest-read-on-your-it" target="_blank" rel="noopener" onclick="trackEvent('book_call_click',{location:'valuation-calculator-result'})">Talk through your IT: 20 minutes, free</a><span>We&rsquo;ll look at the fifth one: your systems, backups and security, and what it would take to tick it. No obligation.</span></div>
    <p class="bv-warn" id="bv-small">Below about &euro;200,000 of EBITDA, small businesses are often sold on a multiple of the owner&rsquo;s total earnings rather than EBITDA, and the published figures thin out. Treat this result as a rough guide only.</p>
  </div>
</div>
<script>
(function(){
  var fmt=function(n){return '\\u20ac'+Math.round(n).toLocaleString('en-IE');};
  var el=function(id){return document.getElementById(id);};
  var used=false;
  function sizeMultiple(e){
    // Dealsuite UK&I, H1 2025: 3.1x at EUR 200k EBITDA, 8.5x at EUR 10m.
    // Between those points we interpolate on a log scale; outside them we hold the end value.
    var lo=200000,hi=10000000;
    var c=Math.min(Math.max(e,lo),hi);
    return 3.1+(8.5-3.1)*Math.log(c/lo)/Math.log(hi/lo);
  }
  function run(){
    var e=parseFloat(el('bv-ebitda').value)||0;
    var sector=parseFloat(el('bv-sector').value)||5.3;
    var debt=parseFloat(el('bv-debt').value)||0;
    var qs=document.querySelectorAll('.bv-q'),score=0;
    for(var i=0;i<qs.length;i++){if(qs[i].checked)score++;}
    if(e<=0){el('bv-ev').textContent='Enter your EBITDA';el('bv-range').textContent='\\u2013';el('bv-mult').textContent='\\u2013';el('bv-eq').textContent='\\u2013';el('bv-gap').textContent='';return;}
    var mid=(sizeMultiple(e)+sector)/2;
    var lo=mid*0.8,hi=mid*1.2;
    var m=lo+(hi-lo)*score/5;
    var ev=e*m;
    el('bv-ev').textContent=fmt(ev);
    el('bv-range').textContent=fmt(e*lo)+' to '+fmt(e*hi);
    el('bv-mult').textContent=m.toFixed(1)+'x EBITDA';
    el('bv-eq').textContent=fmt(ev-debt);
    var step=e*(hi-lo)/5;
    el('bv-gap').innerHTML = score<5
      ? 'Each of the five you cannot tick yet is worth roughly <strong>'+fmt(step)+'</strong> on the price, on top of whatever you add to profit. Fixing all of them moves you to about <strong>'+fmt(e*hi)+'</strong>.'
      : 'You can tick all five, which puts you at the top of the range for your size and sector. The remaining lever is growing EBITDA itself.';
    el('bv-small').style.display = e<200000 ? 'block' : 'none';
    if(!used){used=true;}
  }
  var tracked=false;
  function track(){ if(tracked) return; tracked=true; try{trackEvent('calculator_used',{calculator:'business-valuation-ireland'});}catch(x){} }
  ['bv-ebitda','bv-sector','bv-debt'].forEach(function(id){el(id).addEventListener('input',function(){run();track();});el(id).addEventListener('change',run);});
  document.querySelectorAll('.bv-q').forEach(function(q){q.addEventListener('change',function(){run();track();});});
  run();
})();
</script>
'''


# Lead capture under the calculator: a one-page IT checklist. The figures typed
# into the calculator are never part of this form.
CHECKLIST = r'''
<style>
.bvl{background:#fff;border:2px solid var(--accent-green);border-radius:12px;padding:1.6rem;margin:1.5rem 0 2rem;scroll-margin-top:100px}
.bvl h3{margin:0 0 .5rem}
.bvl p{font-size:.97rem;margin:0}
.bvl ul{margin:.8rem 0 0 1.1rem;font-size:.95rem}
.bvl .row{display:grid;grid-template-columns:repeat(3,1fr);gap:.8rem;margin:1.1rem 0 .8rem}
.bvl input{width:100%;padding:.7rem .8rem;border:1px solid var(--mid-grey);border-radius:6px;font:inherit}
.bvl button{background:var(--accent-green);color:#fff;border:0;border-radius:6px;padding:.8rem 1.4rem;font:inherit;font-weight:600;cursor:pointer;width:100%}
.bvl .small{font-size:.85rem;color:var(--text-muted);margin:.8rem 0 0}
.bvl-hp{position:absolute!important;left:-10000px!important;width:1px!important;height:1px!important;overflow:hidden!important}
.bvl-files{display:none;margin-top:1rem}
.bvl-files a{display:inline-block;margin:.4rem 1rem 0 0;font-weight:600}
@media(max-width:700px){.bvl{padding:1.2rem}.bvl .row{grid-template-columns:1fr}}
</style>
<div class="bvl" id="checklist">
  <h3>What would a buyer find in your IT?</h3>
  <p>The fifth question above covers a lot of ground. This free one-page checklist breaks it into twelve short questions. It is useful whether you plan to keep the business, hand it on or sell it.</p>
  <ul>
    <li>Is it secure?</li>
    <li>Is it documented and licensed?</li>
    <li>Does it depend on one person?</li>
    <li>Is the spending under control?</li>
  </ul>
  <form id="bvl-form" action="https://formspree.io/f/xlgvqpbb" method="POST" novalidate>
    <div class="row">
      <input type="text" name="name" placeholder="Your name" aria-label="Your name" autocomplete="name" required>
      <input type="email" name="email" placeholder="Your work email" aria-label="Your work email" autocomplete="email" required>
      <input type="text" name="company" placeholder="Company (optional)" aria-label="Company (optional)" autocomplete="organization">
    </div>
    <div class="bvl-hp" aria-hidden="true"><label for="bvl-web">Leave this field empty</label>
      <input type="text" id="bvl-web" name="_gotcha" tabindex="-1" autocomplete="off"></div>
    <input type="hidden" name="_subject" value="Buyer's IT checklist download">
    <button type="submit">Get the checklist &rarr;</button>
    <p class="small">The download links appear straight away. The figures you typed into the calculator are not sent to us. Ethan may email once to ask if it helped. No sales sequence.</p>
  </form>
  <div class="bvl-files" id="bvl-files" aria-live="polite">
    <p><strong>Here you go.</strong> Download whichever suits you:</p>
    <a href="/assets/downloads/buyers-it-checklist.docx" download onclick="trackEvent('file_download',{file:'buyers-it-checklist-docx'})">Word (.docx)</a>
    <a href="/assets/downloads/buyers-it-checklist.pdf" download onclick="trackEvent('file_download',{file:'buyers-it-checklist-pdf'})">PDF to print (.pdf)</a>
  </div>
</div>
<script>
(function(){
  var started = Date.now(), f = document.getElementById('bvl-form'), files = document.getElementById('bvl-files');
  function show(){ f.style.display = 'none'; files.style.display = 'block'; }
  f.addEventListener('submit', function(ev){
    ev.preventDefault();
    if (f._gotcha.value || Date.now() - started < 4000) { show(); return; }
    if (!f.checkValidity()) { f.reportValidity(); return; }
    var data = {}; new FormData(f).forEach(function(v, k){ data[k] = v; });
    fetch(f.action, {method: 'POST', headers: {'Content-Type': 'application/json', 'Accept': 'application/json'}, body: JSON.stringify(data)})
      .then(function(r){ return r.ok; }, function(){ return false; })
      .then(function(sent){ show(); if (typeof trackEvent === 'function') trackEvent(sent ? 'generate_lead' : 'form_send_failed', {form: 'buyers-it-checklist'}); });
  });
})();
</script>
'''


PAGES = [
dict(
    kind='article', slug='business-valuation-calculator-ireland', mid_cta=False,
    title='Business Valuation Calculator Ireland (EBITDA Method, 2026)',
    og_title='Business valuation calculator for Irish SMEs: what is your business worth?',
    meta='Free business valuation calculator for Irish SMEs. Enter your EBITDA and sector to see a value range based on 2025 UK and Ireland deal multiples, and what moves it.',
    card_kind='Tool', card_title='Business Valuation Calculator (Ireland)',
    card_desc='What your business might sell for, from your EBITDA and sector.',
    trail=[PARENT, ('Business valuation calculator', '/business-valuation-calculator-ireland')],
    eyebrow='Calculator', read=4,
    h1='Business valuation calculator <em>for Irish businesses</em>',
    sub='Most private businesses in Ireland sell for a multiple of their EBITDA. Across the UK and Ireland that multiple averaged <strong>5.3 times</strong> in the first half of 2025, from about 3 times for a business earning &euro;200,000 to 8.5 times at &euro;10 million. Enter your figures below to see where yours is likely to sit, and which five things decide whether you land at the top or the bottom of the range.',
    extra_schema=[{
        '@context': 'https://schema.org', '@type': 'WebApplication',
        'name': 'Business Valuation Calculator (Ireland)',
        'url': 'https://dividendit.com/business-valuation-calculator-ireland',
        'applicationCategory': 'BusinessApplication', 'operatingSystem': 'Any',
        'offers': {'@type': 'Offer', 'price': '0', 'priceCurrency': 'EUR'},
        'provider': {'@id': 'https://dividendit.com/#org'},
    }],
    sections=[
        ('calculator', 'Work out what your business is worth', CALC + '''
<div class="note"><p><strong>This is a guide, not a valuation.</strong> It uses published averages for businesses like yours. A real buyer will look at your growth, your margins, your sector and your paperwork, and an adviser can give you a figure you can rely on.</p></div>
''' + CHECKLIST),
        ('how-it-works', 'How the calculator works', '''
<p>The calculator does four things, and every number it uses is shown here so you can check it.</p>
<ol>
<li><strong>A multiple for your size.</strong> Bigger businesses sell for higher multiples. Dealsuite&rsquo;s survey of mid-market dealmakers puts the UK and Ireland multiple at 3.1 times EBITDA for a business earning &euro;200,000 and 8.5 times at &euro;10 million. For figures in between we estimate on a smooth curve between those two points.</li>
<li><strong>A multiple for your sector.</strong> From the same survey: software and IT services sell highest, retail and wholesale lowest. The table below lists them all.</li>
<li><strong>The midpoint of the two</strong>, with a range of 20 per cent either side. That range is our own assumption, set to reflect how differently two businesses of the same size and sector can be priced.</li>
<li><strong>Where you sit in that range</strong>, decided by the five questions. Each one you tick moves you a fifth of the way from the bottom to the top. They are the five things that most often make a buyer lower their offer or walk away.</li>
</ol>
<p>Finally, it takes off net debt. The price a buyer agrees for the business is not what lands in your account: loans are repaid out of it, and surplus cash is usually added on top.</p>
'''),
        ('multiples', 'EBITDA multiples by sector in the UK and Ireland', '''
<p>These are the average EBITDA multiples reported for the UK and Ireland in the first half of 2025. They are averages across deals of all sizes, so a smaller business will usually sit below its sector figure and a larger one above it.</p>
<table class="cmp"><caption class="sr-only">Average EBITDA multiples by sector, UK and Ireland, H1 2025</caption>
<thead><tr><th scope="col">Sector</th><th scope="col">Average multiple</th></tr></thead>
<tbody>''' + _sector_rows + '''<tr><td>All sectors</td><td>5.3x</td></tr></tbody></table>
<p>Source: ''' + DEALSUITE + ''', UK and Ireland figures for H1 2025, based on estimates from sell-side M&amp;A advisers.</p>
'''),
        ('five-questions', 'Why the five questions matter more than the sector', '''
<p>Two businesses with the same profit in the same sector can sell for very different prices. The difference is almost always risk: how likely is it that the profit continues once you have gone?</p>
<ul>
<li><strong>You.</strong> If customers buy from you personally, or every decision goes through you, a buyer is paying for something that leaves on completion day. They will pay less, or hold back part of the price until you have proved it.</li>
<li><strong>Recurring revenue.</strong> Contracted or repeat income is worth more than income you have to win again every year.</li>
<li><strong>Customer concentration.</strong> If one customer could leave and take a quarter of your profit with them, the buyer prices that in.</li>
<li><strong>Financial records.</strong> Clean monthly figures make due diligence quick and believable. Messy ones slow everything down and invite a lower offer.</li>
<li><strong>Systems and security.</strong> Buyers now check how the business runs its technology and whether it could survive a cyber attack. Undocumented systems and untested backups show up as risk, and risk shows up in the price.</li>
</ul>
<p>The last one is where we help. To see what tidier, cheaper and better-documented IT would add to your profit and your multiple, try the <a href="/value-calculator">exit value impact calculator</a>. For the full picture of how buyers price a business, read <a href="/how-to-value-a-business-ireland">how to value a business in Ireland</a>, and for what to fix first, <a href="/increase-business-value-before-selling">how to increase the value of your business before you sell</a>.</p>
'''),
    ],
    faqs=[
        ("How much is my business worth in Ireland?",
         "Most private Irish businesses with a profit of a few hundred thousand euro or more are valued at a multiple of EBITDA. Across the UK and Ireland the average was 5.3 times in the first half of 2025, from about 3 times for smaller businesses to 8.5 times for the largest. Your sector, size and how much the business depends on you decide where you sit."),
        ("What EBITDA multiple should I use for a small business?",
         "For a business earning around &euro;200,000 of EBITDA, the published UK and Ireland figure is about 3.1 times. Multiples rise with size, so a business earning &euro;1 million to &euro;2 million will usually sell for noticeably more per euro of profit than one earning &euro;200,000."),
        ("Is this calculator a formal valuation?",
         "No. It shows a likely range based on published averages so you can see where you stand and what would move the number. For a sale, a tax event or a shareholder dispute you need a valuation from an accountant or corporate finance adviser."),
        ("What is the difference between enterprise value and what I receive?",
         "Enterprise value is the price for the business itself, free of debt and cash. What you receive for your shares is that figure, less any loans that have to be repaid, plus surplus cash, with adjustments for working capital. Then tax applies, although Revised Entrepreneur Relief can reduce Capital Gains Tax to 10 per cent on qualifying gains."),
        ("How can I increase my business valuation?",
         "Grow EBITDA, and reduce the risks a buyer prices in: dependence on you, reliance on a few customers, untidy accounts and undocumented systems. Fixing the risks often moves the price more than a year of extra profit, because it changes the multiple applied to all of it."),
    ],
    sources=[DEALSUITE + ', Edition 6: UK and Ireland EBITDA multiples by sector and by deal size, H1 2025.'],
    related=['how-to-value-a-business-ireland', 'increase-business-value-before-selling', 'value-calculator', 'exit-value', 'ma-it-due-diligence', 'succession'],
    cta_h='Want to know what your IT is doing to that number?',
    cta_p='Twenty minutes on how your technology looks to a buyer: what is documented, what is exposed, and what would move your multiple. No obligation.',
),

dict(
    kind='article', slug='how-to-value-a-business-ireland',
    title='How to Value a Business in Ireland (EBITDA Multiples)',
    og_title='How to value a business in Ireland: EBITDA multiples explained',
    meta='How to value a business in Ireland in plain English: EBITDA, the multiples Irish and UK businesses sell for in 2025, adjustments buyers make, and what you actually receive.',
    card_kind='Owner guide', card_title='How to Value a Business in Ireland',
    card_desc='EBITDA, multiples and what a buyer actually pays, in plain English.',
    trail=[PARENT, ('How to value a business in Ireland', '/how-to-value-a-business-ireland')],
    eyebrow='Owner guide', read=9,
    h1='How to value a business in Ireland: <em>EBITDA multiples explained</em>',
    sub='Most private businesses in Ireland are valued by taking their adjusted EBITDA and multiplying it by a figure that reflects size, sector and risk. Across the UK and Ireland that figure averaged 5.3 times in the first half of 2025. This guide explains each step in plain English, so you know what a buyer will look at before they look at it.',
    sections=[
        ('short-answer', 'The short answer', '''
<p>A buyer works out what your business earns in a normal year, then decides how many years of those earnings they are willing to pay for today. That is the whole idea behind a multiple.</p>
<ol>
<li><strong>Start with EBITDA</strong>: profit before interest, tax, depreciation and amortisation.</li>
<li><strong>Adjust it</strong> so it shows what the business earns without you and without one-off events.</li>
<li><strong>Multiply it</strong> by a figure for your size, sector and risk. In the UK and Ireland that ranged from about 3 times to 8.5 times in 2025.</li>
<li><strong>Take off debt and add surplus cash</strong> to get what is actually paid for your shares.</li>
</ol>
<p>If you want a number now, the <a href="/business-valuation-calculator-ireland">business valuation calculator</a> does these four steps for you.</p>
'''),
        ('ebitda', 'Step one: what is EBITDA, and why buyers use it', '''
<p>EBITDA is your operating profit before interest, tax, depreciation and amortisation. Buyers like it because it shows what the business itself earns, regardless of how it was financed, what its tax position was, or how its accountant wrote off equipment.</p>
<p>It is not perfect. A business that has to replace expensive machinery every few years has a real cost that EBITDA ignores, and a careful buyer will look at that too. But it is the number almost every conversation starts with.</p>
'''),
        ('adjusting', 'Step two: adjusting EBITDA to what a buyer will inherit', '''
<p>Your accounts show what happened. A buyer wants to know what will happen once they own the business. So the profit gets adjusted, usually in three ways:</p>
<ul>
<li><strong>Your own pay.</strong> If you pay yourself a small salary and take the rest as dividends, the buyer will deduct the cost of hiring someone to do your job. If you pay yourself far above market, they may add some back.</li>
<li><strong>One-off costs and income.</strong> A legal case, a big recruitment drive, a one-off grant or the sale of an asset. These come out, in both directions.</li>
<li><strong>Personal or family costs</strong> that run through the company and would stop after a sale.</li>
</ul>
<p>Be honest here. A buyer&rsquo;s accountant will go through the same list, and every adjustment you cannot support costs you credibility on the ones you can.</p>
'''),
        ('multiple', 'Step three: what multiple applies to an Irish business?', '''
<p>The multiple reflects how confident a buyer is that the profit will continue, and how much it might grow. Three things drive it.</p>
<h3>Size</h3>
<p>Bigger businesses sell for higher multiples, because they are less dependent on individuals and more attractive to a wider range of buyers. Dealsuite&rsquo;s survey of mid-market M&amp;A advisers put the UK and Ireland average at <strong>3.1 times EBITDA for a business earning &euro;200,000</strong> and <strong>8.5 times at &euro;10 million</strong> in the first half of 2025. That gap was the widest of any region in Europe.</p>
<h3>Sector</h3>
<table class="cmp"><caption class="sr-only">Selected UK and Ireland EBITDA multiples by sector, H1 2025</caption>
<thead><tr><th scope="col">Sector</th><th scope="col">Average multiple</th><th scope="col">Why</th></tr></thead>
<tbody>
<tr><td>Software development</td><td>8.2x</td><td>Recurring revenue and growth</td></tr>
<tr><td>IT services</td><td>7.6x</td><td>Contracted monthly income</td></tr>
<tr><td>Business services</td><td>5.9x</td><td>Repeat clients, low capital needs</td></tr>
<tr><td>Industrial and manufacturing</td><td>5.3x</td><td>Steady, but capital-heavy</td></tr>
<tr><td>Construction and engineering</td><td>3.8x</td><td>Project-based and cyclical</td></tr>
<tr><td>Wholesale and distribution</td><td>3.5x</td><td>Thin margins, supplier power</td></tr>
<tr><td>Retail</td><td>3.4x</td><td>Exposed to consumer spending</td></tr>
</tbody></table>
<p>The full list of thirteen sectors is on the <a href="/business-valuation-calculator-ireland#multiples">calculator page</a>.</p>
<h3>Risk</h3>
<p>This is the part you control. Within the same size and sector, buyers pay more for a business that does not depend on its owner, has recurring revenue, has no customer large enough to sink it, keeps clean accounts, and can show its systems are documented and secure. The <a href="/increase-business-value-before-selling">guide to increasing your business value</a> goes through each one.</p>
'''),
        ('what-you-receive', 'Step four: from enterprise value to what you actually receive', '''
<p>EBITDA times the multiple gives enterprise value: the price of the business with no debt and no spare cash. What you receive for your shares is different.</p>
<ul>
<li><strong>Debt is repaid</strong> out of the price, including bank loans, director loans owed to others, and often finance leases.</li>
<li><strong>Surplus cash is added</strong>, usually anything above what the business needs to trade normally.</li>
<li><strong>Working capital is adjusted.</strong> The buyer expects a normal level of stock, debtors and creditors to be left in the business. If you leave less, the price drops.</li>
<li><strong>Some of the price may be deferred</strong>, paid later if the business hits targets. The more the business depends on you, the bigger this part tends to be.</li>
</ul>
'''),
        ('tax', 'Tax on selling a business in Ireland', '''
<p>The gain on selling your shares is normally subject to Capital Gains Tax at 33 per cent, but two reliefs often apply to owner-managers.</p>
<ul>
<li><strong>Revised Entrepreneur Relief</strong> reduces the rate to 10 per cent on qualifying gains. The lifetime limit rose from &euro;1 million to &euro;1.5 million for gains arising from 1 January 2026. You generally need to have owned at least 5 per cent of the shares and worked in the business for three of the last five years. See <a href="https://www.revenue.ie/en/gains-gifts-and-inheritance/cgt-reliefs/revised-entrepreneur-relief.aspx" target="_blank" rel="noopener">Revenue&rsquo;s guidance</a>.</li>
<li><strong>Retirement relief</strong> can apply if you are 55 or older, with different limits depending on your age and whether you are selling or passing the business to a child. The rules changed from 2025. See <a href="https://www.revenue.ie/en/gains-gifts-and-inheritance/cgt-reliefs/disposal-of-a-business-or-farm.aspx" target="_blank" rel="noopener">Revenue on disposing of a business</a>.</li>
</ul>
<p>Both have conditions that are easy to miss, so talk to your accountant well before a sale, not during it.</p>
'''),
        ('example', 'A worked example', '''
<p>A Limerick distribution business earns &euro;600,000 of EBITDA. The owner pays themselves &euro;40,000 and a replacement managing director would cost &euro;100,000, so adjusted EBITDA is &euro;540,000.</p>
<p>At that size the published UK and Ireland multiple is about 4.5 times, while wholesale and distribution averages 3.5 times. Splitting the difference gives about 4 times, or roughly <strong>&euro;2.15 million</strong> of enterprise value. If the business carries &euro;300,000 of bank debt, the owner receives about &euro;1.85 million before tax.</p>
<p>Now suppose the same business has one customer worth 35 per cent of sales and runs on systems only the owner understands. A buyer is likely to offer the bottom of the range, closer to 3.2 times, or about &euro;1.7 million of enterprise value. The same profit is worth over &euro;400,000 less because of two risks the owner could have fixed. You can run your own numbers in the <a href="/business-valuation-calculator-ireland">calculator</a>.</p>
'''),
    ],
    faqs=[
        ("How do you value a small business in Ireland?",
         "Most are valued by multiplying adjusted EBITDA by a figure that reflects size, sector and risk. For UK and Irish businesses that figure averaged 5.3 times in the first half of 2025. Very small businesses, below about &euro;200,000 of profit, are often valued on the owner&rsquo;s total earnings instead."),
        ("What is a good EBITDA multiple?",
         "It depends on size and sector. In the UK and Ireland, software businesses averaged 8.2 times and retail 3.4 times in early 2025. A business earning &euro;200,000 averaged 3.1 times and one earning &euro;10 million averaged 8.5 times."),
        ("Is a business worth three times profit?",
         "Three times is roughly where smaller UK and Irish businesses, around &euro;200,000 of EBITDA, were selling in 2025. Larger businesses, and those with recurring revenue and low owner dependence, sell for considerably more."),
        ("Do I pay tax when I sell my business in Ireland?",
         "Usually Capital Gains Tax, at 33 per cent on the gain. Revised Entrepreneur Relief can cut that to 10 per cent on up to &euro;1.5 million of qualifying gains from 2026, and retirement relief may apply from age 55. Take advice early."),
        ("How long does it take to prepare a business for sale?",
         "Most of the things that lift the multiple, such as reducing dependence on you and tidying financial records and systems, take one to three years to do properly. Starting early also gives you a track record a buyer can see."),
    ],
    sources=[DEALSUITE + ', Edition 6: UK and Ireland EBITDA multiples by sector and by deal size, H1 2025.',
             'Revenue, <a href="https://www.revenue.ie/en/gains-gifts-and-inheritance/cgt-reliefs/revised-entrepreneur-relief.aspx" target="_blank" rel="noopener">Revised Entrepreneur Relief</a>, rate and lifetime limit.'],
    related=['business-valuation-calculator-ireland', 'increase-business-value-before-selling', 'value-calculator', 'exit-value', 'succession', 'ma-it-due-diligence'],
    cta_h='Getting ready to sell in the next few years?',
    cta_p='Twenty minutes on how your technology will look in due diligence, and what to fix while there is still time. No obligation.',
),

dict(
    kind='article', slug='increase-business-value-before-selling',
    title='How to Increase Business Value Before Selling (Ireland)',
    og_title='How to increase the value of your business before you sell',
    meta='How to increase the value of your business before selling: the seven things Irish buyers price in, from owner dependence to IT and cyber risk, and what to fix first.',
    card_kind='Owner guide', card_title='How to Increase Your Business Value Before You Sell',
    card_desc='The seven things a buyer prices in, and what to fix first.',
    trail=[PARENT, ('Increase business value before selling', '/increase-business-value-before-selling')],
    eyebrow='Owner guide', read=10,
    h1='How to increase the value of your business <em>before you sell</em>',
    sub='There are two ways to raise what your business is worth: earn more profit, or make that profit look safer to a buyer so they pay a higher multiple for it. The second is often quicker and is mostly within your control. These are the seven things buyers look at, in the order we would tackle them.',
    sections=[
        ('two-levers', 'Two levers: profit and the multiple', '''
<p>A business is usually valued at its adjusted EBITDA times a multiple. In the UK and Ireland that multiple averaged 5.3 times in the first half of 2025. That gives you two levers.</p>
<ul>
<li><strong>Profit.</strong> Every extra euro of recurring profit is worth several euro at sale. A &euro;50,000 annual saving at 5 times is &euro;250,000 of value.</li>
<li><strong>The multiple.</strong> Moving from 4 times to 5 times on &euro;600,000 of EBITDA adds &euro;600,000 of value without a single extra sale.</li>
</ul>
<p>Most owners focus on the first. The second is where the big swings are, because it applies to all of your profit at once. The <a href="/business-valuation-calculator-ireland">business valuation calculator</a> shows both side by side.</p>
'''),
        ('owner', '1. Make the business run without you', '''
<p>This is the biggest one. If customers ring you, suppliers deal with you and every decision waits for you, a buyer is paying for something that walks out on completion day. They respond by offering less, or by holding back part of the price until you have stayed on and proved the business survives.</p>
<p>What helps: a second layer of management with real authority, key customer relationships shared with at least one other person, and decisions written down as processes rather than kept in your head. A simple test is whether you could take a month off without the phone ringing.</p>
'''),
        ('recurring', '2. Turn one-off sales into recurring revenue', '''
<p>Income you have already contracted for next year is worth more than income you have to win again. Service agreements, maintenance contracts, subscriptions and framework deals all count. Even moving a share of existing customers onto annual agreements makes the profit more predictable, and predictability is what a multiple pays for.</p>
'''),
        ('concentration', '3. Reduce reliance on your biggest customers', '''
<p>If one customer makes up a quarter or more of revenue, a buyer will ask what happens if they leave, and price in the answer. You cannot always fix this quickly, but you can show a trend: the share of your largest customer falling year on year, and a contract in place with them that survives a change of ownership.</p>
'''),
        ('financials', '4. Get your financial records sale-ready', '''
<p>Monthly management accounts, reconciled on time, with year-end accounts that match them. A clear list of the adjustments you would make to EBITDA, each backed by evidence. Separate personal costs out of the company now, not during due diligence. Buyers lower their offers when numbers take weeks to explain.</p>
'''),
        ('systems', '5. Document your systems and suppliers', '''
<p>Every business runs on a handful of systems: accounts, email, the line-of-business software, the phones, the files. In many owner-run businesses, only one person knows how they all fit together, where the passwords are, and which supplier to call. That is a risk a buyer will find.</p>
<p>A short, current document covering what you use, who supports it, what it costs, what the contracts say and who has access answers most of a buyer&rsquo;s technology questions in one go. It also takes cost out, because writing it down usually turns up licences nobody uses. Our <a href="/ma-it-due-diligence">IT due diligence</a> page lists what buyers ask for.</p>
'''),
        ('cyber', '6. Show the business is protected', '''
<p>Buyers now ask about cyber security as a matter of course, because a breach after the deal becomes their problem. They will want to know whether staff sign in with more than a password, whether backups exist and have been tested by actually restoring from them, whether laptops are protected and updated, and whether there has been an incident.</p>
<p>The financial cost of an attack may not sink a business, but the damage to customer trust and to the price a buyer will pay can be far larger. Being able to answer these questions with evidence, rather than reassurance, removes a reason to cut the price. If you want to see what a breach could cost your business, start with the <a href="/cyber-risk">cyber risk guide</a>.</p>
'''),
        ('costs', '7. Take out costs that do not earn their keep', '''
<p>Last, because it is the lever everyone reaches for first. Look for costs that will not be missed: unused software licences, duplicate subscriptions, an IT setup that is more expensive than the work needs, or premises bigger than the team. Every euro of recurring saving is multiplied at sale. The <a href="/value-calculator">exit value impact calculator</a> shows what a saving is worth to you at exit.</p>
'''),
        ('timeline', 'How long does this take?', '''
<table class="cmp"><caption class="sr-only">How long each lever takes to show in a sale</caption>
<thead><tr><th scope="col">Lever</th><th scope="col">Time to show a buyer</th></tr></thead>
<tbody>
<tr><td>Documented systems and suppliers</td><td>Weeks</td></tr>
<tr><td>Basic cyber protection with evidence</td><td>One to three months</td></tr>
<tr><td>Cost savings</td><td>Visible in the next year&rsquo;s accounts</td></tr>
<tr><td>Sale-ready financial records</td><td>Six to twelve months of clean monthly figures</td></tr>
<tr><td>Recurring revenue and less customer concentration</td><td>One to two years of trend</td></tr>
<tr><td>Running without you</td><td>One to three years</td></tr>
</tbody></table>
<p>The quick wins are at the top. The ones that move the multiple most are at the bottom, which is why starting two or three years before a sale makes such a difference.</p>
'''),
    ],
    faqs=[
        ("What increases the value of a business the most?",
         "Reducing how much the business depends on you, usually followed by recurring revenue. Both lower the risk a buyer takes on, so they raise the multiple applied to all of your profit rather than just adding to the profit itself."),
        ("How far ahead should I prepare to sell my business?",
         "Two to three years is ideal. Documenting systems and tightening security can be done in months, but recurring revenue, a management team and a track record of clean accounts take longer to show."),
        ("Does IT affect the value of a business?",
         "Yes, in two ways. Overspending on technology reduces profit, which is multiplied at sale. Undocumented systems, untested backups and weak security are risks a buyer finds in due diligence and prices in, either through a lower offer or tougher terms."),
        ("Will a buyer check our cyber security?",
         "Increasingly, yes. Buyers ask about sign-in security, backups, device protection and past incidents, because a breach after completion becomes their loss. Evidence that these are in place removes a reason to cut the price."),
        ("How do I know what my business is worth now?",
         "Start with the free business valuation calculator for a range based on published 2025 multiples. For a figure you can rely on, speak to an accountant or corporate finance adviser."),
    ],
    sources=[DEALSUITE + ', Edition 6: UK and Ireland average EBITDA multiple, H1 2025.'],
    related=['business-valuation-calculator-ireland', 'how-to-value-a-business-ireland', 'value-calculator', 'ma-it-due-diligence', 'exit-value', 'cyber-risk'],
    cta_h='How would your IT look to a buyer today?',
    cta_p='Twenty minutes: what is documented, what is exposed, and what would cost you in due diligence. You get the findings either way.',
),

dict(
    kind='article', slug='ai-process-review',
    title='AI for Business Owners: Fix the Process, Not the Tool',
    og_title='AI for business owners: redesign the process, not just the tools',
    meta='Giving staff ChatGPT or Copilot is the smallest AI win. The real gain comes from mapping and redesigning your processes first. What that means for profit and for your sale price.',
    card_kind='Owner guide', card_title='AI for Business Owners: Fix the Process, Not the Tool',
    card_desc='Why licences alone rarely show up in profit, and the process review that does.',
    trail=[PARENT, ('AI process review', '/ai-process-review')],
    eyebrow='Owner guide', read=8,
    h1='AI in your business: <em>fix the process, not the tool</em>',
    sub='Buying ChatGPT or Copilot licences for your team is the least valuable thing you can do with AI. The gains that reach profit, and your sale price, come from mapping how work flows through your business, cutting the steps that have built up over the years, and only then deciding where AI does the work.',
    sections=[
        ('licences', 'Why licences alone rarely show up in profit', '''
<p>Most businesses that &ldquo;use AI&rdquo; have done one thing: given people accounts. Staff write emails faster and summarise documents quicker. That is real, but it is scattered across individuals, it is hard to measure, and the time saved tends to disappear into the rest of the day rather than into the accounts.</p>
<p>The research agrees. In McKinsey&rsquo;s 2025 global survey, more than 80% of organisations using generative AI said they were not yet seeing a tangible effect on company-wide profit. Of everything McKinsey tested, the factor most linked to seeing a profit effect was redesigning workflows. Only around one in five had redesigned any.</p>
<p>Michael Dell made the same point in a December 2026 interview. He called handing out individual AI accounts the least valuable step. The valuable step, in his words, was to map out every process in the organisation and reimagine it with the new tools. Dell says that work took the company from roughly $700,000 to over $2 million of revenue per employee in about three years.</p>
'''),
        ('barnacles', 'Why established businesses have the most to gain', '''
<p>Every process in a business that has traded for twenty or thirty years carries extra steps. A check was added after a mistake in 2009. A spreadsheet was bolted on when the old system could not produce a report. An approval was added for a customer who left years ago. Dell called these barnacles. Each one made sense on the day it was added. Together they make the work slow, and they mean only certain people know how it really gets done.</p>
<p>If you have spent decades building your business, this is good news. There is more to remove than in a young company, and removing it pays twice: once in lower cost, and again in a business that runs on documented processes rather than on the memory of a few long-serving people.</p>
<div class="note"><p>Ask one question of any process: <strong>if we were starting the business today, would we design it this way?</strong> If the answer is no, that process is a candidate.</p></div>
'''),
        ('how', 'The process review, step by step', '''
<ol class="tl">
<li><span class="t">Map</span><strong>Write down how the work really happens.</strong> Pick the five to ten processes that take the most staff time or cause the most errors: quoting, order entry, invoicing and credit control, scheduling, onboarding a customer, month-end. Follow each one from trigger to finish, including the workarounds nobody admits to.</li>
<li><span class="t">Simplify</span><strong>Remove the barnacles before automating anything.</strong> Cut the steps that exist for reasons that no longer apply, and make everyone do the process the same way. Automating a messy process just makes the mess faster.</li>
<li><span class="t">Decide</span><strong>Choose where AI does the work.</strong> Repetitive reading, sorting, matching, drafting and chasing are good candidates. Judgement, relationships and anything that commits money stay with a person, who checks the output.</li>
<li><span class="t">Build</span><strong>Use the tools you already pay for first.</strong> Microsoft 365, your accounts package and your line-of-business system often have automation and AI features switched off. New tools come second.</li>
<li><span class="t">Measure</span><strong>Set a number before you start.</strong> Hours per week, days to invoice, errors per month. If it does not move within a quarter, change the approach.</li>
</ol>
'''),
        ('where', 'Where to start: what customers pay you for', '''
<p>Dell split its processes in two. Some are the reasons customers buy from it: engineering, supply chain, service, sales. Those get the most design effort, because getting them right is what makes the business different. The rest, such as finance, HR and legal admin, only need to be <em>good enough</em>: simple, standard and as automated as possible.</p>
<p>The same split works in a business of 20 or 150 people. Spend your thinking on the processes a customer would notice. Make the back office boring, standard and largely automatic. That is usually where the quickest savings are, and where staff are least attached to the old way.</p>
'''),
        ('value', 'What this does to the value of your business', '''
<p>A business is usually valued at its adjusted profit (EBITDA) times a multiple. In the UK and Ireland, that multiple averaged 5.3 times in the first half of 2025. So recurring savings are worth several times their annual amount at sale.</p>
<table class="cmp"><caption class="sr-only">Worked example of a process review's effect on value</caption>
<thead><tr><th scope="col">Worked example</th><th scope="col">Figure</th></tr></thead>
<tbody>
<tr><td>Time freed by redesigning three back-office processes</td><td>1.5 full-time roles</td></tr>
<tr><td>Cost of that time (&euro;45,000 a role, fully loaded)</td><td>&euro;67,500 a year</td></tr>
<tr><td>Value at sale at 5.3 times</td><td>About &euro;358,000</td></tr>
</tbody></table>
<p>That only counts if the time turns into profit: by not replacing a leaver, by taking on more work with the same team, or by moving people to work that earns. Freed time that drifts away is worth nothing to a buyer.</p>
<p>There is a second, larger effect. Documented, standard processes make the business less dependent on you and on a handful of key people. That lowers the risk a buyer takes on, which is what lifts the multiple on all of your profit. Our guide to <a href="/increase-business-value-before-selling">increasing business value before selling</a> covers both levers. To put a number on your own processes, try the <a href="/ai-automation-calculator">AI automation calculator</a>.</p>
'''),
        ('owner', 'Why it has to come from you', '''
<p>Dell said the barrier to adopting this is not the technology. It is people, courage and leadership. He also said it has to be driven from the top, with no opting out, because it will not start by itself inside one department.</p>
<p>In an owner-run business that means you. A process review will change how some long-serving people do their jobs, and some will resist. Only the owner can decide that the business will work a new way and hold to it. Your IT partner can map, build and measure. It cannot make that call for you.</p>
<p>There is also a competitive reason. New businesses are being built this way from day one, with smaller teams and lower costs. Dell told his leadership team to imagine a competitor that would put them out of business within five years, and then become that competitor. In most sectors, that competitor is coming for a smaller firm too.</p>
'''),
        ('safely', 'Do it without creating a new risk', '''
<p>AI tools can see whatever the person using them can see. If your file permissions are loose, an assistant can surface salary files or customer data to people who should never see them. Before you connect AI to your systems:</p>
<ul>
<li>Tidy who has access to which files and mailboxes.</li>
<li>Agree which tools staff may use, and keep business data out of free personal accounts.</li>
<li>Make sure every account uses multi-factor sign-in, because an AI assistant on a stolen account makes the attacker faster too.</li>
<li>Keep a person approving anything that pays, sends or deletes.</li>
</ul>
<p>Our <a href="/ai-for-business">AI for business</a> service covers the process review, the automation and the secure set-up. If you want to see how this fits into managing cyber risk overall, start with <a href="/cyber-risk-management">cyber risk management</a>.</p>
'''),
    ],
    faqs=[
        ("What is an AI process review?",
         "A structured look at how work actually flows through your business: mapping the main processes, removing steps that no longer earn their keep, then deciding where AI and automation should do the work and where a person stays in charge. It comes before buying tools, not after."),
        ("Is giving staff ChatGPT or Copilot enough?",
         "It is a reasonable first step, but it is the least valuable one. Individual time savings are hard to measure and rarely reach profit. The gains that show in the accounts come from redesigning whole processes."),
        ("Which processes should a small business automate first?",
         "Start with high-volume back-office work customers never see: invoicing and credit control, order entry, scheduling, supplier admin and month-end. They are usually the most repetitive and the least contentious to change."),
        ("Does AI increase the value of a business before a sale?",
         "It can, in two ways. Recurring savings raise profit, which is multiplied at sale. Documented, standard processes make the business less dependent on the owner and key staff, which lowers buyer risk and can lift the multiple. Neither happens from licences alone."),
        ("How long does a process review take?",
         "Mapping and simplifying the first five or so processes usually takes a few weeks. Building and measuring the changes takes a quarter. Starting two or three years before a planned sale gives the savings time to show in the accounts."),
    ],
    sources=['McKinsey, <a href="https://www.mckinsey.com/capabilities/quantumblack/our-insights/the-state-of-ai-how-organizations-are-rewiring-to-capture-value" target="_blank" rel="noopener">The state of AI: How organizations are rewiring to capture value</a>, March 2025.',
             'Invest Like The Best, <a href="https://www.youtube.com/watch?v=eRiXHKfFoM8" target="_blank" rel="noopener">What Michael Dell Sees That the Market Doesn&rsquo;t</a>, December 2026 (revenue per employee figures as stated in the interview).',
             DEALSUITE + ', Edition 6: UK and Ireland average EBITDA multiple, H1 2025.'],
    related=['ai-automation-calculator', 'increase-business-value-before-selling', 'ai-for-business', 'value-calculator', 'exit-value', 'cyber-risk-management'],
    mid_cta_text=('Where could AI take work off your team?',
                  'Twenty minutes on which processes to fix first, what AI can safely take on, and how to keep your data secure. No jargon, no obligation.'),
    cta_h='Which of your processes would you design differently today?',
    cta_p='Twenty minutes on where your team loses the most time, what AI could safely take on, and how to set it up securely. No obligation.',
),
]
