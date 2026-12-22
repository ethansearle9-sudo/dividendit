"""Business continuity cluster (cluster 1 in the content plan).

Pillar:   /business-continuity-plan   (target: business continuity plan template, business continuity plan for small business)
Tool:     /downtime-calculator        (target: cost of downtime calculator)
Download: /assets/downloads/business-continuity-plan-template.docx and .pdf
          (generated once; edit the .docx and re-export the PDF with LibreOffice)
"""

GDPR33 = '<a href="https://eur-lex.europa.eu/eli/reg/2016/679/oj" target="_blank" rel="noopener">Regulation (EU) 2016/679 (GDPR), Article 33</a>'

STYLE = r'''
<style>
.dtc{background:var(--off-white);border:1px solid var(--border);border-radius:12px;padding:1.6rem;margin:1.5rem 0 2rem}
.dtc-grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(230px,1fr));gap:1rem 1.2rem}
.dtc label{display:block;font-size:.88rem;font-weight:600;color:var(--text-dark);margin-bottom:.3rem}
.dtc small{display:block;font-size:.8rem;color:var(--text-muted);margin-top:.25rem;line-height:1.4}
.dtc input,.dtc select{width:100%;padding:.6rem .7rem;border:1px solid var(--mid-grey);border-radius:6px;font:inherit;font-size:.95rem;background:#fff;color:var(--text-dark)}
.dtc-out{background:var(--text-dark);color:#fff;border-radius:12px;padding:1.6rem;margin:1.5rem 0}
.dtc-out h3{color:#fff;margin:0 0 1rem;font-family:var(--font-display);font-weight:400;font-size:1.45rem}
.dtc-kpis{display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:1rem;margin-bottom:1rem}
.dtc-kpi{background:rgba(255,255,255,.07);border-radius:8px;padding:.9rem 1rem}
.dtc-kpi b{display:block;font-family:var(--font-display);font-weight:400;font-size:1.65rem;line-height:1.15;color:#fff}
.dtc-kpi span{font-size:.8rem;color:rgba(255,255,255,.72);line-height:1.35;display:block;margin-top:.3rem}
.dtc-out p{color:rgba(255,255,255,.85);font-size:.92rem;margin:.6rem 0 0;max-width:none}
.dtc-out a{color:#b7dac9}
.dtc-out p strong{color:#fff!important}
.dtc-cta{display:flex;flex-wrap:wrap;gap:.6rem 1rem;margin-top:1.2rem}
.dtc-ramp{background:var(--accent-green-light);border:1px solid var(--accent-green-mid);border-radius:12px;padding:1.6rem;margin:1.5rem 0}
.dtc-ramp .label{margin-bottom:.6rem}
.dtc-ramp h3{margin:0 0 .5rem;font-family:var(--font-display);font-weight:400;font-size:1.45rem;color:var(--text-dark)}
.dtc-ramp p{font-size:.95rem;margin:0;max-width:none}
.dtc-ramp .dtc-cta{align-items:center}
.dtc-ramp small{font-size:.8rem;color:var(--text-muted)}
.bcp-dl{background:#fff;border:2px solid var(--accent-green);border-radius:12px;padding:1.5rem 1.6rem;margin:1.5rem 0 2rem}
.bcp-dl h3{margin:0 0 .4rem}
.bcp-dl .row{display:grid;grid-template-columns:repeat(auto-fit,minmax(200px,1fr));gap:.8rem;margin:.9rem 0}
.bcp-dl input{width:100%;padding:.65rem .75rem;border:1px solid var(--mid-grey);border-radius:6px;font:inherit}
.bcp-dl button{background:var(--accent-green);color:#fff;border:0;border-radius:6px;padding:.75rem 1.4rem;font:inherit;font-weight:600;cursor:pointer}
.bcp-hp{position:absolute!important;left:-10000px!important;width:1px!important;height:1px!important;overflow:hidden!important}
.bcp-files{display:none;margin-top:1rem}
.bcp-files a{display:inline-block;margin:.3rem 1rem .3rem 0;font-weight:600}
.bcp-dl ul{margin:.6rem 0 0 1.1rem;font-size:.93rem}
@media(max-width:600px){.dtc,.bcp-dl{padding:1.1rem}}
</style>
'''

