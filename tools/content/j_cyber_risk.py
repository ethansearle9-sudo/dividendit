"""Cyber risk management cluster: pillar, calculator and supporting articles.

Pillar:   /cyber-risk-management   (target: cyber risk management, managing cyber risk)
Tool:     /cyber-risk-calculator   (target: cyber risk calculator, cost of a cyber attack calculator)
Clusters: /immutable-backups, /cyber-incident-response-plan,
          /data-breach-notification, /lost-or-stolen-laptop

Every cluster links up to the pillar with descriptive anchor text, and the
pillar links down to every cluster page.
"""

CSBS26 = '<a href="https://www.gov.uk/government/statistics/cyber-security-breaches-survey-20252026/cyber-security-breaches-survey-20252026" target="_blank" rel="noopener">UK Government, Cyber Security Breaches Survey 2025/2026</a>'
SOPHOS_BK = '<a href="https://www.sophos.com/en-gb/blog/the-impact-of-compromised-backups-on-ransomware-outcomes" target="_blank" rel="noopener">Sophos, The Impact of Compromised Backups on Ransomware Outcomes (2024)</a>'
HISCOX = '<a href="https://www.hiscoxgroup.com/cyber-readiness" target="_blank" rel="noopener">Hiscox Cyber Readiness Report</a>'
AFP = '<a href="https://www.afponline.org/payments-fraud" target="_blank" rel="noopener">Association for Financial Professionals, Payments Fraud and Control Survey</a>'
DPC = '<a href="https://www.dataprotection.ie/organisations/know-your-obligations/breach-notification" target="_blank" rel="noopener">Data Protection Commission (Ireland), Breach Notification</a>'
ICO = '<a href="https://ico.org.uk/for-organisations/report-a-breach/" target="_blank" rel="noopener">Information Commissioner&rsquo;s Office (UK), Report a breach</a>'
REPORTFRAUD = '<a href="https://www.reportfraud.police.uk/news/report-fraud-service-goes-live/" target="_blank" rel="noopener">City of London Police, Report Fraud service</a>'
NCSC_IE = '<a href="https://www.ncsc.gov.ie/" target="_blank" rel="noopener">National Cyber Security Centre (Ireland)</a>'
NCSC_UK = '<a href="https://www.ncsc.gov.uk/collection/small-business-guide" target="_blank" rel="noopener">NCSC (UK), Small Business Guide</a>'
NIS2 = '<a href="https://eur-lex.europa.eu/eli/dir/2022/2555/oj" target="_blank" rel="noopener">Directive (EU) 2022/2555 (NIS2), Article 23</a>'


