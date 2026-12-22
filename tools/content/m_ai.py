"""AI cluster: the AI automation savings calculator.

Sits beside /ai-for-business (the service) and /ai-process-review (the
owner guide). It turns the process-first argument into a number an owner can
take away and that outbound can use as a hook: hours saved, what they cost,
and what the profit is worth at sale.

The multiple default (5.3x) is the same Dealsuite UK & Ireland H1 2025 average
used across the owner-value pages.
"""

STYLE = r'''
<style>
.dtc{background:var(--off-white);border:1px solid var(--border);border-radius:12px;padding:1.6rem;margin:1.5rem 0 2rem}
.dtc-grid{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:1rem 1.2rem}
@media(max-width:600px){.dtc-grid{grid-template-columns:1fr}}
.dtc label{display:block;font-size:.88rem;font-weight:600;color:var(--text-dark);margin-bottom:.3rem}
.dtc small{display:block;font-size:.8rem;color:var(--text-muted);margin-top:.25rem;line-height:1.4}
.dtc input,.dtc select{width:100%;padding:.6rem .7rem;border:1px solid var(--mid-grey);border-radius:6px;font:inherit;font-size:.95rem;background:#fff;color:var(--text-dark)}
.dtc .full{grid-column:1/-1}
.dtc-out{background:var(--text-dark);color:#fff;border-radius:12px;padding:1.6rem;margin:1.5rem 0}
.dtc-out h3{color:#fff;margin:0 0 1rem;font-family:var(--font-display);font-weight:400;font-size:1.45rem}
.dtc-kpis{display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:1rem;margin-bottom:1rem}
.dtc-kpi{background:rgba(255,255,255,.07);border-radius:8px;padding:.9rem 1rem}
.dtc-kpi b{display:block;font-family:var(--font-display);font-weight:400;font-size:1.65rem;line-height:1.15;color:#fff}
.dtc-kpi span{font-size:.8rem;color:rgba(255,255,255,.72);line-height:1.35;display:block;margin-top:.3rem}
.dtc-out p{color:rgba(255,255,255,.85);font-size:.92rem;margin:.6rem 0 0;max-width:none}
.dtc-out a{color:#b7dac9}
.dtc-cta{display:flex;flex-wrap:wrap;gap:.6rem 1rem;margin-top:1.2rem}
@media(max-width:600px){.dtc{padding:1.1rem}}
</style>
'''