CALC = STYLE + r'''
<style>
.dtc-model{grid-column:1/-1}
.dtc-out table{width:100%;border-collapse:collapse;font-size:.9rem;margin:.6rem 0 1rem}
.dtc-out th,.dtc-out td{text-align:left;padding:.5rem .4rem;border-bottom:1px solid rgba(255,255,255,.14);vertical-align:top}
.dtc-out th{font-size:.72rem;text-transform:uppercase;letter-spacing:.06em;color:rgba(255,255,255,.6)}
.dtc-out td.n{text-align:right;white-space:nowrap}
.dtc-out h4{color:#fff;font-size:1rem;margin:1.2rem 0 .3rem}
.dtc-out ul.dtc-cons{margin:.3rem 0 0 1.1rem;padding:0}
.dtc-out ul.dtc-cons li{margin:.4rem 0;font-size:.93rem;line-height:1.5;color:rgba(255,255,255,.9)}
</style>
<form class="dtc" id="dtc" onsubmit="return false" aria-label="Cost of downtime calculator">
  <div class="dtc-grid">
    <div class="dtc-model"><label for="dtc-model">How does your business make money?</label>
      <select id="dtc-model">
        <option value="general" selected>Office-based or general business</option>
        <option value="supply">Supply chain: distribution, manufacturing, FMCG</option>
        <option value="trust">Trust-based: financial services, legal, accountancy, medical</option>
        <option value="multisite">Multi-site: hotels, hospitality, retail</option>
        <option value="mission">Mission-funded: non-profits, charities, social enterprises</option>
      </select>
      <small>This changes what goes wrong, and what it costs, when the systems stop. It also sets sensible starting values below, which you can change.</small></div>
    <div><label for="dtc-cur">Currency</label>
      <select id="dtc-cur"><option value="EUR">Euro (&euro;)</option><option value="GBP">Sterling (&pound;)</option></select></div>
    <div><label for="dtc-rev" id="dtc-rev-l">Annual revenue</label>
      <input type="number" id="dtc-rev" min="0" step="100000" value="5000000"></div>
    <div><label for="dtc-staff">Number of staff</label>
      <input type="number" id="dtc-staff" min="1" step="1" value="40"></div>
    <div><label for="dtc-pay">Average cost per employee per year</label>
      <input type="number" id="dtc-pay" min="0" step="1000" value="55000">
      <small>Salary plus employer costs.</small></div>
    <div><label for="dtc-idle">Share of staff who cannot work without systems (%)</label>
      <input type="number" id="dtc-idle" min="0" max="100" step="5" value="70">
      <small>Anyone who needs email, files or your main system to do their job.</small></div>
    <div><label for="dtc-lost">When you are down, what do customers do?</label>
      <select id="dtc-lost">
        <option value="0.1">Nothing changes straight away (funded services, retainers)</option>
        <option value="0.15">They wait for us (contracts, regular clients)</option>
        <option value="0.35" selected>Some wait, some go elsewhere</option>
        <option value="0.5">Most orders go to a competitor who can deliver</option>
        <option value="0.7">They buy from whoever is open (retail, hospitality)</option>
      </select>
      <small>This decides how much revenue is lost for good, rather than just delayed.</small></div>
    <div><label for="dtc-margin">Operating profit (or surplus) margin (%)</label>
      <input type="number" id="dtc-margin" min="0" max="80" step="1" value="12"></div>
    <div><label for="dtc-days">Working days down</label>
      <input type="number" id="dtc-days" min="1" max="30" step="1" value="5">
      <small>Five is a typical ransomware week without tested backups.</small></div>
  </div>
</form>
<div class="dtc-out" id="dtc-out" aria-live="polite"></div>
<aside class="dtc-ramp" id="dtc-ramp" aria-label="The upside: AI automation calculator"></aside>
<script>
(function(){
  /* Business models, matching how Who We Serve groups industries.
     idle/lost: starting values for the two behaviour inputs.
     extra(ctx): the model-specific cost line, as {label, value}.
     cons(ctx): what actually goes wrong in a week down, in owner language. */
  var M = {
    general: {name: 'an office-based business', idle: 70, lost: '0.35', link: ['/who-we-serve', 'how we work with businesses like yours'],
      extra: function(){ return null; },
      cons: function(c){ return [
        'Email, files and the main business system are gone, so staff spend the week on mobiles and paper and most work simply waits.',
        'Invoices are not sent and payments are not chased: about ' + c.money(c.rev / 250 * c.days) + ' of billing slips by ' + c.days + ' days, which hits cash flow even when none of it is lost.',
        'Client deadlines are missed and someone has to phone each client to explain. Most forgive one outage. Few forgive two.',
        'Catching up afterwards means weeks of overtime and delayed projects, which is why recovery is a cost line of its own.'
      ]; } },
    supply: {name: 'a supply chain business', idle: 80, lost: '0.5', link: ['/it-support-distribution', 'IT for distribution and manufacturing'],
      extra: function(c){ return {label: 'Late-delivery penalties, chargebacks and expedited freight', value: c.rev / 250 * c.days * 0.04}; },
      cons: function(c){ return [
        'Orders cannot be picked, invoiced or shipped. Every day down is about ' + c.money(c.rev / 250) + ' of goods that should have left the building.',
        'Retail and trade customers apply late-delivery penalties and chargebacks, and the ones with a second supplier move volume to them. Lost listings can take months to win back.',
        'Production lines and warehouse teams stand idle but are still paid, then work overtime for weeks to clear the backlog.',
        'Stock records drift out of step with the shelves, so the first job after recovery is often a stock count.',
        'Suppliers go unpaid and purchase orders are not raised, so the shortage carries on after your systems are back.'
      ]; } },
    trust: {name: 'a trust-based firm', idle: 85, lost: '0.15', link: ['/it-support-financial-services', 'IT for financial services'],
      extra: function(c){ return {label: 'Clients who leave afterwards, and legal and notification advice', value: c.rev * 0.015 * Math.min(c.days / 5, 1) * Math.max(c.margin, 0.25) + 10000 * Math.min(c.days / 5, 1)}; },
      cons: function(c){ return [
        'Client work stops: filings, transactions, appointments and advice all wait, and some deadlines cannot be moved.',
        'Clients ask the question that matters most in a trust business: is our information safe? If personal data may have been reached, the 72-hour clock to tell the Data Protection Commission or the ICO is already running.',
        'Most clients wait during the outage, so few sales are lost that week. The cost comes later, when some quietly move to a firm they trust more.',
        'Your regulator, professional body or professional indemnity insurer may need to be told, and will want evidence of what you had in place.',
        'Every partner and senior adviser spends the week on the incident instead of billable work.'
      ]; } },
    multisite: {name: 'a multi-site business', idle: 60, lost: '0.7', link: ['/it-support-hospitality', 'IT for hotels and hospitality'],
      extra: function(c){ return {label: 'Refunds, compensation and walk-outs', value: c.rev / 250 * c.days * 0.03}; },
      cons: function(c){ return [
        'Bookings, tills and card payments stop. Guests and customers who cannot book or pay go next door, and every site loses trade at once.',
        'Staff are rostered and paid but cannot check guests in, take orders or see stock, so service falls back on paper and goodwill.',
        'Refunds, compensation and walk-outs follow, and unhappy guests leave reviews that outlast the outage.',
        'Head office loses sight of every site at the same time: takings, stock and staffing all go dark.',
        'If card or guest data may have been reached, the payment provider and the regulator need to hear from you quickly.'
      ]; } },
    mission: {name: 'a mission-funded organisation', idle: 75, lost: '0.1', revLabel: 'Annual income (grants, donations and contracts)', link: ['/it-support-nonprofits', 'IT for non-profits'],
      extra: function(c){ return {label: 'Catch-up overtime and funder reporting', value: c.staffDay * c.days * 0.25}; },
      cons: function(c){ return [
        'Services to the people you support stop or fall back to paper. For vulnerable people that is a safeguarding question, not just an IT one.',
        'Online donations, fundraising pages and direct debit runs can stall, and a campaign that misses its window rarely makes the money back.',
        'Grant reports and funder deadlines slip. Funders forgive an incident; they are less forgiving of one that reveals weak controls.',
        'Case records may hold sensitive personal data, so the regulator may need to be told within 72 hours.',
        'Staff and volunteers lose a week of work, then spend weeks catching up on top of their normal load.'
      ]; } }
  };
  function el(id){ return document.getElementById(id); }
  function num(id){ var v = parseFloat(el(id).value); return isFinite(v) && v > 0 ? v : 0; }
  function money(v, cur){
    var s = cur === 'GBP' ? '£' : '€';
    if (v >= 1e6) return s + (v / 1e6).toFixed(v >= 1e7 ? 0 : 1) + 'm';
    if (v >= 1e4) return s + Math.round(v / 1e3) + 'k';
    return s + (Math.round(v / 10) * 10).toLocaleString('en-IE');
  }
  function setModel(){
    var m = M[el('dtc-model').value];
    el('dtc-idle').value = m.idle; el('dtc-lost').value = m.lost;
    el('dtc-rev-l').textContent = m.revLabel || 'Annual revenue';
  }
  function calc(){
    var cur = el('dtc-cur').value, key = el('dtc-model').value, m = M[key],
        rev = num('dtc-rev'), staff = Math.max(1, num('dtc-staff')), pay = num('dtc-pay'),
        idle = Math.min(100, num('dtc-idle')) / 100, lost = +el('dtc-lost').value,
        margin = num('dtc-margin') / 100, days = Math.max(1, Math.min(30, Math.round(num('dtc-days')) || 1));
    /* 250 trading days and 230 staff days a year, 8-hour working day. */
    var revDay = rev / 250 * lost, staffDay = staff * pay / 230 * idle, day = revDay + staffDay, hour = day / 8;
    /* Emergency recovery: specialist help, overtime to catch up, replacement kit.
       Half the allowance for one or two days, the full allowance from three days on. */
    var recoverFull = 5000 + 300 * staff, recover = days <= 2 ? recoverFull * 0.5 : recoverFull;
    var c = {rev: rev, staff: staff, days: days, margin: margin, staffDay: staffDay, money: function(v){ return money(v, cur); }};
    var extra = m.extra(c);
    var total = day * days + recover + (extra ? extra.value : 0);
    var profit = rev * margin;
    var rows = [['Revenue lost for good', revDay * days], ['Wages paid for work that cannot be done', staffDay * days], ['Emergency recovery and catch-up', recover]];
    if (extra) rows.push([extra.label, extra.value]);
    var dLabel = days === 1 ? 'one working day' : days + ' working days';
    el('dtc-out').innerHTML = '<h3>What ' + dLabel + ' down would cost ' + m.name + ' like yours</h3><div class="dtc-kpis">'
      + '<div class="dtc-kpi"><b>' + money(hour, cur) + '</b><span>Every hour your systems are down</span></div>'
      + '<div class="dtc-kpi"><b>' + money(day, cur) + '</b><span>A full working day</span></div>'
      + '<div class="dtc-kpi"><b>' + money(total, cur) + '</b><span>' + dLabel.charAt(0).toUpperCase() + dLabel.slice(1) + ' down, with recovery costs</span></div>'
      + (profit ? '<div class="dtc-kpi"><b>' + Math.round(total / profit * 100) + '%</b><span>Of a year&rsquo;s ' + (key === 'mission' ? 'surplus' : 'operating profit') + '</span></div>' : '')
      + '</div>'
      + '<table><tr><th>Where the money goes</th><th class="n">Cost</th></tr>'
      + rows.map(function(r){ return '<tr><td>' + r[0] + '</td><td class="n">' + money(r[1], cur) + '</td></tr>'; }).join('')
      + '<tr><td><strong>Total</strong></td><td class="n"><strong>' + money(total, cur) + '</strong></td></tr></table>'
      + '<h4>What actually goes wrong for ' + m.name + '</h4><ul class="dtc-cons">' + m.cons(c).map(function(t){ return '<li>' + t + '</li>'; }).join('') + '</ul>'
      + '<p>The number that changes this most is how fast you can recover, which comes down to backups you have actually tested and a plan everyone knows. Our free <a href="/business-continuity-plan#template">business continuity plan template</a> walks you through both. See also <a href="' + m.link[0] + '">' + m.link[1] + '</a>.</p>'
      + '<div class="dtc-cta"><a class="btn green" href="/business-continuity-plan#template">Get the free plan template</a>'
      + '<a class="btn" href="https://calendly.com/dividendit/an-honest-read-on-your-it" target="_blank" rel="noopener" onclick="trackEvent(\'book_call_click\',{location:\'downtime-calculator-result\'})">Talk through your number: 20 minutes, free</a></div>';
    /* The off-ramp: the same numbers, the upside. Typical settings from /ai-automation-calculator:
       25% of time on routine work, half of it taken on by AI, 37.5-hour week. */
    var freed = staff * 0.25 * 0.5, people = freed >= 10 ? Math.round(freed) : Math.round(freed * 2) / 2;
    var q = 'cur=' + cur + '&rev=' + Math.round(rev) + '&staff=' + Math.round(staff) + '&pay=' + Math.round(pay);
    document.getElementById('dtc-ramp').innerHTML = '<div class="label">The other side of the ledger</div>'
      + '<h3>Technology is a risk you can manage. It is also how you grow.</h3>'
      + '<p>Downtime is worth planning for, not losing sleep over. The same systems, set up well, can give your team time back: with your numbers and typical settings, AI could free about <strong>'
      + Math.round(freed * 37.5) + ' hours a week</strong>, ' + (people === 1 ? 'one person' : people + ' people') + '&rsquo;s worth of time, for work that grows the business and what it is worth.</p>'
      + '<div class="dtc-cta"><a class="btn green" href="/ai-automation-calculator?' + q + '" onclick="trackEvent(\'offramp_click\',{from:\'downtime-calculator\',to:\'ai-automation-calculator\'})">See what AI could add</a>'
      + '<small>Your numbers carry across.</small></div>';
  }
  /* Links to UK owners carry ?cur=GBP so the calculator opens in sterling. */
  var qc = new URLSearchParams(location.search).get('cur');
  if (qc === 'GBP' || qc === 'EUR') el('dtc-cur').value = qc;
  var f = el('dtc'), used = false;
  el('dtc-model').addEventListener('change', function(){ setModel(); if (typeof trackEvent === 'function') trackEvent('calculator_model', {calculator: 'downtime', model: el('dtc-model').value}); });
  f.addEventListener('input', calc); f.addEventListener('change', calc);
  function track(){ if (!used && typeof trackEvent === 'function') { used = true; trackEvent('calculator_used', {calculator: 'downtime'}); } }
  f.addEventListener('input', track); f.addEventListener('change', track);
  /* Deep links: /downtime-calculator?model=supply preselects a business model. */
  try { var qm = new URLSearchParams(location.search).get('model'); if (qm && M[qm]) { el('dtc-model').value = qm; setModel(); } } catch (e) {}
  calc();
})();
</script>
'''