# --------------------------------------------------------------------------
# The calculator. Plain HTML + inline script so it runs inside the article
# layout without touching the shared CSS or JS.
# --------------------------------------------------------------------------
CALC = r'''
<style>
.crc{background:var(--off-white);border:1px solid var(--border);border-radius:12px;padding:1.6rem 1.6rem 1.2rem;margin:1.5rem 0 2rem}
.crc h3{margin:1.4rem 0 .6rem;font-size:1.05rem}
.crc h3:first-child{margin-top:0}
.crc-grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(230px,1fr));gap:1rem 1.2rem}
.crc label{display:block;font-size:.88rem;font-weight:600;color:var(--text-dark);margin-bottom:.3rem}
.crc small{display:block;font-size:.8rem;color:var(--text-muted);margin-top:.25rem;line-height:1.4}
.crc input[type=number],.crc select{width:100%;padding:.6rem .7rem;border:1px solid var(--mid-grey);border-radius:6px;font:inherit;font-size:.95rem;background:#fff;color:var(--text-dark)}
.crc-ctl{display:grid;grid-template-columns:1fr auto;gap:.6rem 1rem;align-items:center;padding:.65rem 0;border-bottom:1px solid var(--border)}
.crc-ctl:last-child{border-bottom:0}
.crc-ctl p{margin:0;font-size:.93rem;line-height:1.45}
.crc-ctl p span{display:block;font-size:.8rem;color:var(--text-muted)}
.crc-yn{display:flex;gap:.35rem}
.crc-yn label{margin:0;font-weight:500;font-size:.85rem;border:1px solid var(--mid-grey);border-radius:100px;padding:.3rem .75rem;cursor:pointer;background:#fff;white-space:nowrap}
.crc-yn input{position:absolute;opacity:0;width:1px;height:1px}
.crc-yn input:checked+span{font-weight:700;color:var(--accent-green)}
.crc-yn label:has(input:checked){border-color:var(--accent-green);background:var(--accent-green-light)}
.crc-yn input:focus-visible+span{outline:2px solid var(--accent-green);outline-offset:3px}
.crc-out{background:var(--text-dark);color:#fff;border-radius:12px;padding:1.6rem;margin:1.5rem 0}
.crc-out h3{color:#fff;margin:0 0 1rem;font-family:var(--font-display);font-weight:400;font-size:1.45rem}
.crc-kpis{display:grid;grid-template-columns:repeat(auto-fit,minmax(170px,1fr));gap:1rem;margin-bottom:1.2rem}
.crc-kpi{background:rgba(255,255,255,.07);border-radius:8px;padding:.9rem 1rem}
.crc-kpi b{display:block;font-family:var(--font-display);font-weight:400;font-size:1.65rem;line-height:1.15;color:#fff}
.crc-kpi span{font-size:.8rem;color:rgba(255,255,255,.72);line-height:1.35;display:block;margin-top:.3rem}
.crc-band{display:inline-block;padding:.2rem .7rem;border-radius:100px;font-size:.8rem;font-weight:700;letter-spacing:.04em;text-transform:uppercase}
.crc-band.r{background:#8a1c1c}.crc-band.a{background:#9a6a07}.crc-band.g{background:#2d6a4f}
.crc-out table{width:100%;border-collapse:collapse;font-size:.9rem;margin:.4rem 0 1rem}
.crc-out th,.crc-out td{text-align:left;padding:.5rem .4rem;border-bottom:1px solid rgba(255,255,255,.14);vertical-align:top}
.crc-out th{font-size:.72rem;text-transform:uppercase;letter-spacing:.06em;color:rgba(255,255,255,.6)}
.crc-out td.n,.crc-out th.n{text-align:right;white-space:nowrap}
.crc-out ol{margin:.3rem 0 0 1.2rem;padding:0}
.crc-out li{margin:.35rem 0;font-size:.93rem;line-height:1.5;color:rgba(255,255,255,.9)}
.crc-out a{color:#b7dac9}
.crc-out p{color:rgba(255,255,255,.82);font-size:.88rem;margin:.6rem 0 0;max-width:none}
.crc-form{background:#fff;border:1px solid var(--border);border-radius:12px;padding:1.4rem 1.6rem;margin:1rem 0 2rem}
.crc-form h3{margin:0 0 .4rem}
.crc-form .row{display:grid;grid-template-columns:repeat(auto-fit,minmax(200px,1fr));gap:.8rem;margin:.8rem 0}
.crc-form input{width:100%;padding:.65rem .75rem;border:1px solid var(--mid-grey);border-radius:6px;font:inherit}
.crc-form button{background:var(--accent-green);color:#fff;border:0;border-radius:6px;padding:.75rem 1.4rem;font:inherit;font-weight:600;cursor:pointer}
.crc-hp{position:absolute!important;left:-10000px!important;top:auto!important;width:1px!important;height:1px!important;overflow:hidden!important}
.crc-ok{display:none;color:var(--accent-green);font-weight:600;margin:.6rem 0 0}
@media(max-width:600px){.crc{padding:1.1rem}.crc-ctl{grid-template-columns:1fr}}
</style>

<form class="crc" id="crc" onsubmit="return false" aria-label="Cyber risk calculator">
  <h3>1. About your business</h3>
  <div class="crc-grid">
    <div><label for="crc-cur">Currency</label>
      <select id="crc-cur"><option value="EUR">Euro (&euro;)</option><option value="GBP">Sterling (&pound;)</option></select></div>
    <div><label for="crc-rev">Annual revenue</label>
      <input type="number" id="crc-rev" min="0" step="100000" value="5000000"></div>
    <div><label for="crc-staff">Number of staff</label>
      <input type="number" id="crc-staff" min="1" step="1" value="40"></div>
    <div><label for="crc-pay">Average cost per employee per year</label>
      <input type="number" id="crc-pay" min="0" step="1000" value="55000">
      <small>Salary plus employer costs.</small></div>
    <div><label for="crc-big">Largest single payment you make in a normal month</label>
      <input type="number" id="crc-big" min="0" step="1000" value="30000">
      <small>A supplier invoice, a deposit or a tax payment.</small></div>
    <div><label for="crc-margin">Operating profit margin (%)</label>
      <input type="number" id="crc-margin" min="0" max="80" step="1" value="12"></div>
    <div><label for="crc-mult">Valuation multiple of profit</label>
      <input type="number" id="crc-mult" min="1" max="20" step="0.5" value="5">
      <small>Four to six times is common for owner-managed businesses.</small></div>
    <div><label for="crc-data">Personal data you hold on customers</label>
      <select id="crc-data"><option value="3">A lot (health, financial or ID records)</option><option value="2" selected>Some (names, contacts, order history)</option><option value="1">Very little</option></select></div>
    <div><label for="crc-trust">How much do customers trust you with their money or information?</label>
      <select id="crc-trust"><option value="3">Completely: it is what we sell (finance, legal, medical, advisory)</option><option value="2" selected>A fair amount</option><option value="1">Not much: they buy a product</option></select></div>
  </div>

  <h3>2. What you have in place today</h3>
  <p style="font-size:.9rem;margin:0 0 .4rem">Answer honestly. &ldquo;Not sure&rdquo; counts as no, because a control nobody can vouch for is not one you can rely on.</p>
  <div id="crc-ctls"></div>
</form>

<div class="crc-out" id="crc-out" aria-live="polite"></div>

<form class="crc-form" id="crc-form" action="https://formspree.io/f/xlgvqpbb" method="POST" novalidate>
  <h3>Want a second opinion on your result?</h3>
  <p style="margin:0;font-size:.95rem">Leave your details and Ethan will send you a short, plain-English read on your result within one business day: what the number really means and the one thing he would fix first. No sales sequence.</p>
  <div class="row">
    <input type="text" name="name" placeholder="Your name" aria-label="Your name" autocomplete="name" required>
    <input type="email" name="email" placeholder="Your work email" aria-label="Your work email" autocomplete="email" required>
    <input type="text" name="company" placeholder="Company (optional)" aria-label="Company" autocomplete="organization">
  </div>
  <div class="crc-hp" aria-hidden="true">
    <label for="crc-web">Leave this field empty</label>
    <input type="text" id="crc-web" name="_gotcha" tabindex="-1" autocomplete="off">
  </div>
  <input type="hidden" name="_subject" value="Cyber risk calculator result">
  <input type="hidden" name="result" id="crc-result" value="">
  <button type="submit">Send me a read on my result &rarr;</button>
  <p class="crc-ok" id="crc-ok">Thanks. Ethan will be in touch within one business day.</p>
</form>

<script>
(function(){
  /* Controls: id, question, plain-English note, priority order for the action list
     (immutable backups first: they cap the worst case whatever else fails). */
  var CTL = [
    ['bk','Backups that cannot be changed or deleted, with a test restore at least every quarter','Immutable backups, checked by actually restoring from them.', '/immutable-backups'],
    ['mfa','Two-step sign-in on every email, remote access and finance account','Multi-factor authentication, with no exceptions for directors.', '/iam'],
    ['cb','A phone call-back to a known number before any change of bank details is paid','The single cheapest fraud control there is.', '/invoice-fraud'],
    ['edr','Modern protection on every laptop and server, watched by people around the clock','Endpoint detection and response with a 24/7 team behind it.', '/detection-response'],
    ['em','Email filtering, plus DMARC set to block fakes of your domain','Stops criminals sending email that looks like it comes from you.', '/how-to-spot-a-phishing-email'],
    ['pt','Security updates applied automatically, with proof, within 14 days','Patching on every device, not just the ones people remember.', '/endpoint-security'],
    ['tr','Staff fraud and phishing training at least twice a year','Short, practical and backed by simulated phishing tests.', '/how-to-spot-a-phishing-email'],
    ['lp','Admin rights kept to a few people, and leavers cut off the day they leave','Least privileged access, reviewed every quarter.', '/iam'],
    ['dl','Company files kept in the cloud, not just on laptops, and every laptop encrypted','So a lost laptop is a hardware cost, not a data breach.', '/lost-or-stolen-laptop'],
    ['ir','A written incident response plan, rehearsed in the last 12 months','Who decides what, who to call, and what to tell customers.', '/cyber-incident-response-plan']
  ];
  var box = document.getElementById('crc-ctls');
  CTL.forEach(function(c){
    var d = document.createElement('div'); d.className = 'crc-ctl';
    d.innerHTML = '<p>' + c[1] + '<span>' + c[2] + '</span></p><div class="crc-yn" role="radiogroup" aria-label="' + c[1].replace(/"/g,'') + '">'
      + ['yes','no','unsure'].map(function(v){
          var t = v === 'unsure' ? 'Not sure' : v.charAt(0).toUpperCase() + v.slice(1);
          return '<label><input type="radio" name="crc-' + c[0] + '" value="' + v + '"' + (v === 'unsure' ? ' checked' : '') + '><span>' + t + '</span></label>';
        }).join('') + '</div>';
    box.appendChild(d);
  });

  function num(id){ var v = parseFloat(document.getElementById(id).value); return isFinite(v) && v > 0 ? v : 0; }
  function has(k){ var r = document.querySelector('input[name="crc-' + k + '"]:checked'); return !!r && r.value === 'yes'; }
  function money(v, cur){
    var s = cur === 'GBP' ? '£' : '€';
    if (v >= 1e6) return s + (v / 1e6).toFixed(v >= 1e7 ? 0 : 1) + 'm';
    if (v >= 1e4) return s + Math.round(v / 1e3) + 'k';
    return s + (Math.round(v / 100) * 100).toLocaleString('en-IE');
  }
  function pct(p){ return (p * 100 < 1 ? '<1' : Math.round(p * 100)) + '%'; }

  function calc(){
    var cur = document.getElementById('crc-cur').value,
        rev = num('crc-rev'), staff = Math.max(1, num('crc-staff')), pay = num('crc-pay'),
        big = num('crc-big'), margin = num('crc-margin') / 100, mult = num('crc-mult') || 5,
        dataLvl = +document.getElementById('crc-data').value,
        trust = +document.getElementById('crc-trust').value;
    var day = rev / 250, staffDay = staff * pay / 230;

    /* Scenario 1: payment diverted by email fraud. Most of it is never recovered. */
    var pFraud = 0.12 * (has('cb') ? 0.3 : 1) * (has('mfa') ? 0.6 : 1) * (has('em') ? 0.7 : 1) * (has('tr') ? 0.7 : 1);
    var cFraud = big * 0.75 + 5000;

    /* Scenario 2: ransomware or a major outage. Downtime depends on the backups. */
    var pDown = 0.05 * (has('edr') ? 0.4 : 1) * (has('pt') ? 0.6 : 1) * (has('mfa') ? 0.6 : 1) * (has('lp') ? 0.7 : 1);
    var days = has('bk') ? 2 : 10;
    var cDown = days * (day * 0.3 + staffDay * 0.6) + (20000 + 500 * staff) * (has('ir') ? 0.7 : 1) * (has('bk') ? 0.6 : 1);

    /* Scenario 3: data breach (mailbox takeover, data theft, lost laptop) and the trust it costs. */
    var pData = 0.10 * (has('mfa') ? 0.5 : 1) * (has('dl') ? 0.75 : 1) * (has('lp') ? 0.8 : 1) * (has('tr') ? 0.8 : 1) * (has('edr') ? 0.8 : 1);
    var legal = [0, 8000, 20000, 45000][dataLvl] + 150 * staff * (dataLvl / 2);
    var churn = [0, 0.005, 0.02, 0.05][trust] * (has('ir') ? 0.6 : 1);
    var lostProfit = rev * churn * Math.max(margin, 0.25);   /* contribution lost on customers who leave */
    var cData = legal + lostProfit + 10000;

    var rows = [
      ['Payment diverted by email fraud', pFraud, cFraud],
      ['Ransomware or a major outage (' + days + ' working days down)', pDown, cDown],
      ['Data breach and loss of customer trust', pData, cData]
    ];
    var eal = rows.reduce(function(s, r){ return s + r[1] * r[2]; }, 0);
    var worst = Math.max(cFraud, cDown, cData);
    var anyP = 1 - rows.reduce(function(s, r){ return s * (1 - r[1]); }, 1);
    var profit = rev * margin;
    var valueHit = worst * mult;
    var score = CTL.filter(function(c){ return has(c[0]); }).length;
    var band = score >= 8 ? ['g','Well managed'] : score >= 5 ? ['a','Partly managed'] : ['r','Exposed'];

    var todo = CTL.filter(function(c){ return !has(c[0]); }).slice(0, 3);
    var out = '<h3>Your result <span class="crc-band ' + band[0] + '">' + band[1] + ': ' + score + ' of 10 controls</span></h3>'
      + '<div class="crc-kpis">'
      + '<div class="crc-kpi"><b>' + pct(anyP) + '</b><span>Rough chance of a serious, costly incident in the next 12 months</span></div>'
      + '<div class="crc-kpi"><b>' + money(worst, cur) + '</b><span>Cost of your most expensive likely incident</span></div>'
      + '<div class="crc-kpi"><b>' + (profit ? Math.round(worst / profit * 100) + '%' : '&ndash;') + '</b><span>Of one year&rsquo;s operating profit</span></div>'
      + '<div class="crc-kpi"><b>' + money(valueHit, cur) + '</b><span>Off the value of the business if it lands in the year a buyer looks at</span></div>'
      + '</div>'
      + '<table><tr><th>What could happen</th><th class="n">Chance this year</th><th class="n">Cost if it does</th></tr>'
      + rows.map(function(r){ return '<tr><td>' + r[0] + '</td><td class="n">' + pct(r[1]) + '</td><td class="n">' + money(r[2], cur) + '</td></tr>'; }).join('')
      + '<tr><td><strong>Expected cost per year</strong> (chance &times; cost, added up)</td><td></td><td class="n"><strong>' + money(eal, cur) + '</strong></td></tr></table>'
      + (todo.length ? '<strong>Where we would start</strong><ol>' + todo.map(function(c){ return '<li><a href="' + c[3] + '">' + c[1] + '</a></li>'; }).join('') + '</ol>'
                     : '<strong>All ten controls in place.</strong> The job now is proving they work: test restores, a rehearsed plan and a monthly report you can show an insurer or buyer.')
      + '<p>A planning estimate, not a quote or an actuarial model. The assumptions are set out below the calculator.</p>';
    document.getElementById('crc-out').innerHTML = out;
    document.getElementById('crc-result').value = band[1] + ', ' + score + '/10 controls; worst case ' + money(worst, cur)
      + '; expected per year ' + money(eal, cur) + '; value at risk ' + money(valueHit, cur)
      + '; revenue ' + money(rev, cur) + ', staff ' + staff + '; missing: ' + CTL.filter(function(c){ return !has(c[0]); }).map(function(c){ return c[0]; }).join(',');
  }
  document.getElementById('crc').addEventListener('input', calc);
  document.getElementById('crc').addEventListener('change', calc);
  calc();

  var started = Date.now(), f = document.getElementById('crc-form'), used = false;
  document.getElementById('crc').addEventListener('change', function(){
    if (!used && typeof trackEvent === 'function') { used = true; trackEvent('calculator_used', {calculator: 'cyber-risk'}); }
  });
  f.addEventListener('submit', function(ev){
    ev.preventDefault();
    var ok = document.getElementById('crc-ok');
    /* Spam trap: bots fill the hidden field or submit within seconds of loading. Pretend it worked. */
    if (f._gotcha.value || Date.now() - started < 4000) { ok.style.display = 'block'; return; }
    if (!f.email.value || f.email.value.indexOf('@') < 1 || !f.name.value) { f.reportValidity && f.reportValidity(); return; }
    var data = {}; new FormData(f).forEach(function(v, k){ data[k] = v; });
    fetch(f.action, {method: 'POST', headers: {'Content-Type': 'application/json', 'Accept': 'application/json'}, body: JSON.stringify(data)})
      .then(function(){ ok.style.display = 'block'; f.querySelector('button').disabled = true;
        if (typeof trackEvent === 'function') trackEvent('generate_lead', {form: 'cyber-risk-calculator'}); })
      .catch(function(){ ok.textContent = 'That did not send. Please email ethan@dividendit.com instead.'; ok.style.display = 'block'; });
  });
})();
</script>
'''