CALC = STYLE + r"""
<form class="dtc" id="aic" onsubmit="return false" aria-label="AI automation calculator">
  <div class="dtc-grid">
    <div><label for="aic-cur">Currency</label>
      <select id="aic-cur"><option value="EUR">Euro (&euro;)</option><option value="GBP">Sterling (&pound;)</option></select></div>
    <div><label for="aic-rev">Annual revenue</label>
      <input type="number" id="aic-rev" min="0" step="100000" value="5000000"></div>
    <div><label for="aic-staff">Number of staff</label>
      <input type="number" id="aic-staff" min="1" step="1" value="40"></div>
    <div><label for="aic-pay">Average cost per employee per year</label>
      <input type="number" id="aic-pay" min="0" step="1000" value="50000">
      <small>Salary plus employer costs.</small></div>
    <div><label for="aic-routine">Share of your team&rsquo;s time on routine work (%)</label>
      <input type="number" id="aic-routine" min="0" max="100" step="5" value="25">
      <small>Data entry, invoicing, chasing, scheduling, reporting, inbox.</small></div>
    <div><label for="aic-share">How much of that AI takes on</label>
      <select id="aic-share">
        <option value="0.3">Cautious: 30%</option>
        <option value="0.5" selected>Typical: 50%</option>
        <option value="0.7">Ambitious: 70%</option>
      </select>
      <small>Typical assumes each process is simplified first.</small></div>
    <div class="full"><label for="aic-use">What you do with the time you get back</label>
      <select id="aic-use">
        <option value="0">Save cost: don&rsquo;t replace leavers</option>
        <option value="0.5" selected>Both: save some, grow with the rest</option>
        <option value="1">Grow: more work with the same team</option>
      </select></div>
  </div>
</form>
<div class="dtc-out" id="aic-out" aria-live="polite"></div>
<script>
(function(){
  function num(id){ var v = parseFloat(document.getElementById(id).value); return isFinite(v) && v > 0 ? v : 0; }
  function money(v, cur){
    var s = cur === 'GBP' ? '£' : '€';
    if (v >= 1e6) return s + (v / 1e6).toFixed(v >= 1e7 ? 0 : 1) + 'm';
    if (v >= 1e4) return s + Math.round(v / 1e3) + 'k';
    return s + (Math.round(v / 10) * 10).toLocaleString('en-IE');
  }
  function calc(){
    var cur = document.getElementById('aic-cur').value, rev = num('aic-rev'), staff = Math.max(1, num('aic-staff')),
        pay = num('aic-pay'), routine = Math.min(100, num('aic-routine')) / 100,
        share = +document.getElementById('aic-share').value, grow = +document.getElementById('aic-use').value;
    /* People's worth of time freed, and how it is used. Growth assumes freed people
       earn the business's current revenue per employee. */
    var freed = staff * routine * share, hours = freed * 37.5,
        saved = freed * (1 - grow) * pay, extra = freed * grow * (rev / staff),
        rpeNow = rev / staff, rpeAfter = (rev + extra) / Math.max(1, staff - freed * (1 - grow)),
        valueSaved = saved * 5.3;
    document.getElementById('aic-out').innerHTML = '<h3>What process-first AI could do for you</h3><div class="dtc-kpis">'
      + '<div class="dtc-kpi"><b>' + Math.round(hours) + ' hrs</b><span>Freed every week: ' + freed.toFixed(1) + ' people&rsquo;s worth of time</span></div>'
      + '<div class="dtc-kpi"><b>' + money(rpeAfter, cur) + '</b><span>Revenue per employee, up from ' + money(rpeNow, cur) + ' today</span></div>'
      + '<div class="dtc-kpi"><b>' + money(saved, cur) + '</b><span>Cost saved each year</span></div>'
      + '<div class="dtc-kpi"><b>' + money(extra, cur) + '</b><span>Extra revenue the same team could handle each year</span></div>'
      + '</div>'
      + '<p>Revenue per employee is the number Michael Dell watches: he says Dell went from about $700,000 to over $2 million in roughly three years by redesigning processes, not by handing out licences.'
      + (saved ? ' At a 5.3 times multiple, the yearly saving alone is worth about <strong style="color:#fff">' + money(valueSaved, cur) + '</strong> when you sell.' : '') + '</p>'
      + '<p>Simplify each process before you automate it, or the old steps just run faster. Our guide to <a href="/ai-process-review">fixing the process, not the tool</a> shows how.</p>'
      + '<div class="dtc-cta"><a class="btn green" href="https://calendly.com/dividendit/an-honest-read-on-your-it" target="_blank" rel="noopener" onclick="trackEvent(\'book_call_click\',{location:\'ai-calculator-result\'})">Find your first three processes: 20 minutes, free</a>'
      + '<a class="btn" href="/ai-for-business">How we do it</a></div>';
  }
  /* Prefill from another calculator's link, e.g. ?cur=EUR&rev=5000000&staff=40&pay=55000 */
  var qs = new URLSearchParams(location.search);
  ['rev', 'staff', 'pay'].forEach(function(k){ var v = parseFloat(qs.get(k)); if (isFinite(v) && v > 0) document.getElementById('aic-' + k).value = v; });
  if (qs.get('cur') === 'GBP' || qs.get('cur') === 'EUR') document.getElementById('aic-cur').value = qs.get('cur');
  var f = document.getElementById('aic'), used = false;
  f.addEventListener('input', calc); f.addEventListener('change', calc);
  function track(){ if (!used && typeof trackEvent === 'function') { used = true; trackEvent('calculator_used', {calculator: 'ai-automation'}); } }
  f.addEventListener('input', track); f.addEventListener('change', track);
  calc();
})();
</script>
"""