DOWNLOAD = STYLE + r'''
<div class="bcp-dl" id="bcp-dl">
  <h3>Free business continuity plan template</h3>
  <p style="margin:0;font-size:.95rem">Seven short sections, written for owners rather than auditors, in Word and PDF. Fill it in over an afternoon.</p>
  <ul>
    <li>Who to call, with space for the numbers you will need when email is down</li>
    <li>What must not stop, and how you would keep it going by hand</li>
    <li>Your systems, with recovery targets in plain words</li>
    <li>First steps for ransomware, payment fraud, outages and losing the office</li>
  </ul>
  <form id="bcp-form" action="https://formspree.io/f/xlgvqpbb" method="POST" novalidate>
    <div class="row">
      <input type="text" name="name" placeholder="Your name" aria-label="Your name" autocomplete="name" required>
      <input type="email" name="email" placeholder="Your work email" aria-label="Your work email" autocomplete="email" required>
      <input type="text" name="company" placeholder="Company (optional)" aria-label="Company" autocomplete="organization">
    </div>
    <div class="bcp-hp" aria-hidden="true"><label for="bcp-web">Leave this field empty</label>
      <input type="text" id="bcp-web" name="_gotcha" tabindex="-1" autocomplete="off"></div>
    <input type="hidden" name="_subject" value="Business continuity template download">
    <button type="submit">Get the template &rarr;</button>
    <p style="font-size:.8rem;color:var(--text-muted);margin:.6rem 0 0">The download links appear straight away. Ethan may email once to ask if it helped. No sales sequence.</p>
  </form>
  <div class="bcp-files" id="bcp-files" aria-live="polite">
    <p style="margin:0 0 .3rem"><strong>Here you go.</strong> Download whichever suits you:</p>
    <a href="/assets/downloads/business-continuity-plan-template.docx" download onclick="trackEvent('file_download',{file:'bcp-template-docx'})">Word template (.docx)</a>
    <a href="/assets/downloads/business-continuity-plan-template.pdf" download onclick="trackEvent('file_download',{file:'bcp-template-pdf'})">PDF to print (.pdf)</a>
  </div>
</div>
<script>
(function(){
  var started = Date.now(), f = document.getElementById('bcp-form'), files = document.getElementById('bcp-files');
  function show(){ f.style.display = 'none'; files.style.display = 'block'; }
  f.addEventListener('submit', function(ev){
    ev.preventDefault();
    if (f._gotcha.value || Date.now() - started < 4000) { show(); return; }
    if (!f.email.value || f.email.value.indexOf('@') < 1 || !f.name.value) { f.reportValidity && f.reportValidity(); return; }
    var data = {}; new FormData(f).forEach(function(v, k){ data[k] = v; });
    fetch(f.action, {method: 'POST', headers: {'Content-Type': 'application/json', 'Accept': 'application/json'}, body: JSON.stringify(data)})
      .then(function(r){ return r.ok; }, function(){ return false; })
      .then(function(sent){ show(); if (typeof trackEvent === 'function') trackEvent(sent ? 'generate_lead' : 'form_send_failed', {form: 'bcp-template'}); });
  });
})();
</script>
'''