PAGES = [

# ==========================================================================
# PILLAR
# ==========================================================================
dict(
    kind='article', slug='cyber-risk-management',
    title='Cyber Risk Without the Panic: A Business Owner\'s Guide | Dividend IT',
    og_title='Cyber risk without the panic: a business owner\'s guide to managing cyber risk',
    meta='A plain-English guide to managing cyber risk for business owners: what a breach would cost you, which kind of business you are, backup first, a proven framework, and the finance controls that stop payment fraud.',
    card_kind='Pillar guide',
    card_title='Cyber Risk Without the Panic',
    card_desc='A business owner\'s guide to managing cyber risk in five steps, in plain English.',
    trail=[('Insights', '/insights'), ('Managing cyber risk', '/cyber-risk-management')],
    eyebrow='A business owner&rsquo;s guide to managing cyber risk',
    read=14,
    h1='Cyber risk <em>without the panic</em>',
    sub='The hype is real, but panic doesn&rsquo;t help. Manage cyber like any other business risk: work out what could actually happen to you, decide what you can live with, and put the basics in place properly. Five steps, in plain English, for the person whose money, reputation and business value are on the line.',
    sections=[
        ('panic', 'Why panic doesn&rsquo;t help', '''
<p>Every week another big name is breached, and every owner we speak to has a story about a supplier or a friend who was caught out. But panic doesn&rsquo;t help, and neither does buying every product a salesperson puts in front of you. The answer is to manage cyber like any other business risk.</p>
<p>It also helps to understand what the criminals are really after. The big breaches you read about leak our personal data: names, emails, phone numbers and account details. Criminals use that data to pretend to be someone we trust, and talk us out of money. Email and the phone are only how the request arrives. So cyber is as much a finance problem as a technology one.</p>
<p><strong>The good news is that the old-fashioned basics, done properly, remove most of the risk.</strong> Here is how to approach it, in five steps:</p>
<ol>
<li><strong>Ask what a breach would actually cost you.</strong> Most owners land on one of three things.</li>
<li><strong>Decide which kind of business you are,</strong> because that tells you where to spend first.</li>
<li><strong>Start with backup,</strong> because it is the only control that limits the damage once an attack gets through.</li>
<li><strong>Build the rest on a proven framework,</strong> boiled down to five jobs.</li>
<li><strong>Look after the money,</strong> because payment fraud reaches every business, breached or not.</li>
</ol>
'''),
        ('cost', 'Step 1: Ask what a breach would actually cost you', '''
<p>Forget the technology for a moment. Start by asking: if the worst happened tomorrow, what would it do to the business? For most owners the answer comes down to three things.</p>
<ol>
<li><strong>You can&rsquo;t trade.</strong> Criminals encrypt your systems and everything stops. Orders, invoicing, payroll and customer service all go quiet. Staff are paid to sit idle, customers go elsewhere, and the recovery bill arrives on top.</li>
<li><strong>Your data is stolen.</strong> Attackers often hit you twice: they lock your systems and take a copy of your data on the way out. If you hold personal information about clients, patients or staff, that brings the regulator and a reputational hit. Criminals also resell stolen data or use it to defraud the people it belongs to. If you have trade secrets, pricing or designs you wouldn&rsquo;t want a competitor to see, that&rsquo;s a loss too.</li>
<li><strong>Money goes to the wrong account.</strong> A convincing email or call persuades someone to pay a fraudster instead of a supplier. This one can happen even if your own systems are never breached.</li>
</ol>
<p>This is not rare. The UK Government&rsquo;s 2025/2026 survey found that <strong>43% of businesses identified a cyber breach or attack in the previous year, rising to 65% of medium-sized businesses</strong>. Most were caught or did little harm. The ones that do harm hit the profit and loss account, and then the value of the business, because a buyer prices in the risk.</p>
<p>And here is what surprises owners. Leaders who have been through a public breach often say the direct financial hit was survivable. What took far longer to repair was the damage to customer trust, and no insurance policy pays that back.</p>
<div class="note"><p><strong>Put your own number on it.</strong> The <a href="/cyber-risk-calculator">cyber risk calculator</a> estimates the cost of your most likely incidents, the chance of each, and the effect on what your business is worth. For the research behind the numbers, see <a href="/true-cost">the true cost of a cyber attack</a>.</p></div>
'''),
        ('which', 'Step 2: Decide which kind of business you are', '''
<p>Those three risks don&rsquo;t weigh the same for everyone. Place yourself on this table and you&rsquo;ll know where your money should go first.</p>
<div class="tbl-wrap"><table class="cmp">
<tr><th></th><th>Advisory or relationship business</th><th>Transactional or operational business</th></tr>
<tr><td><strong>Examples</strong></td><td>Accountants, solicitors, wealth managers, consultants</td><td>Distributors, manufacturers, logistics, retailers and e-commerce</td></tr>
<tr><td><strong>What hurts most</strong></td><td>Stolen client data: the regulator, your reputation, client trust</td><td>Not being able to trade: the website not taking orders, stock not moving, trucks waiting, fines for missed deliveries, customers going to a competitor</td></tr>
<tr><td><strong>A day of downtime</strong></td><td>Painful but survivable. Your people can keep talking to clients and managing the relationship, and you have time to recover before clients really feel it</td><td>Expensive by the hour, and customers may not come back</td></tr>
<tr><td><strong>Spend first on</strong></td><td>Protecting and governing data, and knowing who can see what</td><td>Fast, tested recovery, so you&rsquo;re trading again within hours</td></tr>
</table></div>
<p>Payment fraud sits across both columns. Every business that pays invoices by bank transfer is a target, whatever it does.</p>
<div class="note"><p><strong>Put a number on a day without systems.</strong> If you&rsquo;re on the transactional side, the <a href="/downtime-calculator">cost of downtime calculator</a> shows what an hour and a day of downtime costs you, in about a minute.</p></div>
'''),
        ('backup', 'Step 3: Start with backup, because it&rsquo;s your first line of defence', '''
<p>If everything else fails, a backup you can restore is what keeps the business alive. Every other control lowers the chance of an attack. Only backup limits the damage once one gets through. So start here.</p>
<p><strong>Begin with two business questions, not technical ones.</strong> How long can we be down before it really hurts? That&rsquo;s your recovery time. And how much recent work could we afford to lose and re-key? That&rsquo;s your recovery point. Work backwards from those answers to the backup you need, and get your IT provider to prove it in writing.</p>
<p><strong>Then make sure an attacker can&rsquo;t touch it.</strong> Criminals go after backups first, because a business that can restore doesn&rsquo;t pay. A sound setup for a business that can&rsquo;t afford to stop looks like this:</p>
<ul>
<li>Your systems back up automatically, as often as your recovery point demands.</li>
<li>A second copy is kept close to your main systems, on a separate, locked-down backup store. That might be on your premises, in a data centre or in a private cloud. It restores fast because nothing has to come back over the internet, and it stays under your control even if your cloud backup provider has a problem.</li>
<li>At the same time, a copy goes to the cloud and is made <a href="/immutable-backups">immutable</a>. That means nobody can change or delete it for a set period, including an attacker with your passwords.</li>
<li>For the most critical systems, the latest backup is restored automatically to a recovery site, somewhere other than where your main systems run. It&rsquo;s started up, checked as far as the login screen, then shut down again. If your main systems go down, you can switch over to it.</li>
</ul>
<style>
.fig{margin:1.6rem 0 1.8rem}
.fig .fig-scroll{overflow-x:auto;-webkit-overflow-scrolling:touch}
.fig svg{display:block;width:100%;min-width:640px;height:auto}
.fig figcaption{font-size:.85rem;color:var(--text-muted);margin-top:.5rem;text-align:center}
@media(max-width:700px){.fig figcaption::before{content:"Swipe to see the whole picture. ";font-weight:600}}
</style><figure class="fig"><div class="fig-scroll"><svg viewBox="0 0 760 316" role="img" aria-label="Three copies, so one failure never stops the business" font-family="DM Sans, Arial, sans-serif"><defs><marker id="arb" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" fill="#8a8780"/></marker></defs><text x="20" y="30" font-size="17" font-weight="600" fill="#1a1917">Three copies, so one failure never stops the business</text><rect x="20" y="104" width="210" height="136" rx="8" fill="#ffffff" stroke="#c9c6c0" stroke-width="1.25"/><text x="38" y="131" font-size="15" font-weight="600" fill="#1a1917">Your systems</text><text x="38" y="152" font-size="13" fill="#3d3c3a">Main app and files</text><text x="38" y="170" font-size="13" fill="#3d3c3a">Public or private cloud,</text><text x="38" y="188" font-size="13" fill="#3d3c3a">or on site</text><text x="38" y="206" font-size="13" fill="#3d3c3a">Backed up to your</text><text x="38" y="224" font-size="13" fill="#3d3c3a">recovery point</text><rect x="270" y="56" width="226" height="100" rx="8" fill="#ffffff" stroke="#c9c6c0" stroke-width="1.25"/><text x="288" y="83" font-size="15" font-weight="600" fill="#1a1917">Local copy (if needed)</text><text x="288" y="104" font-size="13" fill="#3d3c3a">Separate, locked-down store</text><text x="288" y="122" font-size="13" fill="#3d3c3a">Fast restores, no internet</text><text x="288" y="140" font-size="13" fill="#3d3c3a">Stays under your control</text><rect x="270" y="196" width="226" height="100" rx="8" fill="#e8f4ef" stroke="#2d6a4f" stroke-width="2"/><text x="288" y="223" font-size="15" font-weight="600" fill="#1a1917">Immutable cloud copy</text><text x="288" y="244" font-size="13" fill="#3d3c3a">Can&#8217;t be changed or deleted,</text><text x="288" y="262" font-size="13" fill="#3d3c3a">even with stolen passwords</text><text x="288" y="280" font-size="13" fill="#3d3c3a">Every business needs this one</text><rect x="532" y="196" width="208" height="100" rx="8" fill="#ffffff" stroke="#c9c6c0" stroke-width="1.25"/><text x="550" y="223" font-size="15" font-weight="600" fill="#1a1917">Recovery site</text><text x="550" y="244" font-size="13" fill="#3d3c3a">A second cloud or on site</text><text x="550" y="262" font-size="13" fill="#3d3c3a">Restored and checked to</text><text x="550" y="280" font-size="13" fill="#3d3c3a">the login screen, then off</text><g fill="none" stroke="#8a8780" stroke-width="1.25"><path d="M230 158.0H250V106.0H268" marker-end="url(#arb)"/><path d="M230 186.0H250V246.0H268" marker-end="url(#arb)"/><path d="M496 246.0H530" marker-end="url(#arb)"/></g></svg></div><figcaption>A layered backup: three copies, one of them immutable. Production and recovery can be any mix of public cloud, private cloud, data centre or on site.</figcaption></figure>
<p>The technology underneath is your choice. Your main systems might run in one of the big public clouds such as Azure or AWS, in a private cloud, or on your own site, depending on how your business works and how much flexible capacity it needs. The recovery site can sit somewhere else again: production can run in a public cloud and recover into a private cloud, for example. What protects you is having separate copies, one of them immutable, and proof that they restore. The brand of cloud matters much less.</p>
<p>The local copy and the standby site matter most where downtime is measured in lost transactions and lost customers. Every business needs the immutable copy. And every business needs <strong>automated test restores with a report</strong>: a backup is only proven when it has been restored, and the report is your evidence for the board and the insurer.</p>
<h3>A word on cloud software</h3>
<p>Many smaller businesses, and most professional firms, now run their main business tools as online software (SaaS) for accounts, practice management or their industry&rsquo;s main system. With SaaS you are handing the provider the risk and effort of running the infrastructure, so they are obliged to do security, backup and disaster recovery well on their side.</p>
<p>More and more providers, including Microsoft 365, Google Workspace and Salesforce, now let an independent backup service take its own copy of your data. Many still don&rsquo;t. And the law won&rsquo;t fill the gap for you. Since September 2025 the EU Data Act guarantees you can take your data with you when you leave a provider. It doesn&rsquo;t guarantee you can back it up while you stay. Read the fine print, and get in writing how your provider protects your data and how quickly you&rsquo;d get it back. Don&rsquo;t accept &ldquo;it&rsquo;s in the cloud&rdquo; as the answer.</p>
<p><strong>Be practical about it.</strong> We&rsquo;re fans of good SaaS. The big platforms generally run better than anything a smaller business could build itself. The leading accounting platforms, such as Xero and QuickBooks Online, let you export your data automatically every day through their API, and there are backup tools that do it for you. That export is a copy of your records, not a second system, so still plan for the worst case: if the platform were unavailable for days, how would you keep invoicing and paying, by hand or on another system? Ask your provider for their security certificate (SOC 2 or ISO 27001), how quickly they commit to restoring service and data, and when they last tested their own recovery. Get the answers in writing.</p>
<p>To turn all of this into a plan you can hand to your team, use our free <a href="/business-continuity-plan">business continuity plan template</a>.</p>
'''),
        ('framework', 'Step 4: Build the rest on a proven framework', '''
<p>Once you can recover, build the rest around a proven framework. The one we use is the NIST Cybersecurity Framework, published free by the US National Institute of Standards and Technology. It&rsquo;s used by businesses of every size around the world, and insurers and regulators recognise it. It lines up with ISO 27001 and the EU&rsquo;s NIS2 rules, so the work counts if you ever need either. It covers six areas: govern, identify, protect, detect, respond and recover. For a smaller business they boil down to five jobs:</p>
<ol>
<li><strong>Govern.</strong> Decide who owns cyber risk, write down a few simple rules, and review them like any other risk. It&rsquo;s what insurers ask about first. See <a href="/governance-cyber">cyber governance</a>.</li>
<li><strong>Know who can get into what.</strong> List your main systems and who should have access to each. Make sure new starters get only what they need, and that leavers lose access on their last day. See <a href="/iam">identity and access management</a>.</li>
<li><strong>Protect.</strong> The measures most owners already know: email security, a firewall, keeping software up to date, and a second step at sign-in on every account. Email security that checks who is really sending, and spots unusual behaviour, stops a lot of fraud before anyone sees it.</li>
<li><strong>Detect and respond.</strong> This is where most smaller businesses have nothing at all. Criminals now use AI to write convincing emails and move faster. The answer is to use AI to fight AI: systems that learn what normal looks like in your business and act within seconds when something isn&rsquo;t right, day or night. See <a href="/detection-response">detection and response</a>.</li>
<li><strong>Recover.</strong> Your backups and recovery site from step 3, tested regularly, plus a <a href="/cyber-incident-response-plan">plan for the day it goes wrong</a>.</li>
</ol>
<h3>Eight numbers to ask for every month</h3>
<p>What gets measured gets managed. Anyone running your IT should be able to give you these monthly.</p>
<div class="tbl-wrap"><table class="cmp">
<tr><th>The number</th><th>What good looks like</th><th>Why it matters</th></tr>
<tr><td>Date of the last successful test restore</td><td>Within the last 90 days</td><td>Proves you can recover, rather than hoping</td></tr>
<tr><td>Accounts without two-step sign-in</td><td>Zero</td><td>Stolen passwords are the most common way in</td></tr>
<tr><td>Devices with security updates more than 14 days late</td><td>Under 5%</td><td>Old weaknesses are what attackers scan for</td></tr>
<tr><td>Devices without active protection</td><td>Zero</td><td>One unprotected laptop is a door left open</td></tr>
<tr><td>People with admin rights</td><td>A handful, named</td><td>Limits the damage any one stolen account can do</td></tr>
<tr><td>Staff who clicked the last simulated phishing email</td><td>Falling, and under 5%</td><td>Shows whether training is working</td></tr>
<tr><td>Email domain protection (DMARC)</td><td>Set to reject fakes</td><td>Stops criminals emailing your customers as you</td></tr>
<tr><td>Serious alerts, and time to deal with them</td><td>Minutes, around the clock</td><td>An attacker caught in the first hour costs far less</td></tr>
</table></div>
<p>If the answer to any of these is &ldquo;we don&rsquo;t know&rdquo;, that is your first finding. None of this is new or exotic. Keep the basics working properly and you remove most of the risk.</p>
'''),
        ('money', 'Step 5: Look after the money', '''
<p>Payment fraud reaches every business, breached or not, so the finance controls matter as much as the technology. The fraud follows the same four steps every time, and each step can be broken. You only need one control to hold for the money to stay put.</p>
<figure class="fig"><div class="fig-scroll"><svg viewBox="0 0 760 280" role="img" aria-label="Every step of a payment fraud has a control that stops it" font-family="DM Sans, Arial, sans-serif"><defs><marker id="arf" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" fill="#8a8780"/></marker></defs><text x="20" y="30" font-size="17" font-weight="600" fill="#1a1917">Every step of a payment fraud has a control that stops it</text><text x="20" y="52" font-size="13" fill="#8a8780">Top row: how the fraud happens. Bottom row: what stops each step.</text><rect x="20" y="76" width="168" height="64" rx="8" fill="#ffffff" stroke="#c9c6c0" stroke-width="1.25"/><text x="104.0" y="103" text-anchor="middle" font-size="15" font-weight="600" fill="#1a1917">Your data leaks</text><text x="104.0" y="124" text-anchor="middle" font-size="13" fill="#3d3c3a">in someone&#8217;s breach</text><rect x="20" y="196" width="168" height="64" rx="8" fill="#e8f4ef" stroke="#2d6a4f" stroke-width="2"/><text x="104.0" y="223" text-anchor="middle" font-size="15" font-weight="400" fill="#1a1917">Assume your details</text><text x="104.0" y="244" text-anchor="middle" font-size="13" fill="#3d3c3a">are already out there</text><path d="M104 140V196" stroke="#8a8780" stroke-width="1.25" stroke-dasharray="4 4" fill="none"/><path d="M188 108.0H202" stroke="#8a8780" stroke-width="1.25" fill="none" marker-end="url(#arf)"/><rect x="204" y="76" width="168" height="64" rx="8" fill="#ffffff" stroke="#c9c6c0" stroke-width="1.25"/><text x="288.0" y="103" text-anchor="middle" font-size="15" font-weight="600" fill="#1a1917">They pose as</text><text x="288.0" y="124" text-anchor="middle" font-size="13" fill="#3d3c3a">someone you trust</text><rect x="204" y="196" width="168" height="64" rx="8" fill="#e8f4ef" stroke="#2d6a4f" stroke-width="2"/><text x="288.0" y="223" text-anchor="middle" font-size="15" font-weight="400" fill="#1a1917">DMARC, and a second</text><text x="288.0" y="244" text-anchor="middle" font-size="13" fill="#3d3c3a">step at sign-in</text><path d="M288 140V196" stroke="#8a8780" stroke-width="1.25" stroke-dasharray="4 4" fill="none"/><path d="M372 108.0H386" stroke="#8a8780" stroke-width="1.25" fill="none" marker-end="url(#arf)"/><rect x="388" y="76" width="168" height="64" rx="8" fill="#ffffff" stroke="#c9c6c0" stroke-width="1.25"/><text x="472.0" y="103" text-anchor="middle" font-size="15" font-weight="600" fill="#1a1917">A request arrives</text><text x="472.0" y="124" text-anchor="middle" font-size="13" fill="#3d3c3a">email, call or text</text><rect x="388" y="196" width="168" height="64" rx="8" fill="#e8f4ef" stroke="#2d6a4f" stroke-width="2"/><text x="472.0" y="223" text-anchor="middle" font-size="15" font-weight="400" fill="#1a1917">Call back on a number</text><text x="472.0" y="244" text-anchor="middle" font-size="13" fill="#3d3c3a">you already had</text><path d="M472 140V196" stroke="#8a8780" stroke-width="1.25" stroke-dasharray="4 4" fill="none"/><path d="M556 108.0H570" stroke="#8a8780" stroke-width="1.25" fill="none" marker-end="url(#arf)"/><rect x="572" y="76" width="168" height="64" rx="8" fill="#ffffff" stroke="#c9c6c0" stroke-width="1.25"/><text x="656.0" y="103" text-anchor="middle" font-size="15" font-weight="600" fill="#1a1917">Money is paid</text><text x="656.0" y="124" text-anchor="middle" font-size="13" fill="#3d3c3a">to the wrong account</text><rect x="572" y="196" width="168" height="64" rx="8" fill="#e8f4ef" stroke="#2d6a4f" stroke-width="2"/><text x="656.0" y="223" text-anchor="middle" font-size="15" font-weight="400" fill="#1a1917">A second approver</text><text x="656.0" y="244" text-anchor="middle" font-size="13" fill="#3d3c3a">and the bank name check</text><path d="M656 140V196" stroke="#8a8780" stroke-width="1.25" stroke-dasharray="4 4" fill="none"/></svg></div><figcaption>How payment fraud happens, and the control that breaks each step.</figcaption></figure>
<p>These are the controls that stop most of it:</p>
<ul>
<li><strong>Call back before you pay a new account.</strong> Any new payee or change of bank details is confirmed by phone, on a number you already had. Never use a number from the email or the invoice.</li>
<li><strong>Two people for new payees and large payments.</strong> One person sets them up and a second person approves. Someone under pressure can be fooled. Two people rarely are.</li>
<li><strong>Never ignore the bank&rsquo;s name check.</strong> Since October 2025, Irish and EU banks must check that the name on the receiving account matches the payee before a euro transfer goes, free of charge. A &ldquo;no match&rdquo; or &ldquo;close match&rdquo; warning is a reason to stop and call. If your bank lets you switch it off for bulk payment files, don&rsquo;t.</li>
<li><strong>Limit who can change bank details,</strong> and log every change.</li>
<li><strong>Make it safe to question the boss.</strong> Fake &ldquo;urgent and confidential&rdquo; requests rely on staff being afraid to check. Tell your team, in writing, that nobody will ever be criticised for pausing a payment to confirm it.</li>
<li><strong>Close the email doors.</strong> Domain protection (DMARC), so nobody can send email that looks exactly like it comes from you; roughly three in four Irish domains still don&rsquo;t have it switched on fully. A second step at sign-in on every mailbox. And an alert when someone sets up a hidden forwarding rule.</li>
<li><strong>Know who to ring in the first hour.</strong> Your bank&rsquo;s 24-hour fraud line, then the Garda and your insurer. Banks can sometimes recall a payment, but only if they hear quickly.</li>
<li><strong>Set limits and alerts with your bank,</strong> and have them sent to someone other than the person paying.</li>
</ul>
<div class="note"><p><strong>See how your business scores.</strong> Our free <a href="/payment-fraud-check">payment fraud check</a> takes about three minutes: ten questions, half on finance controls and half on email. It also has a free <a href="/payment-fraud-check#card">first-hour fraud card</a> to pin up beside whoever makes payments. For how these frauds unfold step by step, read our <a href="/invoice-fraud">guide to invoice fraud and payment diversion</a>.</p></div>
'''),
        ('when-it-happens', 'When it happens: the regulator, the press and your customers', '''
<p>How you handle the first 72 hours decides most of the reputational damage. Businesses rarely lose customers because they were attacked. They lose them because they went quiet, said too little too late, or were found to have played it down.</p>
<ul>
<li><strong>The regulator.</strong> If personal data is involved and there is a risk to people, the Data Protection Commission in Ireland or the ICO in the UK must normally be told within 72 hours of you becoming aware.</li>
<li><strong>Your customers.</strong> If the risk to them is high, they must be told without undue delay. Tell them what happened, what it means for them, what to do, and what you are doing about it.</li>
<li><strong>The press and your community.</strong> Have one spokesperson and a short holding statement ready before anyone calls. Brief staff, because they will be asked.</li>
<li><strong>Your insurer, bank and the Garda.</strong> Often the first calls, especially where money has moved.</li>
</ul>
<p>The detail, with a holding statement you can adapt, is in <a href="/data-breach-notification">data breach notification: the regulator, your customers and the press</a>. If you think something is wrong right now, go to <a href="/been-hacked-first-24-hours">what to do in the first 24 hours</a>.</p>
'''),
        ('value', 'What good cyber risk management is worth', '''
<p>Owners usually see cyber security as the cost of staying safe. It is also one of the few areas of technology that shows up directly in what the business is worth.</p>
<ul>
<li><strong>It protects earnings.</strong> One diverted payment or a week offline can wipe out a quarter&rsquo;s profit.</li>
<li><strong>It protects the multiple.</strong> Buyers now examine cyber security in due diligence, and a recent breach or weak controls is a reason to lower the offer, hold back part of the price or walk away. Clean, evidenced controls remove that reason.</li>
<li><strong>It protects the brand.</strong> Trust takes years to build and one badly handled incident to lose. That is goodwill, and goodwill is on the balance sheet when you sell.</li>
<li><strong>It keeps doors open.</strong> Insurers, banks and larger customers increasingly ask for evidence before they will cover you, lend to you or buy from you.</li>
</ul>
<p>Our <a href="/value-calculator">exit value calculator</a> shows what a change in profit or risk does to the value of your business.</p>
'''),
        ('start', 'Where to start this month', '''
<ol>
<li><strong>Place your business</strong> on the table in step 2, and agree with your fellow directors which of the three risks would hurt most.</li>
<li><strong>Write down your recovery time and recovery point,</strong> and ask your IT provider when a backup was last actually restored. If nobody knows, the answer is never.</li>
<li><strong>Check you have an immutable copy</strong> of everything, including the data in your cloud software.</li>
<li><strong>Take the <a href="/payment-fraud-check">payment fraud check</a></strong> with whoever runs your finances, and put the call-back rule in writing this week.</li>
<li><strong>Ask what would spot an attack at 2am on a Sunday.</strong> If the answer is nothing, that&rsquo;s your next conversation.</li>
</ol>
<p>Cyber risk is real, but it&rsquo;s manageable. Treat it like any other business risk, do the basics well, and you&rsquo;ll be a harder target than most.</p>
'''),
    ],
    faqs=[
        ('What is cyber risk management?', 'Cyber risk management is the ongoing process of working out what a cyber attack would cost your business, reducing the chance of it happening, and making sure you can recover and keep customer trust when it does. For a smaller business it comes down to five steps: ask what a breach would cost you, decide which kind of business you are, start with backup, build the rest on a proven framework such as NIST, and look after the money.'),
        ('Who is responsible for cyber risk in a small business?', 'The directors. Day-to-day work can be done by an internal IT person or an outsourced partner, but accountability for how the business manages risk stays with the board. One named director should own it and receive a short monthly report.'),
        ('What should a small business do first about cyber security?', 'Make sure you can recover. Backups that cannot be changed or deleted, tested by actually restoring from them, limit how bad any attack can get. Then turn on two-step sign-in everywhere and add a phone call-back check before any change of bank details is paid.'),
        ('What is the NIST Cybersecurity Framework?', 'A free framework from the US National Institute of Standards and Technology, used by businesses of every size worldwide. It organises cyber security into six areas: govern, identify, protect, detect, respond and recover. It lines up with ISO 27001 and the EU&rsquo;s NIS2 rules.'),
        ('How much should a business spend on cyber security?', 'Work it out from the risk rather than a percentage of revenue. Estimate what your most likely incidents would cost and how likely they are, then compare that with the cost of the controls that prevent them. For most smaller businesses, properly managed security costs a small fraction of a single serious incident.'),
        ('Is cyber risk mainly a financial risk or a reputational one?', 'Both, but owners tend to underestimate the reputational side. The direct costs of an incident are often survivable and partly insurable. The loss of customer trust, especially in businesses that hold money or sensitive information, can last far longer and shows up in the value of the business.'),
    ],
    sources=[
        '<a href="https://www.gov.uk/government/statistics/cyber-security-breaches-survey-20252026/cyber-security-breaches-survey-20252026" target="_blank" rel="noopener">UK Government, Cyber Security Breaches Survey 2025/2026</a>',
        '<a href="https://www.nist.gov/cyberframework" target="_blank" rel="noopener">NIST Cybersecurity Framework 2.0</a>',
        '<a href="https://digital-strategy.ec.europa.eu/en/policies/data-act" target="_blank" rel="noopener">European Commission, The Data Act</a>',
        '<a href="https://bpfi.ie/payrightnow/verification-of-payee-vop/" target="_blank" rel="noopener">BPFI, Verification of Payee</a>',
        '<a href="https://dmarcdkim.com/dmarc-adoption/ireland/november-2026" target="_blank" rel="noopener">DMARC adoption in Ireland, November 2026</a>',
        '<a href="https://www.dataprotection.ie/organisations/know-your-obligations/breach-notification" target="_blank" rel="noopener">Data Protection Commission (Ireland), Breach Notification</a>',
        '<a href="https://ico.org.uk/for-organisations/report-a-breach/" target="_blank" rel="noopener">Information Commissioner&rsquo;s Office (UK), Report a breach</a>',
    ],
    related=['payment-fraud-check', 'cyber-risk-calculator', 'downtime-calculator', 'immutable-backups', 'business-continuity-plan', 'cyber-incident-response-plan'],
    cta_h='Want a straight read on your cyber risk?',
    cta_p='Twenty minutes, no jargon, no obligation. You will leave knowing where the business is exposed, what it could cost, and what to fix first.',
    cta_secondary=('Take the payment fraud check', '/payment-fraud-check'),
),

# ==========================================================================
# CALCULATOR
# ==========================================================================
dict(
    kind='article', slug='cyber-risk-calculator',
    title='Cyber Risk Calculator for Business Owners | Dividend IT',
    og_title='Cyber risk calculator for business owners',
    meta='A free cyber risk calculator for business owners: estimate what a cyber attack would cost your business, how likely it is, and what it would do to the value of the business.',
    card_kind='Tool', card_title='Cyber Risk Calculator',
    card_desc='What an attack would cost you, how likely it is, and what it does to business value.',
    trail=[('Insights', '/insights'), ('Managing cyber risk', '/cyber-risk-management'), ('Cyber risk calculator', '/cyber-risk-calculator')],
    eyebrow='Calculator', read=5,
    h1='Cyber risk calculator: <em>what would an attack cost your business?</em>',
    sub='Answer a few questions about your business and the protection you have today. You will get a rough estimate of the cost of your most likely incidents, the chance of each in the next year, and what it would do to the value of the business. Nothing is stored unless you choose to send it.',
    sections=[
        ('calculator', 'Work out your cyber risk', CALC),
        ('reading', 'How to read your result', '''
<p><strong>The cost of your most expensive likely incident</strong> is the number to take to your fellow directors. Compare it with a year&rsquo;s profit. If one incident would take a large slice of it, cyber risk deserves the same attention as any other threat to earnings.</p>
<p><strong>The expected cost per year</strong> is the chance of each incident multiplied by its cost, added together. It is a useful way to compare the risk with the price of reducing it: if properly managed security costs less than the expected loss it removes, it pays for itself before you count the effect on value.</p>
<p><strong>The effect on business value</strong> assumes the incident lands in the year a buyer bases their offer on. Lost profit is multiplied by your valuation multiple. In practice a buyer may also apply a discount for the risk, so this is a floor, not a ceiling.</p>
<p><strong>The first three actions</strong> are your missing controls in the order we would fix them. Recoverable backups come first because they cap the worst case whatever else fails. The full approach is in our <a href="/cyber-risk-management">business owner&rsquo;s guide to managing cyber risk</a>.</p>
'''),
        ('assumptions', 'The assumptions behind the numbers', '''
<p>We would rather show our working than hide it. This is a planning estimate built on published research and our own judgement. It is not a quote, an insurance assessment or an actuarial model.</p>
<div class="tbl-wrap"><table class="cmp">
<tr><th>Scenario</th><th>Starting chance per year, with no controls</th><th>Cost if it happens</th></tr>
<tr><td>Payment diverted by email fraud</td><td>12%. Cut by a call-back rule, two-step sign-in, email protection and training.</td><td>75% of your largest normal payment (most diverted money is never fully recovered), plus investigation costs.</td></tr>
<tr><td>Ransomware or a major outage</td><td>5%. Cut by monitored device protection, patching, two-step sign-in and tight admin rights.</td><td>Days down (2 with tested immutable backups, 10 without) multiplied by lost trading and idle staff, plus specialist recovery.</td></tr>
<tr><td>Data breach and loss of trust</td><td>10%. Cut by two-step sign-in, cloud storage with encryption, tight access, training and monitoring.</td><td>Legal and notification costs scaled to the data you hold, plus the profit on customers who leave. A rehearsed response plan reduces how many leave.</td></tr>
</table></div>
<ul>
<li>Combined, the starting chances give roughly a one-in-four chance of a costly incident a year for a business with none of the controls. That sits sensibly against the UK Government finding that 43% of businesses identify a breach or attack each year and 19% report a negative outcome, most of whom have some controls in place.</li>
<li>Downtime of 10 days without good backups is conservative. Sophos found that only 26% of organisations whose backups were compromised fully recovered within a week.</li>
<li>A working year is taken as 250 trading days and 230 staff days. During an outage we assume 30% of daily revenue is lost outright rather than deferred, and 60% of staff time is unproductive.</li>
<li>Lost customers are 0.5% to 5% of revenue depending on how much your customers rely on trusting you, valued at your margin or 25%, whichever is higher, because a lost customer takes their contribution to overheads with them.</li>
</ul>
<p>If your own experience suggests different figures, the shape of the answer will still hold: the incidents that matter are fraud, downtime and trust, and the controls that matter most are few and well known.</p>
'''),
    ],
    faqs=[
        ('How accurate is this cyber risk calculator?', 'It gives an order of magnitude, not a precise figure. The chances and costs are based on published surveys and our experience of incidents in smaller businesses. Its real value is in showing which incidents would hurt your business most, and which missing controls would make the biggest difference.'),
        ('Do you store the numbers I enter?', 'No. The calculation runs in your browser. Nothing is sent anywhere unless you fill in the form and ask for a read on your result.'),
        ('Why does the calculator put backups first?', 'Because every other control reduces the chance of an attack, while recoverable backups limit how bad it gets once one succeeds. Attackers now routinely target backups, so they need to be immutable and tested by actually restoring from them.'),
        ('What should I do with my result?', 'Share the cost of your most expensive likely incident with your fellow directors, then work through the first three actions. A full cyber risk assessment checks the answers rather than taking them on trust and turns them into a prioritised plan.'),
    ],
    sources=[CSBS26, SOPHOS_BK, HISCOX, AFP],
    related=['cyber-risk-management', 'true-cost', 'cyber-risk-assessment', 'immutable-backups', 'value-calculator', 'invoice-fraud'],
    cta_h='Want someone to check your answers?',
    cta_p='A 20-minute call to go through your result, what the number really means and what to fix first. No jargon, no obligation.',
    cta_secondary=('See a full cyber risk assessment', '/cyber-risk-assessment'),
),

# ==========================================================================
# CLUSTER: immutable backups
# ==========================================================================
dict(
    kind='article', slug='immutable-backups',
    title='Immutable Backups and Test Restores, Explained | Dividend IT',
    og_title='Immutable backups and test restores, explained for business owners',
    meta='Immutable backups explained for business owners: why ransomware targets your backups, what immutable means, and why automated test restores are the proof that matters.',
    card_kind='Guide', card_title='Immutable Backups and Test Restores',
    card_desc='Why attackers go after backups first, and how to make sure yours survive.',
    trail=[('Insights', '/insights'), ('Managing cyber risk', '/cyber-risk-management'), ('Immutable backups', '/immutable-backups')],
    eyebrow='Cyber risk management', read=8,
    h1='Immutable backups and test restores, <em>explained for owners</em>',
    sub='Almost every business has backups. Far fewer have backups that would survive a ransomware attack, and fewer still have proof that they can be restored. This is the first control we put in place, and the one we would fix first in any business.',
    sections=[
        ('answer', 'What is an immutable backup?', '''
<p><strong>An immutable backup is a copy of your data that cannot be changed, encrypted or deleted by anyone for a set period, including someone who has stolen your administrator&rsquo;s password.</strong> Not your IT provider, not a disgruntled employee, not a criminal who has been inside your systems for a fortnight. Until the lock period expires, the copy simply cannot be touched.</p>
<p>That matters because a backup is only useful if it survives the event you need it for. For most businesses today, that event is ransomware.</p>
'''),
        ('why', 'Why criminals go after your backups first', '''
<p>Ransomware only pays if you cannot recover without paying. So before criminals lock your systems, they look for your backups and try to destroy them.</p>
<ul>
<li>In a Sophos study, <strong>94% of organisations hit by ransomware said attackers tried to compromise their backups</strong>.</li>
<li><strong>57% of those attempts succeeded.</strong></li>
<li>Where backups were compromised, the median recovery cost was <strong>$3 million against $375,000</strong> where they survived: eight times higher.</li>
<li>Only <strong>26%</strong> of organisations with compromised backups were fully recovered within a week, against 46% whose backups survived.</li>
</ul>
<p>The usual way in is simple. The backups are managed from the same network, with the same administrator accounts, as everything else. Once a criminal has that account, deleting the backups takes minutes.</p>
'''),
        ('rule', 'The backup rule, in plain English', '''
<p>IT people talk about the &ldquo;3-2-1-1-0&rdquo; rule. Here is what it means for an owner:</p>
<div class="tbl-wrap"><table class="cmp">
<tr><th>The rule</th><th>What it means</th></tr>
<tr><td>3 copies</td><td>Your live data plus two backups.</td></tr>
<tr><td>2 different places</td><td>Not all on the same system or in the same building.</td></tr>
<tr><td>1 off-site</td><td>At least one copy somewhere a fire or flood at your premises cannot reach.</td></tr>
<tr><td>1 immutable</td><td>At least one copy nobody can change or delete during its lock period.</td></tr>
<tr><td>0 errors</td><td>Restores have been tested and worked, with no errors.</td></tr>
</table></div>
<p>The last two are the ones most businesses miss.</p>
'''),
        ('m365', 'Your Microsoft 365 or Google data needs backing up too', '''
<p>A common belief is that email and files in Microsoft 365 or Google Workspace are backed up by Microsoft or Google. They keep the service running. Protecting your data against deletion, a departing employee or a compromised account is your job. Recycle bins and retention settings have time limits, and someone with the right access can empty them.</p>
<p>A separate, immutable backup of your cloud email, files and Teams or Drive data closes that gap. For most smaller businesses this is where the most important data now lives.</p>
'''),
        ('testing', 'Automated test restores: the proof that matters', '''
<p>A backup that has never been restored is a hope, not a plan. Backups fail quietly all the time: a job that stopped running months ago, a system that was added and never included, a copy that is corrupted, or a restore that works but takes four days instead of four hours.</p>
<p>Modern backup systems can now test themselves. On a schedule, they restore files, mailboxes and whole servers into an isolated area, check that they start up and that the data is readable, then report the result. Nobody has to remember to do it.</p>
<p>Ask for three things:</p>
<ol>
<li><strong>Automated restore testing</strong> at least monthly for key systems, with a pass or fail report.</li>
<li><strong>A full recovery rehearsal</strong> at least once a year, timed, so you know how long getting back to work actually takes.</li>
<li><strong>The date of the last successful test</strong> in your monthly report. If it is older than 90 days, ask why.</li>
</ol>
'''),
        ('targets', 'Recovery targets, decided by the business', '''
<p>Two questions decide how your backups should be designed. They are business questions, so the owner should answer them, not the IT team.</p>
<ul>
<li><strong>How much work can we afford to lose?</strong> If the answer is &ldquo;a day&rdquo;, nightly backups will do. If it is &ldquo;an hour&rdquo;, you need something more frequent. IT people call this the recovery point objective.</li>
<li><strong>How long can we be down?</strong> If it is &ldquo;a week&rdquo;, restoring from the cloud may be fine. If it is &ldquo;half a day&rdquo;, you need a local copy or a standby system ready to switch on. IT people call this the recovery time objective.</li>
</ul>
<p>Write the answers down for each important system. Then test that the backups actually meet them.</p>
'''),
        ('ask', 'Five questions to ask whoever runs your IT', '''
<ol>
<li>Could someone with our administrator password delete our backups? If not, why not?</li>
<li>Is our Microsoft 365 or Google data backed up separately, and is that backup immutable?</li>
<li>When did we last restore a whole system from backup, and how long did it take?</li>
<li>Which systems are not backed up at all?</li>
<li>If we lost everything tonight, when would we be trading again?</li>
</ol>
<p>Backups are step three of six in our <a href="/cyber-risk-management">business owner&rsquo;s guide to managing cyber risk</a>, and the one we recommend you fix first. To see what weak backups would cost your business, try the <a href="/cyber-risk-calculator">cyber risk calculator</a>. For how we deliver it, see <a href="/backup-dr">backup and disaster recovery</a>.</p>
'''),
    ],
    faqs=[
        ('What is the difference between an immutable backup and a normal backup?', 'A normal backup can be changed or deleted by anyone with the right access, including a criminal using a stolen administrator password. An immutable backup is locked for a set period, so nobody can alter or delete it until that period ends.'),
        ('How often should backups be tested?', 'Key systems should be test-restored automatically at least monthly, with a full timed recovery rehearsal at least once a year. The date of the last successful test should appear in your monthly IT report.'),
        ('Does Microsoft back up Microsoft 365 data?', 'Microsoft keeps the service available, but protecting your data against deletion, ransomware or a departing employee is your responsibility. Recycle bins and retention settings have limits, so a separate backup is needed.'),
        ('Are immutable backups expensive?', 'Usually not. For most smaller businesses immutable cloud backup costs a small amount per user or per server each month, far less than a single day of downtime.'),
    ],
    sources=[SOPHOS_BK, CSBS26, NCSC_UK],
    related=['cyber-risk-management', 'backup-dr', 'cyber-risk-calculator', 'cyber-incident-response-plan', 'been-hacked-first-24-hours', 'true-cost'],
    cta_h='Would your backups survive an attack?',
    cta_p='A 20-minute call to check whether your backups are immutable, tested and good enough to get you trading again.',
    cta_secondary=('See backup and disaster recovery', '/backup-dr'),
),

# ==========================================================================
# CLUSTER: incident response plan
# ==========================================================================
dict(
    kind='article', slug='cyber-incident-response-plan',
    title='Small Business Cyber Incident Response Plan | Dividend IT',
    og_title='A cyber incident response plan for small business',
    meta='How to write a cyber incident response plan for a small business: who leads, who to call, how to contain an attack, and how it fits with disaster recovery and business continuity.',
    card_kind='Guide', card_title='Cyber Incident Response Plan',
    card_desc='Who leads, who to call, and what to do in the first hours of an attack.',
    trail=[('Insights', '/insights'), ('Managing cyber risk', '/cyber-risk-management'), ('Incident response plan', '/cyber-incident-response-plan')],
    eyebrow='Cyber risk management', read=9,
    h1='A cyber incident response plan <em>for small business</em>',
    sub='When an attack happens, the first few hours decide most of the cost. Businesses with a plan make fewer bad decisions under pressure. Only a quarter of UK businesses have one. Here is what it needs to cover, in plain English.',
    sections=[
        ('answer', 'What is a cyber incident response plan?', '''
<p><strong>A cyber incident response plan is a short written document that sets out who does what when the business suffers a cyber attack: who leads, who decides, who to call, how to stop the damage spreading, and what to tell people.</strong> It is written before anything goes wrong, kept somewhere you can reach if your systems are down, and rehearsed at least once a year.</p>
<p>The UK Government&rsquo;s 2025/2026 survey found that only <strong>25% of businesses have a formal incident response plan</strong>, rising to 57% of medium-sized ones. Most smaller businesses would be making it up as they go.</p>
'''),
        ('three-plans', 'Incident response, disaster recovery and business continuity', '''
<p>These three plans get confused. They work together, but each has a different job.</p>
<div class="tbl-wrap"><table class="cmp">
<tr><th>Plan</th><th>Its job</th><th>The question it answers</th></tr>
<tr><td>Incident response plan</td><td>Deal with the attack</td><td>&ldquo;Something is wrong. What do we do right now?&rdquo;</td></tr>
<tr><td>Disaster recovery plan</td><td>Get systems and data back</td><td>&ldquo;How do we restore what we lost, and how long will it take?&rdquo;</td></tr>
<tr><td>Business continuity plan</td><td>Keep trading meanwhile</td><td>&ldquo;How do we take orders, pay people and serve customers while the systems are down?&rdquo;</td></tr>
</table></div>
<p>A small business can keep all three in one document. What matters is that each question has an answer before you need it.</p>
'''),
        ('parts', 'What the plan needs to cover', '''
<h3>1. Roles</h3>
<p>Name an incident lead who runs the response, a decision-maker with authority to spend money and shut systems down (usually a director), and a communications lead who speaks for the business. In a small firm one person may hold two roles. Name a deputy for each.</p>
<h3>2. Contacts that work when email does not</h3>
<p>Mobile numbers for the team, your IT or security partner, your cyber insurer&rsquo;s incident line, your bank&rsquo;s fraud team, your solicitor and your data protection lead. Keep a printed copy and a copy on personal phones. If your email is compromised, you cannot rely on it to co-ordinate.</p>
<h3>3. What counts as an incident</h3>
<p>Give staff simple examples so they report early: a strange login alert, a request to change bank details, files that will not open, a laptop that has been lost, an email they clicked and then regretted. Make reporting easy and blame-free.</p>
<h3>4. The first hour</h3>
<p>Contain, do not destroy. Disconnect affected devices from the network but leave them switched on. Reset compromised passwords from a clean device. Call the bank at once if money has moved. Call your insurer before you hire anyone, because many policies require you to use their responders. Start a written log of what happened and when.</p>
<h3>5. Recovery</h3>
<p>Restore from backups you know are clean, in an agreed order of priority. This is where your <a href="/immutable-backups">immutable backups and test restores</a> pay for themselves.</p>
<h3>6. Communication</h3>
<p>Who must be told and by when: the regulator within 72 hours if personal data is at risk, affected customers if the risk to them is high, plus staff, key suppliers and possibly the press. See <a href="/data-breach-notification">data breach notification: the regulator, your customers and the press</a>.</p>
<h3>7. Review</h3>
<p>Afterwards, write down what went well, what did not, and what changes. Then update the plan.</p>
'''),
        ('rehearse', 'Rehearse it once a year', '''
<p>A plan nobody has practised fails in the first ten minutes. Once a year, gather the people named in it for 90 minutes and walk through a realistic scenario: &ldquo;It is Friday at 4pm and the finance manager says a supplier is chasing a payment we made to them last week.&rdquo; Talk through who does what. You will find gaps: a phone number nobody has, a decision nobody is sure they can make, a system nobody knew was critical.</p>
<p>Insurers and larger customers increasingly ask whether you have tested your plan. A short record of the exercise is good evidence.</p>
'''),
        ('template', 'A one-page plan to start from', '''
<div class="tbl-wrap"><table class="cmp">
<tr><th>Section</th><th>What to write</th></tr>
<tr><td>Incident lead and deputy</td><td>Names and mobile numbers</td></tr>
<tr><td>Decision-maker and deputy</td><td>Names, mobile numbers, spending limit they can approve</td></tr>
<tr><td>Communications lead</td><td>Name and mobile number</td></tr>
<tr><td>External numbers</td><td>IT or security partner, insurer incident line and policy number, bank fraud line, solicitor, data protection lead</td></tr>
<tr><td>How staff report something</td><td>One phone number, one rule: report it now, no blame</td></tr>
<tr><td>First-hour steps</td><td>Disconnect, do not switch off; reset passwords from a clean device; call bank and insurer; start a log</td></tr>
<tr><td>Critical systems and order of recovery</td><td>The systems you cannot trade without, in order</td></tr>
<tr><td>Who must be told</td><td>Regulator (72 hours), customers, staff, suppliers, police</td></tr>
<tr><td>Where this plan is kept</td><td>Printed copy location, and on the phones of everyone above</td></tr>
</table></div>
<p>The plan is part of step six, governance, in our <a href="/cyber-risk-management">business owner&rsquo;s guide to managing cyber risk</a>. If something is happening right now, go straight to <a href="/been-hacked-first-24-hours">what to do in the first 24 hours</a>.</p>
'''),
    ],
    faqs=[
        ('Does a small business need an incident response plan?', 'Yes. It does not need to be long, but it needs to exist before an attack. A one-page plan with named roles, working phone numbers and first-hour steps prevents most of the costly mistakes made under pressure.'),
        ('What is the difference between an incident response plan and a disaster recovery plan?', 'An incident response plan deals with the attack itself: who leads, who to call and how to contain it. A disaster recovery plan gets your systems and data back afterwards. A business continuity plan keeps you trading while that happens.'),
        ('How often should an incident response plan be tested?', 'At least once a year, through a short exercise where the people named in the plan talk through a realistic scenario. Update the plan after every exercise and every real incident.'),
        ('Who should I call first after a cyber attack?', 'If money has moved, your bank, immediately. Otherwise your IT or security partner and your cyber insurer, before you hire anyone else, because many policies require you to use the insurer&rsquo;s own responders.'),
    ],
    sources=[CSBS26, NCSC_UK, NCSC_IE],
    related=['cyber-risk-management', 'been-hacked-first-24-hours', 'data-breach-notification', 'immutable-backups', 'governance-cyber', 'cyber-insurance'],
    cta_h='Want help writing your plan?',
    cta_p='A 20-minute call to talk through what your incident response plan needs and who should be in it. No jargon, no obligation.',
    cta_secondary=('See cyber security governance', '/governance-cyber'),
),

# ==========================================================================
# CLUSTER: breach notification and communication
# ==========================================================================
dict(
    kind='article', slug='data-breach-notification',
    title='Data Breach Notification in Ireland and the UK | Dividend IT',
    og_title='Data breach notification: the regulator, your customers and the press',
    meta='What to do about data breach notification in Ireland and the UK: when to tell the DPC or ICO, what to tell customers, how to handle the press, and how to protect your reputation.',
    card_kind='Guide', card_title='Data Breach Notification',
    card_desc='The regulator, your customers and the press: who to tell, when and what to say.',
    trail=[('Insights', '/insights'), ('Managing cyber risk', '/cyber-risk-management'), ('Data breach notification', '/data-breach-notification')],
    eyebrow='Cyber risk management', read=9,
    h1='Data breach notification: <em>the regulator, your customers and the press</em>',
    sub='Businesses rarely lose customers because they were attacked. They lose them because of how they handled it. Here is who you must tell, by when, and how to say it in a way that protects the trust you have built.',
    sections=[
        ('answer', 'The short answer', '''
<p><strong>If a breach involves personal data and poses a risk to people, you must normally tell the data protection regulator within 72 hours of becoming aware of it: the Data Protection Commission (DPC) in Ireland, or the Information Commissioner&rsquo;s Office (ICO) in the UK. If the risk to individuals is high, you must also tell them without undue delay.</strong> You must keep an internal record of every breach, even the ones you decide not to report.</p>
<p>This guide is practical, not legal advice. For anything serious, take advice from a solicitor who handles data protection, and check what your cyber insurance policy requires before you act.</p>
'''),
        ('regulator', 'The regulator: what the law expects', '''
<div class="tbl-wrap"><table class="cmp">
<tr><th></th><th>Ireland</th><th>United Kingdom</th></tr>
<tr><td>Regulator</td><td>Data Protection Commission</td><td>Information Commissioner&rsquo;s Office</td></tr>
<tr><td>When to notify</td><td>Where the breach presents a risk to the people affected</td><td>Where the breach is likely to result in a risk to people&rsquo;s rights and freedoms</td></tr>
<tr><td>Deadline</td><td>Within 72 hours of becoming aware</td><td>Within 72 hours of becoming aware</td></tr>
<tr><td>Tell the individuals</td><td>If the risk to them is high, without undue delay</td><td>If the risk to them is high, without undue delay</td></tr>
<tr><td>Record-keeping</td><td>Record every breach, including why you did not report one</td><td>Record every breach, including why you did not report one</td></tr>
</table></div>
<p>Three points that catch owners out:</p>
<ul>
<li><strong>The clock starts when you become aware,</strong> not when the investigation finishes. You can notify with what you know and update the regulator later.</li>
<li><strong>A breach is not only a hack.</strong> An email sent to the wrong person, a lost unencrypted laptop or a former employee who kept access can all count.</li>
<li><strong>If you are in a NIS2 sector,</strong> such as energy, transport, health, digital services, manufacturing of certain products or food distribution, there are extra reporting duties: an early warning to the national authority within 24 hours of a significant incident, a fuller notification within 72 hours and a final report within a month.</li>
</ul>
'''),
        ('others', 'The other calls to make', '''
<ul>
<li><strong>Your bank,</strong> immediately, if any money has moved. Speed is the biggest factor in getting it back.</li>
<li><strong>Your cyber insurer,</strong> before you appoint anyone. Many policies require you to use their incident responders and lawyers.</li>
<li><strong>The police.</strong> In Ireland, your local Garda station, which can involve the Garda National Cyber Crime Bureau. In the UK, Report Fraud, the service that replaced Action Fraud.</li>
<li><strong>The National Cyber Security Centre,</strong> in Ireland or the UK, which can offer guidance and in some cases direct help.</li>
<li><strong>Key suppliers and partners,</strong> especially if criminals may use your systems or email to target them next.</li>
</ul>
'''),
        ('customers', 'Telling your customers', '''
<p>This is where reputations are won or lost. Customers forgive a business that was attacked and handled it well. They do not forgive one that was slow, vague or found to have played it down.</p>
<p>A good customer notice answers four questions, in this order:</p>
<ol>
<li><strong>What happened?</strong> In plain words, without jargon or minimising.</li>
<li><strong>What does it mean for you?</strong> Which of their information was involved, and which was not.</li>
<li><strong>What should you do?</strong> Specific steps: be wary of emails asking for payment, check bank details by phone, change a password.</li>
<li><strong>What are we doing about it?</strong> What you have done already and what you will do next, with a named contact.</li>
</ol>
<p>Phone your most important customers before they read it anywhere else. A call from the owner does more for trust than any letter.</p>
'''),
        ('press', 'The press, social media and your community', '''
<p>Most small business breaches never make the news. Some do, especially in a small town, a tight-knit industry or where customer data is sensitive. Be ready anyway.</p>
<ul>
<li><strong>One spokesperson.</strong> Everyone else, including staff, refers questions to them.</li>
<li><strong>A holding statement ready before anyone calls.</strong> Short, factual and calm.</li>
<li><strong>Brief your staff</strong> on what has happened and what to say, because customers and friends will ask them.</li>
<li><strong>Do not speculate</strong> on who did it or how much was taken until you know.</li>
<li><strong>Keep the regulator, customers and public statements consistent.</strong> Contradictions do more harm than the breach.</li>
</ul>
<div class="note"><p><strong>A holding statement you can adapt:</strong> &ldquo;On [date] we identified a cyber security incident affecting some of our systems. We acted immediately to contain it and are working with specialist advisers. We have informed the relevant authorities. Protecting our customers&rsquo; information is our priority, and we are contacting anyone affected directly. We will share more when we can.&rdquo;</p></div>
'''),
        ('reputation', 'Why handling it well is worth so much', '''
<p>The direct cost of a breach is often survivable and partly insurable. The loss of trust is neither. Hiscox found that 26% of businesses that suffered an attack faced negative publicity and 29% lost business opportunities or partnerships. In businesses that hold clients&rsquo; money or sensitive information, a badly handled breach can affect revenue for years and shows up in what a buyer will pay.</p>
<p>The businesses that come through best share three habits: they had a plan, they told people quickly and honestly, and they could show what they had done to stop it happening again.</p>
<p>Communication is the last part of a <a href="/cyber-incident-response-plan">cyber incident response plan</a>, and part of step six in our <a href="/cyber-risk-management">business owner&rsquo;s guide to managing cyber risk</a>. To see what lost trust could cost your business, try the <a href="/cyber-risk-calculator">cyber risk calculator</a>.</p>
'''),
    ],
    faqs=[
        ('How long do I have to report a data breach in Ireland?', 'Where a personal data breach presents a risk to the people affected, the Data Protection Commission must be notified within 72 hours of you becoming aware of it. You can submit what you know and update the notification later.'),
        ('Do I have to report every data breach to the ICO?', 'No. You must report a personal data breach to the ICO within 72 hours if it is likely to result in a risk to people&rsquo;s rights and freedoms. You must keep an internal record of every breach, including the reasons for not reporting one.'),
        ('Do I have to tell customers about a data breach?', 'You must tell affected individuals without undue delay where the breach is likely to result in a high risk to them. Even where it is not legally required, telling key customers early and honestly usually protects the relationship.'),
        ('Is a lost laptop a data breach?', 'It can be. If the laptop held personal data and was not encrypted, it is likely to be a reportable breach. If it was encrypted and the data was also held securely in the cloud, the risk is usually low, but it should still be recorded.'),
    ],
    sources=[DPC, ICO, NIS2, REPORTFRAUD, NCSC_IE, HISCOX],
    related=['cyber-risk-management', 'cyber-incident-response-plan', 'been-hacked-first-24-hours', 'lost-or-stolen-laptop', 'governance-cyber', 'cyber-insurance'],
    cta_h='Want a plan in place before you need it?',
    cta_p='A 20-minute call to talk through how your business would handle a breach, and what to put in place now. No jargon, no obligation.',
    cta_secondary=('Read: been hacked? The first 24 hours', '/been-hacked-first-24-hours'),
),

# ==========================================================================
# CLUSTER: lost or stolen laptop
# ==========================================================================
dict(
    kind='article', slug='lost-or-stolen-laptop',
    title='Lost or Stolen Work Laptop: What to Do | Dividend IT',
    og_title='Lost or stolen work laptop: what it means for your business',
    meta='A lost or stolen work laptop can be a hardware bill or a reportable data breach. What to do in the first hour, and the controls that keep company data off the device.',
    card_kind='Guide', card_title='Lost or Stolen Work Laptop',
    card_desc='What to do in the first hour, and how to make it a hardware bill, not a breach.',
    trail=[('Insights', '/insights'), ('Managing cyber risk', '/cyber-risk-management'), ('Lost or stolen laptop', '/lost-or-stolen-laptop')],
    eyebrow='Cyber risk management', read=7,
    h1='Lost or stolen work laptop: <em>a hardware bill, or a data breach?</em>',
    sub='Laptops get left in taxis and lifted from cars every day. Whether that costs you the price of a new laptop or turns into a reportable data breach depends almost entirely on decisions made months before: encryption, where files are saved, and whether the device can be wiped remotely.',
    sections=[
        ('answer', 'The short answer', '''
<p><strong>If a work laptop is lost or stolen, report it at once so it can be locked and wiped remotely, and reset the user&rsquo;s passwords.</strong> If it was encrypted, centrally managed and kept files in company cloud storage, you have lost some hardware. If not, you may have a data breach to report within 72 hours.</p>
'''),
        ('first-hour', 'What to do in the first hour', '''
<ol>
<li><strong>Report it.</strong> The user tells IT immediately, not after the weekend. Make it clear there is no blame for reporting quickly.</li>
<li><strong>Lock and wipe it remotely.</strong> A centrally managed laptop can be locked and erased the next time it connects to the internet.</li>
<li><strong>Reset passwords and sign-ins.</strong> Sign the user out of email and cloud services everywhere, and reset their password from another device.</li>
<li><strong>Work out what was on it.</strong> Was it encrypted? Were there files saved only on the laptop? Did it hold customer or staff personal data?</li>
<li><strong>Record it.</strong> Every lost device goes in your breach record, even if you decide it is not reportable.</li>
<li><strong>Report a theft to the police,</strong> and if unencrypted personal data was on it, take advice on notifying the regulator. See <a href="/data-breach-notification">data breach notification</a>.</li>
</ol>
'''),
        ('controls', 'Four controls that turn a breach into a hardware bill', '''
<h3>1. Encryption on every laptop</h3>
<p>Encryption scrambles everything on the disk, so without the user&rsquo;s sign-in it is unreadable. It is built into Windows and macOS and costs nothing extra. The question is whether it is switched on for every device, and whether someone can prove it.</p>
<h3>2. Company files in the cloud, not on the laptop</h3>
<p>Staff save to the desktop and documents folder because it is easy. Folder redirection quietly moves those folders into secure company cloud storage, so files are synced, backed up and controlled centrally. If the laptop disappears, nothing is lost and the files can be cut off from it.</p>
<h3>3. Central management and automatic security policy</h3>
<p>Every laptop is enrolled in a management system from the day it arrives. Security settings, protection software and updates are applied automatically, and it can be located, locked or wiped remotely. A new laptop comes out of the box and secures itself as soon as the user signs in.</p>
<h3>4. Two-step sign-in</h3>
<p>Even if someone gets past the laptop, they still cannot get into email or company systems without the user&rsquo;s second factor. See <a href="/iam">identity and access management</a>.</p>
'''),
        ('leavers', 'The same controls protect you when people leave', '''
<p>The controls that protect a lost laptop also protect the business when an employee leaves. If company data lives in company cloud storage and the laptop is centrally managed, cutting off access on someone&rsquo;s last day takes minutes and nothing walks out of the door on a personal device.</p>
'''),
        ('value', 'Why this matters more than the laptop', '''
<p>A replacement laptop costs around a thousand. A reportable breach costs legal advice, notifying customers, time with the regulator and, in businesses that are trusted with sensitive information, customer confidence. The controls that make the difference are mostly already in the software you pay for; they just need to be switched on and checked.</p>
<p>These controls are part of step four, protection, in our <a href="/cyber-risk-management">business owner&rsquo;s guide to managing cyber risk</a>. See also <a href="/endpoint-security">endpoint security</a>, and try the <a href="/cyber-risk-calculator">cyber risk calculator</a> to see what a breach would cost your business.</p>
'''),
    ],
    faqs=[
        ('What should I do if a work laptop is stolen?', 'Report it to IT straight away so it can be locked and wiped remotely, reset the user&rsquo;s passwords and sign them out everywhere, check whether any unencrypted personal data was on it, record the incident and report the theft to the police.'),
        ('Is a stolen encrypted laptop a data breach?', 'If the laptop was fully encrypted and the key or password was not compromised, the risk to individuals is usually low and it is often not reportable. It should still be recorded in your breach log, with the reasoning.'),
        ('Can a lost laptop be wiped remotely?', 'Yes, if it was enrolled in a central device management system before it was lost. The wipe happens the next time the laptop connects to the internet.'),
        ('How do I stop staff saving files on their laptops?', 'Redirect the desktop and documents folders to company cloud storage, so files saved there are automatically stored, synced and backed up centrally. Staff keep working the same way, but nothing important lives only on the device.'),
    ],
    sources=[DPC, ICO, NCSC_UK],
    related=['cyber-risk-management', 'data-breach-notification', 'endpoint-security', 'iam', 'cyber-risk-calculator', 'signs-your-business-has-been-hacked'],
    cta_h='Would a lost laptop be a breach for you?',
    cta_p='A 20-minute call to check whether your laptops are encrypted, managed and keeping company data where it belongs.',
    cta_secondary=('See endpoint security', '/endpoint-security'),
),
]