PAGES = [
dict(
    kind='article', slug='ai-automation-calculator',
    title='AI Automation Calculator: Savings and Growth | Dividend IT',
    og_title='AI automation calculator: hours back, cost saved and revenue per employee',
    meta='A free AI automation calculator for business owners: the hours your team gets back, the cost saved, the extra work it can take on, and your revenue per employee.',
    card_kind='Tool', card_title='AI Automation Calculator',
    card_desc='Hours back, cost saved and revenue per employee, from AI.',
    trail=[('Insights', '/insights'), ('AI for business', '/ai-for-business'), ('AI automation calculator', '/ai-automation-calculator')],
    eyebrow='Calculator', read=3, mid_cta=False,
    extra_schema=[{
        '@context': 'https://schema.org', '@type': 'WebApplication',
        'name': 'AI Automation Calculator',
        'url': 'https://dividendit.com/ai-automation-calculator',
        'applicationCategory': 'BusinessApplication', 'operatingSystem': 'Any',
        'offers': {'@type': 'Offer', 'price': '0', 'priceCurrency': 'EUR'},
        'provider': {'@id': 'https://dividendit.com/#org'},
    }],
    h1='AI automation calculator: <em>how many hours could your team get back?</em>',
    sub='Enter a few numbers about your business and see how much time AI could give your team back, what that saves, how much more work the same team could handle, and what it does to revenue per employee. It runs in your browser and nothing is sent anywhere.',
    sections=[
        ('calculator', 'Work out what AI could give back', CALC),
        ('framework', 'Which processes to automate first', """
<p>Not every process is worth automating, and some should be removed rather than automated. Score each candidate from one to three on five questions, and start with the highest totals.</p>
<table class="cmp"><caption class="sr-only">Five questions for choosing which processes to automate with AI first</caption>
<thead><tr><th scope="col">Question</th><th scope="col">Scores high when</th></tr></thead>
<tbody>
<tr><td>Volume: how often does it happen?</td><td>Daily or many times a week</td></tr>
<tr><td>Repetition: is it the same each time?</td><td>The steps rarely change and could be written down</td></tr>
<tr><td>Judgement: who decides?</td><td>AI can draft or sort, and a person approves the exceptions</td></tr>
<tr><td>Data: is the information in one place?</td><td>It already sits in your systems, not in heads or paper</td></tr>
<tr><td>Risk: what if it goes wrong?</td><td>A mistake is caught before it pays, sends or deletes anything</td></tr>
</tbody></table>
<p>Before you automate a high scorer, ask one more question: if you were starting the business today, would you design the process this way? If not, simplify it first. Our guide to <a href="/ai-process-review">fixing the process, not the tool</a> walks through the review step by step.</p>
"""),
        ('how', 'How the calculator works', """
<p><strong>Time freed.</strong> Your headcount times the share of time spent on routine work, times the share AI takes on. That gives the number of people&rsquo;s worth of time freed, shown in hours at 37.5 hours a week.</p>
<p><strong>Save or grow.</strong> Freed time you use to save cost is valued at your average cost per employee. Freed time you use to grow is valued at your current revenue per employee, on the basis that the same team takes on more work.</p>
<p><strong>Revenue per employee.</strong> Revenue divided by headcount, before and after. It is the simplest test of whether AI is changing how the business works, and the number Michael Dell uses to track it.</p>
<p>It leaves out the cost of tools and set-up, and gains that are hard to price, such as fewer errors and faster replies. Treat the result as a guide, not a forecast.</p>
"""),
        ('next', 'What to do with your number', """
<p>Pick the process with the highest score in the table above and map how that work actually happens. Remove the steps that no longer earn their keep, then decide what AI takes on.</p>
<p>Before you connect AI to your systems, tidy who can see which files and make sure every account uses multi-factor sign-in. An AI assistant on a stolen account makes an attacker faster too. Our <a href="/ai-for-business">AI for business</a> service covers the review, the automation and the secure set-up.</p>
"""),
    ],
    faqs=[
        ('How much time can AI save a small business?', 'It depends on how much routine work the team does and how well each process is simplified first. In this calculator, a 40-person business that spends a quarter of its time on routine work frees about five people&rsquo;s worth of time at the typical setting, around 190 hours a week.'),
        ('What is a good revenue per employee?', 'It varies by sector, so compare yourself with your own past rather than with other businesses. The direction matters most: rising revenue per employee means the same team is producing more.'),
        ('Which tasks should a small business automate with AI first?', 'High-volume, repetitive work that customers never see: invoicing and credit control, order entry, scheduling and inbox triage, reporting, and the research and follow-up side of prospecting.'),
        ('Does saving time with AI increase profit?', 'Only if the freed time is used. Profit rises when you avoid a hire, take on more work with the same team or move people to work that earns. Time that drifts into the rest of the day does not show in the accounts.'),
        ('Do you store the numbers I enter?', 'No. The calculation runs in your browser and nothing is sent anywhere.'),
    ],
    sources=['<a href="https://www.dealsuite.com/en/blogs/european-monitor-september-2025" target="_blank" rel="noopener">Dealsuite European M&amp;A Monitor, September 2025</a>, Edition 6: UK and Ireland average EBITDA multiple, H1 2025.'],
    related=['ai-for-business', 'ai-process-review', 'downtime-calculator', 'cyber-risk-calculator', 'business-valuation-calculator-ireland', 'cost-calculator'],
    cta_h='Which three processes would give you the most time back?',
    cta_p='Twenty minutes on where your team loses the most hours, what AI can safely take on first, and how we would measure it. No obligation.',
),
]