PAGES = [

dict(
    kind='article', slug='business-continuity-plan',
    title='Business Continuity Plan Template (Free) | Dividend IT',
    og_title='Business continuity plan for a small business, with a free template',
    meta='How to write a business continuity plan for a small business in an afternoon, with a free Word and PDF template built around your IT, your people and your cash.',
    card_kind='Pillar guide', card_title='Business Continuity Plan for a Small Business',
    card_desc='What goes in it, how to test it, and a free Word and PDF template.',
    trail=[('Insights', '/insights'), ('Business continuity plan', '/business-continuity-plan')],
    eyebrow='Business continuity', read=10,
    extra_schema=[{
        '@context': 'https://schema.org', '@type': 'DigitalDocument',
        'name': 'Business Continuity Plan Template',
        'description': 'A free seven-section business continuity plan template for businesses of six people or more, in Word and PDF.',
        'url': 'https://dividendit.com/business-continuity-plan#template',
        'encodingFormat': ['application/vnd.openxmlformats-officedocument.wordprocessingml.document', 'application/pdf'],
        'isAccessibleForFree': True,
        'author': {'@id': 'https://dividendit.com/#org'},
    }],
    h1='Business continuity plan for a small business, <em>with a free template</em>',
    sub='A business continuity plan is a short written answer to one question: if something stops us working tomorrow, what do we do in the first hour, the first day and the first week? For a business of six people or more it should fit on a few pages, and it is mostly about your systems, your people and your cash.',
    sections=[
        ('what', 'What a business continuity plan is, in one paragraph', '''
<p>A business continuity plan says which parts of the business must keep going, what they depend on, how long each can stop, and who does what when something goes wrong. It is written before the bad day, so that on the bad day nobody is guessing.</p>
<p>Most small business plans fail for the same reason: they are written to satisfy an insurer or a customer questionnaire, then filed. The plan that works is the one your team has read, that lists real phone numbers, and that has been tested at least once. Today almost every serious interruption to a small business runs through IT, whether it is ransomware, a mailbox takeover, a failed server or a lost internet line. So a useful plan starts there.</p>
'''),
        ('contents', 'What goes in a small business continuity plan', '''
<p>Seven sections cover what a business of your size needs. Anything more is usually padding.</p>
<ol>
<li><strong>Who to call.</strong> Your IT provider, your bank&rsquo;s fraud line, your insurer&rsquo;s incident line, key suppliers and vendors, written down with mobile numbers, because email may be down.</li>
<li><strong>What must not stop.</strong> The handful of activities that earn money or keep customers: taking orders, paying people, invoicing, answering customers. For each, how long it can stop before real damage, and how you would do it by hand.</li>
<li><strong>Your systems.</strong> Email, accounts, files, your line-of-business system and phones: who owns each, where the data lives, how it is backed up, when a backup was last actually restored, and how long you can be without it.</li>
<li><strong>Who can do what.</strong> A second person for every task only one person can do today, such as approving payments, running payroll or holding admin passwords.</li>
<li><strong>First steps for the likely incidents.</strong> A few lines each for a cyber attack, payment fraud, a key system failing, losing internet or phones, losing the office and losing a key person.</li>
<li><strong>Telling people.</strong> Who speaks to staff, customers, suppliers, your insurer and, where personal data is involved, the regulator.</li>
<li><strong>Testing and review.</strong> When it was last tested, what went wrong, and what was fixed.</li>
</ol>
<p>That is exactly the structure of our free template below.</p>
'''),
        ('template', 'Download the free template', DOWNLOAD),
        ('write', 'How to write it in an afternoon', '''
<ol>
<li><strong>Get the right three people in a room.</strong> The owner or MD, whoever runs finance, and whoever knows your systems best, internal or your IT provider.</li>
<li><strong>Start with what must not stop.</strong> Agree the four or five critical activities before anything else. Everything else in the plan exists to protect them.</li>
<li><strong>Put a cost on an hour.</strong> Our <a href="/downtime-calculator">cost of downtime calculator</a> gives you a figure in two minutes. It turns &ldquo;how long can we be down?&rdquo; from a debate into a decision.</li>
<li><strong>Fill in the systems table honestly.</strong> If nobody knows when a backup was last restored, write &ldquo;never&rdquo;. That single word is usually the most valuable finding in the whole exercise.</li>
<li><strong>Name a second person for everything.</strong> Key-person risk is the gap smaller businesses miss most often.</li>
<li><strong>Print it.</strong> Two copies, one off site. A plan stored only on the server that has just been encrypted is not a plan.</li>
</ol>
'''),
        ('test', 'How to test a business continuity plan', '''
<p>A plan that has never been tested is a guess. Two simple tests cover most of what matters.</p>
<p><strong>A tabletop exercise, once a year.</strong> Sit the team round a table for an hour and walk through one scenario: &ldquo;It is Monday at 9am and every file on the server is encrypted. What happens next?&rdquo; Follow the plan step by step and write down every point where someone hesitates, a number is missing or two people think they are in charge. Those gaps are the point of the exercise.</p>
<p><strong>A real test restore, at least every quarter.</strong> Pick a system and restore it from backup, then time how long it takes. This is the only way to know whether your recovery targets are real. Attackers now go after backups first, which is why we recommend <a href="/immutable-backups">immutable backups and regular test restores</a>.</p>
'''),
        ('update', 'How often to update it', '''
<p>Review it at least once a year, and straight away after any of these:</p>
<ul>
<li>an incident or a near miss;</li>
<li>a new main system, an office move or a change of IT provider;</li>
<li>a key person leaving, or changing role;</li>
<li>a change in what customers or insurers ask of you.</li>
</ul>
<p>Most updates take ten minutes: a phone number, a name, a new system added to the table.</p>
'''),
        ('vs-dr', 'Business continuity versus disaster recovery', '''
<p>They are often confused, and the difference matters when you are deciding what to spend.</p>
<p><strong>Disaster recovery</strong> is the technical part: getting systems and data back. Backups, restore procedures and recovery times. It is the IT provider&rsquo;s job to design and prove.</p>
<p><strong>Business continuity</strong> is the whole business: keeping customers served and cash moving while the systems come back, and making the decisions only the owner can make. Disaster recovery sits inside it.</p>
<p>A business with good backups and no continuity plan recovers its data but loses its customers. A business with a plan and no working backups has a very well organised bad week. You need both. Our <a href="/backup-dr">backup and disaster recovery</a> service covers the first; this template is where the second starts.</p>
'''),
        ('cost', 'What an hour of downtime really costs', '''
<p>Two things add up when systems stop: revenue that is lost for good because customers go elsewhere, and wages paid for work that cannot be done. For a typical 40-person business on &euro;5m revenue, that comes to about &euro;1,700 an hour, or &euro;14,000 a working day, before anyone pays for the recovery itself.</p>
<p>Work out your own figure with the <a href="/downtime-calculator">cost of downtime calculator</a>. If the cause is a cyber attack, the <a href="/cyber-risk-calculator">cyber risk calculator</a> adds the chance of it happening and the effect on what your business is worth.</p>
<p>If something has already gone wrong, stop reading and go to <a href="/been-hacked-first-24-hours">what to do in the first 24 hours</a>.</p>
'''),
    ],
    faqs=[
        ('How do you write a business continuity plan for a small business?', 'Agree the four or five activities that must not stop, list the systems and people each depends on, set how long each can be down, name a second person for every critical task, and write the first steps for the most likely incidents. Our free template takes you through it in seven short sections.'),
        ('What are the main parts of a business continuity plan?', 'Who to call, what must not stop, your systems and recovery targets, who can do what, first steps for likely incidents, how you will tell people, and a record of testing and review.'),
        ('How do you test a business continuity plan?', 'Run a one-hour tabletop exercise once a year, walking the team through a realistic scenario, and test-restore at least one system from backup every quarter. Write down every gap you find and fix it.'),
        ('How often should a business continuity plan be updated?', 'At least once a year, and straight away after an incident, a new system, an office move, a change of IT provider or a key person leaving.'),
        ('Is disaster recovery part of business continuity?', 'Yes. Disaster recovery is getting systems and data back. Business continuity is keeping the business running while that happens, and it includes disaster recovery.'),
        ('Do we need to tell the regulator if an incident involves personal data?', 'If personal data may have been exposed, GDPR generally requires the regulator to be told within 72 hours of becoming aware, unless the breach is unlikely to put anyone at risk. In Ireland that is the Data Protection Commission, in the UK the ICO. Take advice early.'),
    ],
    sources=[GDPR33],
    related=['downtime-calculator', 'backup-dr', 'immutable-backups', 'been-hacked-first-24-hours', 'cyber-incident-response-plan', 'cyber-risk-calculator'],
    cta_h='Want someone to fill it in with you?',
    cta_p='A 20-minute call to go through your systems, your backups and the gaps that matter most. No jargon, no obligation.',
    cta_secondary=('Work out your cost of downtime', '/downtime-calculator'),
),

dict(
    kind='article', slug='downtime-calculator',
    title='Cost of Downtime Calculator | Dividend IT',
    og_title='Cost of downtime calculator: what does an hour offline cost your business?',
    meta='A free cost of downtime calculator for business owners: what an hour, a day and a week without systems would cost, adjusted to how your business makes money.',
    card_kind='Tool', card_title='Cost of Downtime Calculator',
    card_desc='What an hour, a day and a week without your systems would cost you.',
    trail=[('Insights', '/insights'), ('Business continuity plan', '/business-continuity-plan'), ('Downtime calculator', '/downtime-calculator')],
    eyebrow='Calculator', read=3, mid_cta=False,
    extra_schema=[{
        '@context': 'https://schema.org', '@type': 'WebApplication',
        'name': 'Cost of Downtime Calculator',
        'url': 'https://dividendit.com/downtime-calculator',
        'applicationCategory': 'BusinessApplication', 'operatingSystem': 'Any',
        'offers': {'@type': 'Offer', 'price': '0', 'priceCurrency': 'EUR'},
        'provider': {'@id': 'https://dividendit.com/#org'},
    }],
    h1='Cost of downtime calculator: <em>what does an hour offline cost you?</em>',
    sub='Choose how your business makes money, enter a few numbers, and see what an hour, a day and a week without your systems would cost, and what actually goes wrong for a business like yours. It runs in your browser and nothing is stored.',
    sections=[
        ('calculator', 'Work out your cost of downtime', CALC),
        ('how', 'How the calculator works', '''
<p>Downtime costs a business in two ways, and the calculator adds them together.</p>
<p><strong>Revenue lost for good.</strong> Not every sale is lost when systems stop. Some customers wait, some come back tomorrow. Your answer to &ldquo;what do customers do?&rdquo; sets the share of a normal day&rsquo;s revenue that is lost outright: 15% if they wait, 35% if some go elsewhere, 70% if they buy from whoever is open. A trading year is taken as 250 days.</p>
<p><strong>Wages for work that cannot be done.</strong> The share of staff who cannot work without systems, multiplied by what they cost per day, taken as 230 working days a year.</p>
<p><strong>Recovery.</strong> We add an allowance for emergency specialist help, overtime to catch up and replacement equipment: &euro;5,000 plus &euro;300 per member of staff for an outage of three days or more, half that for one or two days.</p>
<p><strong>What your business model adds.</strong> The same week costs different businesses in different ways, so choosing your business model sets sensible starting values for staff and customers and adds one cost line of its own. These are planning allowances based on our experience, not published averages:</p>
<div class="tbl-wrap"><table class="cmp">
<tr><th>Business model</th><th>What hurts most</th><th>The extra cost line</th></tr>
<tr><td>Supply chain: distribution, manufacturing, FMCG</td><td>Orders that cannot ship, and customers with a second supplier</td><td>Late-delivery penalties, chargebacks and expedited freight: 4% of revenue for the days you are down</td></tr>
<tr><td>Trust-based: financial services, legal, accountancy, medical</td><td>Clients wait, then some leave because they no longer feel their information is safe</td><td>Clients lost afterwards (1.5% of annual revenue for a week, valued at your margin or 25%) plus &euro;10,000 of legal and notification advice</td></tr>
<tr><td>Multi-site: hotels, hospitality, retail</td><td>Every site stops taking bookings and payments at once</td><td>Refunds, compensation and walk-outs: 3% of revenue for the days you are down</td></tr>
<tr><td>Mission-funded: non-profits, charities, social enterprises</td><td>Services to beneficiaries stop, and funder deadlines slip</td><td>Catch-up overtime and funder reporting: a quarter of the idle wage cost</td></tr>
<tr><td>Office-based or general</td><td>Work waits, billing slips</td><td>None beyond the three lines above</td></tr>
</table></div>
<p>It leaves out things that are real but hard to put a number on: customers who quietly leave months later, contract penalties, and the time owners spend firefighting. So treat the result as a floor.</p>
'''),
        ('next', 'What to do with your number', '''
<p>Compare the cost of a week with what you spend on keeping systems running and recoverable. For most businesses the week costs more than a year of doing it properly.</p>
<p>Then cut the number down. The fastest way is to shorten recovery: backups that cannot be deleted by an attacker and that have been <a href="/immutable-backups">test-restored</a>, and a written <a href="/business-continuity-plan">business continuity plan</a> that everyone knows. Our free template gets you there in an afternoon.</p>
'''),
    ],
    faqs=[
        ('How do you calculate the cost of downtime?', 'Add the revenue lost for good while systems are down to the cost of staff who cannot work, then add the cost of recovery. This calculator does that from your revenue, headcount, staff costs and how your customers behave when you are unavailable.'),
        ('What is the average cost of downtime for a small business?', 'It varies widely with revenue, headcount and how quickly customers go elsewhere. For a 40-person business on five million in revenue, the calculator gives about €1,700 an hour, or €14,000 a working day, with its default settings. Put in your own numbers for a figure that means something to you.'),
        ('How long does downtime last after a ransomware attack?', 'With tested, immutable backups, most smaller businesses are back within one to two working days. Without them, a week or more is common, and some never fully recover their data.'),
        ('Does the cost of downtime depend on the type of business?', 'Yes. A distributor loses orders to competitors and pays late-delivery penalties, a hotel loses walk-in trade at every site at once, and a financial or legal firm loses fewer sales that week but more clients afterwards. The calculator asks how your business makes money and adjusts the costs and consequences to match.'),
        ('Do you store the numbers I enter?', 'No. The calculation runs in your browser and nothing is sent anywhere.'),
    ],
    sources=[],
    related=['business-continuity-plan', 'cyber-risk-calculator', 'ai-automation-calculator', 'backup-dr', 'immutable-backups', 'cost-calculator'],
    cta_h='Want to bring that number down?',
    cta_p='A 20-minute call on how fast you could really recover, and what would shorten it. No jargon, no obligation.',
    cta_secondary=('Get the free continuity plan template', '/business-continuity-plan#template'),
),
]
