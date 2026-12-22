"""Payment Fraud Check: a 10-question scorecard (hero asset for the Around Finance collaboration).

Tool:   /payment-fraud-check   (target: payment fraud check, invoice fraud Ireland, business email compromise check)
Pain-led: how easy would it be to steal a payment from your business? Half finance controls, half technical.
The result shows free on screen; the full action plan (printable, save as PDF) is unlocked with name and email.
"""

QUESTIONS = [
    # (id, side, weight, question, why it matters, the fix)
    ('callback', 'Finance', 15,
     'When a supplier asks to change their bank details, do you always phone them on a number you already had, before paying?',
     'This one control stops most invoice fraud. The fraudster controls the email, so any number in it is theirs.',
     'Make call-back verification a written rule: every new payee or changed bank detail is confirmed by phone on a number from your own records. No exceptions, whoever asks.'),
    ('mfa', 'Technology', 15,
     'Does every mailbox, including yours and finance&rsquo;s, need a code or app approval to sign in, not just a password?',
     'Almost every payment fraud starts with a stolen email password. A second step means a stolen password alone gets nobody in.',
     'Turn on multi-factor sign-in for every mailbox, starting with the owner, directors and anyone who touches payments.'),
    ('dual', 'Finance', 12,
     'Does a second person have to approve new payees, changed bank details and payments over a set amount?',
     'One person under pressure can be fooled. Two people checking separately rarely are.',
     'Set a dual-approval threshold in your banking platform, and require a second person for every new payee or changed bank detail.'),
    ('firsthour', 'Finance', 12,
     'If money went to a fraudster this afternoon, does your team know exactly who to ring in the first hour?',
     'Banks can sometimes recall a payment, but only if they hear within hours. Most businesses lose the first day working out what to do.',
     'Write a one-page first-hour card: your bank&rsquo;s 24-hour fraud line, the Garda, your insurer and your IT provider, with mobile numbers. Pin it where finance can see it.'),
    ('ceo', 'Finance', 10,
     'Do staff know they must stop and check an &ldquo;urgent, confidential&rdquo; payment request from the boss, and that they will never be blamed for doing so?',
     'Fraudsters pose as the owner, often when they know you are travelling. Staff pay because questioning the boss feels risky.',
     'Tell the team in writing that you will never ask for an urgent payment by email alone, and thank the first person who checks with you.'),
    ('training', 'People', 8,
     'Has your finance team seen real examples of fake invoices and bank-change emails in the last 12 months?',
     'Today&rsquo;s fake invoices are genuine invoices with one detail changed. People only spot them once they have seen how good they look.',
     'Run a 30-minute session with real examples, then repeat it every year and whenever a new person joins finance.'),
    ('dmarc', 'Technology', 8,
     'Is your email domain protected so criminals cannot send emails that look exactly like they come from you?',
     'Without this protection, anyone can send email from your exact address to your customers and ask them to pay a new account. Roughly three in four Irish domains still lack it in full.',
     'Ask your IT provider to set SPF, DKIM and DMARC on your domain, with DMARC set to quarantine or reject.'),
    ('supplierlock', 'Finance', 8,
     'Can only one or two named people change supplier bank details in your accounts and banking systems?',
     'The more people who can change a bank detail, the more people a fraudster can fool.',
     'Limit who can edit supplier bank details to one or two named people, and log every change.'),
    ('rules', 'Technology', 7,
     'Would you be alerted if someone set up a hidden forwarding rule in one of your mailboxes?',
     'Attackers who get into a mailbox add rules that hide the real supplier&rsquo;s replies, so nobody notices for weeks.',
     'Have alerts set up for new forwarding and inbox rules, and make sure someone actually reads and acts on them.'),
    ('banklimits', 'Finance', 5,
     'Have you set payment limits and alerts with your bank, so large or unusual payments get flagged?',
     'Limits and alerts give you one last chance to stop a payment before it leaves.',
     'Ask your bank to set daily limits and alerts for new payees and large payments, sent to someone other than the person paying.'),
]

assert sum(q[2] for q in QUESTIONS) == 100


def _questions_html():
    out = []
    for n, (qid, side, weight, q, why, fix) in enumerate(QUESTIONS, 1):
        out.append(f'''
  <fieldset class="pfc-q" data-q="{qid}" data-w="{weight}">
    <legend><span class="pfc-n">{n}</span><span class="pfc-side">{side}</span>{q}</legend>
    <div class="pfc-opts" role="radiogroup">
      <label><input type="radio" name="{qid}" value="yes"><span>Yes</span></label>
      <label><input type="radio" name="{qid}" value="unsure"><span>Not sure</span></label>
      <label><input type="radio" name="{qid}" value="no"><span>No</span></label>
    </div>
  </fieldset>''')
    return ''.join(out)


TITLES = {
    'callback': 'Call back before you pay a new account',
    'mfa': 'Put a second step on every mailbox',
    'dual': 'Two people for new payees and big payments',
    'firsthour': 'Know who to ring in the first hour',
    'ceo': 'Make it safe to question the boss',
    'training': 'Show finance what a fake invoice looks like',
    'dmarc': 'Stop criminals sending email as you',
    'supplierlock': 'Limit who can change bank details',
    'rules': 'Get alerted to hidden mailbox rules',
    'banklimits': 'Set limits and alerts with your bank',
}


def _questions_js():
    import json
    return json.dumps({q[0]: {'n': i + 1, 'side': q[1], 'w': q[2], 'q': q[3], 'why': q[4], 'fix': q[5], 't': TITLES[q[0]]}
                       for i, q in enumerate(QUESTIONS)})


STYLE = r'''
<style>
.pfc{background:var(--off-white);border:1px solid var(--border);border-radius:12px;padding:1.6rem;margin:1.5rem 0 2rem}
.pfc-q{border:0;border-bottom:1px solid var(--border);margin:0;padding:1.1rem 0}
.pfc-q:first-child{padding-top:0}
.pfc-q:last-of-type{border-bottom:0}
.pfc-q legend{display:block;width:100%;font-weight:600;color:var(--text-dark);line-height:1.45;margin-bottom:.75rem;padding:0}
.pfc-n{display:inline-flex;align-items:center;justify-content:center;width:1.7rem;height:1.7rem;border-radius:50%;background:var(--text-dark);color:#fff;font-size:.8rem;margin-right:.55rem;vertical-align:middle}
.pfc-side{display:inline-block;font-size:.7rem;font-weight:700;letter-spacing:.06em;text-transform:uppercase;color:var(--accent-green);margin-right:.55rem;vertical-align:middle}
.pfc-opts{display:grid;grid-template-columns:repeat(3,1fr);gap:.6rem}
.pfc-opts label{position:relative;margin:0}
.pfc-opts input{position:absolute;opacity:0;width:1px;height:1px}
.pfc-opts span{display:flex;align-items:center;justify-content:center;height:2.75rem;border:1px solid var(--mid-grey);border-radius:6px;background:#fff;font-size:.95rem;font-weight:600;color:var(--text-dark);cursor:pointer;transition:background .15s,border-color .15s}
.pfc-opts input:focus-visible+span{outline:2px solid var(--accent-green);outline-offset:2px}
.pfc-opts input:checked+span{background:var(--text-dark);border-color:var(--text-dark);color:#fff}
.pfc-progress{display:flex;align-items:center;gap:.8rem;margin-top:1.2rem;font-size:.88rem;color:var(--text-muted)}
.pfc-bar{flex:1;height:6px;background:var(--border);border-radius:3px;overflow:hidden}
.pfc-bar i{display:block;height:100%;width:0;background:var(--accent-green);transition:width .2s}
.pfc-out{background:var(--text-dark);color:#fff;border-radius:12px;padding:1.6rem;margin:1.5rem 0;display:none}
.pfc-out h3{color:#fff;margin:0 0 1rem;font-family:var(--font-display);font-weight:400;font-size:1.45rem}
.pfc-score{display:grid;grid-template-columns:auto 1fr;gap:1.2rem;align-items:center;margin-bottom:1.1rem}
.pfc-dial{width:6.5rem;height:6.5rem;border-radius:50%;display:flex;flex-direction:column;align-items:center;justify-content:center;border:6px solid}
.pfc-dial b{font-family:var(--font-display);font-weight:400;font-size:2rem;line-height:1}
.pfc-dial span{font-size:.72rem;color:rgba(255,255,255,.7);margin-top:.15rem}
.pfc-red{border-color:#e07a6b}.pfc-amber{border-color:#e8b44f}.pfc-green{border-color:#7cc49b}
.pfc-verdict strong{display:block;font-size:1.1rem;margin-bottom:.3rem;color:#fff}
.pfc-verdict p{margin:0;color:rgba(255,255,255,.85);font-size:.93rem;max-width:none}
.pfc-fixes{list-style:none;margin:0;padding:0;display:grid;gap:.6rem}
.pfc-fixes li{background:rgba(255,255,255,.07);border-radius:8px;padding:.85rem 1rem;font-size:.92rem;color:rgba(255,255,255,.88);line-height:1.5}
.pfc-fixes li b{color:#fff}
.pfc-out p{color:rgba(255,255,255,.85);font-size:.92rem;max-width:none}
.pfc-out a{color:#b7dac9}
.pfc-gate{background:#fff;border:2px solid var(--accent-green);border-radius:12px;padding:1.5rem 1.6rem;margin:1.5rem 0 2rem;display:none}
.pfc-gate h3{margin:0 0 .4rem}
.pfc-gate .row{display:grid;grid-template-columns:repeat(auto-fit,minmax(200px,1fr));gap:.8rem;margin:.9rem 0}
.pfc-gate input{width:100%;padding:.65rem .75rem;border:1px solid var(--mid-grey);border-radius:6px;font:inherit}
.pfc-gate button,.pfc-plan button{background:var(--accent-green);color:#fff;border:0;border-radius:6px;padding:.75rem 1.4rem;font:inherit;font-weight:600;cursor:pointer}
.pfc-hp{position:absolute!important;left:-10000px!important;width:1px!important;height:1px!important;overflow:hidden!important}
.pfc-plan{display:none;background:#fff;border:1px solid var(--border);border-radius:12px;padding:1.6rem;margin:1.5rem 0 2rem}
.pfc-plan h3{margin:0 0 .3rem}
.pfc-plan h4{margin:1.3rem 0 .5rem;font-size:1rem}
.pfc-plan ol{margin:.4rem 0 0 1.2rem;font-size:.93rem}
.pfc-plan li{margin:.45rem 0}
.pfc-plan .meta{font-size:.85rem;color:var(--text-muted);margin:0 0 1rem}
@media(max-width:600px){.pfc,.pfc-gate,.pfc-plan,.pfc-out{padding:1.1rem}.pfc-score{grid-template-columns:1fr;justify-items:center;text-align:center}}
@media print{
  body *{visibility:hidden!important}
  #pfc-plan,#pfc-plan *{visibility:visible!important}
  #pfc-plan{position:absolute;left:0;top:0;width:100%;border:0;padding:0;margin:0}
  #pfc-plan button{display:none!important}
}
</style>
'''

CHECK = STYLE + '<form class="pfc" id="pfc" onsubmit="return false" aria-label="Payment fraud check">' + _questions_html() + r'''
  <div class="pfc-progress"><div class="pfc-bar"><i id="pfc-bar"></i></div><span id="pfc-count">0 of 10 answered</span></div>
</form>
<div class="pfc-out" id="pfc-out" aria-live="polite"></div>
<div class="pfc-gate" id="pfc-gate">
  <h3>Get your full action plan</h3>
  <p style="margin:0;font-size:.95rem">Every gap from your answers, the fix for each in plain English, and a first-hour card for the day money goes missing. One page, ready to print or save as a PDF for your finance team.</p>
  <form id="pfc-form" action="https://formspree.io/f/xlgvqpbb" method="POST" novalidate>
    <div class="row">
      <input type="text" name="name" placeholder="Your name" aria-label="Your name" autocomplete="name" required>
      <input type="email" name="email" placeholder="Your work email" aria-label="Your work email" autocomplete="email" required>
      <input type="text" name="company" placeholder="Company (optional)" aria-label="Company" autocomplete="organization">
    </div>
    <div class="pfc-hp" aria-hidden="true"><label for="pfc-web">Leave this field empty</label>
      <input type="text" id="pfc-web" name="_gotcha" tabindex="-1" autocomplete="off"></div>
    <input type="hidden" name="_subject" value="Payment fraud check: action plan">
    <input type="hidden" name="score" id="pfc-f-score">
    <input type="hidden" name="gaps" id="pfc-f-gaps">
    <button type="submit">Show my action plan &rarr;</button>
    <p style="font-size:.8rem;color:var(--text-muted);margin:.6rem 0 0">Your plan appears straight away. Ethan may email once to ask if it helped. No sales sequence.</p>
  </form>
</div>
<div class="pfc-plan" id="pfc-plan" aria-live="polite"></div>
<script>
(function(){
  var Q = ''' + _questions_js() + r''';
  var ids = Object.keys(Q), answers = {}, used = false;
  function esc(s){ var d = document.createElement('div'); d.innerHTML = s; return d.innerHTML; }
  function gaps(){
    return ids.filter(function(k){ return answers[k] && answers[k] !== 'yes'; })
              .sort(function(a, b){ return Q[b].w - Q[a].w || Q[a].n - Q[b].n; });
  }
  function score(){ return ids.reduce(function(s, k){ return s + (answers[k] === 'yes' ? Q[k].w : 0); }, 0); }
  function render(){
    var done = ids.filter(function(k){ return answers[k]; }).length;
    document.getElementById('pfc-bar').style.width = (done * 10) + '%';
    document.getElementById('pfc-count').textContent = done + ' of 10 answered';
    if (done < ids.length) return;
    var s = score(), g = gaps(), band, head, text;
    if (s >= 80) { band = 'green'; head = 'A hard target.'; text = 'Your business would be hard to rob. Close the gaps below and keep the controls you have working, because fraudsters move on to easier targets.'; }
    else if (s >= 50) { band = 'amber'; head = 'Some doors are open.'; text = 'You have some of the right controls, but a patient fraudster would find a way through. The fixes below matter most.'; }
    else { band = 'red'; head = 'An easy target, for now.'; text = 'Right now a fraudster could divert a payment from your business without much effort. The good news: the fixes below are mostly free and can be in place within a week.'; }
    var unsure = ids.filter(function(k){ return answers[k] === 'unsure'; }).length;
    var top = g.slice(0, 3).map(function(k){ return '<li><b>' + Q[k].t + '.</b> ' + Q[k].why + '</li>'; }).join('');
    document.getElementById('pfc-out').innerHTML = '<h3>How easy would it be to steal a payment from you?</h3>'
      + '<div class="pfc-score"><div class="pfc-dial pfc-' + band + '"><b>' + s + '</b><span>out of 100</span></div>'
      + '<div class="pfc-verdict"><strong>' + head + '</strong><p>' + text + '</p></div></div>'
      + (g.length ? '<p style="margin:0 0 .7rem"><strong>Your three most important fixes:</strong></p><ul class="pfc-fixes">' + top + '</ul>' : '<p>You answered yes to every control. Test them: ask someone to send finance a fake bank-change request and see what happens.</p>')
      + (unsure ? '<p>You answered &ldquo;not sure&rdquo; ' + unsure + (unsure === 1 ? ' time' : ' times') + '. We score those as gaps, because if you are not sure, a fraudster will be the one who finds out.</p>' : '');
    document.getElementById('pfc-out').style.display = 'block';
    document.getElementById('pfc-gate').style.display = 'block';
    document.getElementById('pfc-f-score').value = s;
    document.getElementById('pfc-f-gaps').value = g.map(function(k){ return Q[k].n + ' ' + k + ' (' + answers[k] + ')'; }).join(', ');
    if (!used && typeof trackEvent === 'function') { used = true; trackEvent('calculator_used', {calculator: 'payment-fraud-check', score_band: band}); }
  }
  function plan(name, company){
    var g = gaps(), s = score(), d = new Date().toLocaleDateString('en-IE', {day: 'numeric', month: 'long', year: 'numeric'});
    var fixes = g.length ? '<ol>' + g.map(function(k){ return '<li><strong>' + Q[k].fix + '</strong> <span style="color:var(--text-muted)">' + Q[k].why + '</span></li>'; }).join('') + '</ol>'
      : '<p>You have every control in place. Test them once a quarter with a fake bank-change request.</p>';
    document.getElementById('pfc-plan').innerHTML = '<h3>Payment fraud action plan' + (company ? ' for ' + esc(company) : '') + '</h3>'
      + '<p class="meta">Score ' + s + ' out of 100. Prepared ' + d + (name ? ' for ' + esc(name) : '') + ' at dividendit.com/payment-fraud-check</p>'
      + '<h4>Close these gaps, in this order</h4>' + fixes
      + '<h4>If money has already gone: the first hour</h4><ol>'
      + '<li><strong>Ring your bank&rsquo;s 24-hour fraud line now.</strong> Ask them to recall the payment and alert the receiving bank. Minutes count.</li>'
      + '<li><strong>Call whoever leads your security,</strong> your IT provider or virtual chief information security officer (vCISO). They will help you handle the Garda, the press and your insurer.</li>'
      + '<li><strong>Report it to the Garda</strong> at your local station and get a reference number. Your bank and insurer will ask for it.</li>'
      + '<li><strong>Lock down the mailbox, but delete nothing.</strong> Change the password, sign out every session and check for forwarding rules. Keep the emails, invoices and bank records exactly as they are.</li>'
      + '<li><strong>Phone the real supplier or customer</strong> on a number you trust, so they can check their own systems.</li>'
      + '<li><strong>Tell your insurer</strong> the same day. Some policies only pay if they hear quickly.</li></ol>'
      + '<p style="margin-top:1.2rem"><button type="button" onclick="window.print()">Print or save as PDF</button></p>';
    document.getElementById('pfc-gate').style.display = 'none';
    document.getElementById('pfc-plan').style.display = 'block';
  }
  var f = document.getElementById('pfc');
  f.addEventListener('change', function(ev){ if (ev.target.name) { answers[ev.target.name] = ev.target.value; render(); } });
  var started = Date.now(), lf = document.getElementById('pfc-form');
  lf.addEventListener('submit', function(ev){
    ev.preventDefault();
    var name = lf.name.value.trim(), company = lf.company.value.trim();
    if (lf._gotcha.value || Date.now() - started < 4000) { plan(name, company); return; }
    if (!lf.email.value || lf.email.value.indexOf('@') < 1 || !name) { lf.reportValidity && lf.reportValidity(); return; }
    var data = {}; new FormData(lf).forEach(function(v, k){ data[k] = v; });
    fetch(lf.action, {method: 'POST', headers: {'Content-Type': 'application/json', 'Accept': 'application/json'}, body: JSON.stringify(data)})
      .then(function(r){ return r.ok; }, function(){ return false; })
      .then(function(sent){ plan(name, company); if (typeof trackEvent === 'function') trackEvent(sent ? 'generate_lead' : 'form_send_failed', {form: 'payment-fraud-check'}); });
  });
})();
</script>
'''


CARD = r'''
<style>
.fhc-dl{background:#fff;border:2px solid var(--accent-green);border-radius:12px;padding:1.5rem 1.6rem;margin:1.5rem 0 2rem}
.fhc-dl h3{margin:0 0 .4rem}
.fhc-dl .row{display:grid;grid-template-columns:repeat(auto-fit,minmax(200px,1fr));gap:.8rem;margin:.9rem 0}
.fhc-dl input{width:100%;padding:.65rem .75rem;border:1px solid var(--mid-grey);border-radius:6px;font:inherit}
.fhc-dl button{background:var(--accent-green);color:#fff;border:0;border-radius:6px;padding:.75rem 1.4rem;font:inherit;font-weight:600;cursor:pointer}
.fhc-hp{position:absolute!important;left:-10000px!important;width:1px!important;height:1px!important;overflow:hidden!important}
.fhc-files{display:none;margin-top:1rem}
.fhc-files a{display:inline-block;margin:.3rem 1rem .3rem 0;font-weight:600}
.fhc-dl ul{margin:.6rem 0 0 1.1rem;font-size:.93rem}
@media(max-width:600px){.fhc-dl{padding:1.1rem}}
</style>
<p>When money goes missing, people panic and lose the first hour working out who to call. Give your finance team the answer in advance: a one-page card with the six steps, space for your own bank, Garda station, IT provider or vCISO, and insurer, and room for your logo at the top. Print it and pin it up beside whoever makes payments.</p>
<div class="fhc-dl" id="fhc-dl">
  <h3>Free first-hour fraud card</h3>
  <p style="margin:0;font-size:.95rem">One page, in Word to add your logo and numbers, or PDF to print as it is.</p>
  <ul>
    <li>The six things to do in the first hour, in order</li>
    <li>Space for your bank&rsquo;s fraud line, Garda station, IT provider or vCISO, and insurer</li>
    <li>A line that tells staff nobody will be blamed for raising the alarm</li>
  </ul>
  <form id="fhc-form" action="https://formspree.io/f/xlgvqpbb" method="POST" novalidate>
    <div class="row">
      <input type="text" name="name" placeholder="Your name" aria-label="Your name" autocomplete="name" required>
      <input type="email" name="email" placeholder="Your work email" aria-label="Your work email" autocomplete="email" required>
      <input type="text" name="company" placeholder="Company (optional)" aria-label="Company" autocomplete="organization">
    </div>
    <div class="fhc-hp" aria-hidden="true"><label for="fhc-web">Leave this field empty</label>
      <input type="text" id="fhc-web" name="_gotcha" tabindex="-1" autocomplete="off"></div>
    <input type="hidden" name="_subject" value="First-hour fraud card download">
    <button type="submit">Get the card &rarr;</button>
    <p style="font-size:.8rem;color:var(--text-muted);margin:.6rem 0 0">The download links appear straight away. Ethan may email once to ask if it helped. No sales sequence.</p>
  </form>
  <div class="fhc-files" id="fhc-files" aria-live="polite">
    <p style="margin:0 0 .3rem"><strong>Here you go.</strong> Download whichever suits you:</p>
    <a href="/assets/downloads/first-hour-fraud-card.docx" download onclick="trackEvent('file_download',{file:'fraud-card-docx'})">Word, to add your logo (.docx)</a>
    <a href="/assets/downloads/first-hour-fraud-card.pdf" download onclick="trackEvent('file_download',{file:'fraud-card-pdf'})">PDF to print (.pdf)</a>
  </div>
</div>
<script>
(function(){
  var started = Date.now(), f = document.getElementById('fhc-form'), files = document.getElementById('fhc-files');
  function show(){ f.style.display = 'none'; files.style.display = 'block'; }
  f.addEventListener('submit', function(ev){
    ev.preventDefault();
    if (f._gotcha.value || Date.now() - started < 4000) { show(); return; }
    if (!f.email.value || f.email.value.indexOf('@') < 1 || !f.name.value) { f.reportValidity && f.reportValidity(); return; }
    var data = {}; new FormData(f).forEach(function(v, k){ data[k] = v; });
    fetch(f.action, {method: 'POST', headers: {'Content-Type': 'application/json', 'Accept': 'application/json'}, body: JSON.stringify(data)})
      .then(function(r){ return r.ok; }, function(){ return false; })
      .then(function(sent){ show(); if (typeof trackEvent === 'function') trackEvent(sent ? 'generate_lead' : 'form_send_failed', {form: 'fraud-card'}); });
  });
})();
</script>
'''

PAGES = [
dict(
    kind='article', slug='payment-fraud-check',
    title='Payment Fraud Check for Irish Businesses | Dividend IT',
    og_title='Payment fraud check: how easy would it be to steal a payment from your business?',
    meta='A free 10-question payment fraud check for Irish business owners. Find out how easy it would be to divert a payment from your business, and the fixes that matter most.',
    card_kind='Tool', card_title='Payment Fraud Check',
    card_desc='Ten questions on how easy it would be to steal a payment from your business.',
    trail=[('Insights', '/insights'), ('Invoice fraud', '/invoice-fraud'), ('Payment fraud check', '/payment-fraud-check')],
    eyebrow='Free check', read=3, mid_cta=False,
    extra_schema=[{
        '@context': 'https://schema.org', '@type': 'WebApplication',
        'name': 'Payment Fraud Check',
        'url': 'https://dividendit.com/payment-fraud-check',
        'applicationCategory': 'BusinessApplication', 'operatingSystem': 'Any',
        'offers': {'@type': 'Offer', 'price': '0', 'priceCurrency': 'EUR'},
        'provider': {'@id': 'https://dividendit.com/#org'},
    }],
    h1='Payment fraud check: <em>how easy would it be to steal a payment from you?</em>',
    sub='The hype around cyber attacks is real, but panic does not help. Manage it like any other business risk: understand what could happen to you, then close the gaps that matter most. Payment fraud is the one that reaches almost every business, so start here. Ten questions, about three minutes, and you get a score and your three most important fixes straight away. Your answers are not stored. Want the first-hour card for your finance team? <a href="#card">Jump to the free download</a>.',
    sections=[
        ('why', 'Why payment fraud is the place to start', '''
<p>Every week brings news of another big company being breached. What gets stolen is usually personal data: names, email addresses, phone numbers, account details. Some of it is ours, and some of it belongs to our customers and suppliers.</p>
<p>Criminals use that data to pretend to be someone you trust: a supplier asking you to pay a new account, your bank, or your own managing director asking for an urgent transfer. This is social engineering. Email, a phone call or a text is just how the request arrives. The goal is the same each time: get you to send money to the wrong place.</p>
<p>What a breach does to your business depends on what kind of business you run. A firm that ships stock every day is hit hardest by not being able to trade. A firm that holds client records faces regulators and its reputation. Payment fraud is different, because it reaches everyone. So the first step is simple: look after the money and don&rsquo;t get caught. For the wider picture, see our <a href="/cyber-risk-management">business owner&rsquo;s guide to managing cyber risk</a>.</p>
<p>Stopping payment fraud takes two halves working together. On the technical side, email security that checks who is really sending, and spots when they behave out of character, stops a lot of impersonation before it reaches anyone. On the finance side, the controls stop a payment even when a convincing fake gets through. This check covers both.</p>
<p>The quickest technical win is domain protection, known as DMARC. Without it, anyone can send email that looks exactly like it comes from your address, and your customers and suppliers can&rsquo;t tell the difference. Fixing it is usually a quick job for your IT provider, yet roughly three in four Irish domains still have no DMARC policy that actually blocks fake email (<a href="https://dmarcdkim.com/dmarc-adoption/ireland/november-2026" rel="noopener" target="_blank">DMARC adoption in Ireland, November 2026</a>). Question 7 below checks yours.</p>
'''),
        ('check', 'Take the payment fraud check', CHECK),
        ('myths', 'Two things owners tell themselves', '''
<p><strong>&ldquo;We are too small to be worth targeting.&rdquo;</strong> Wrong. Payment fraud is not aimed at big companies. It is aimed at any business that pays invoices by bank transfer and runs on email, which is nearly all of them. Smaller businesses are easier, because one person often sets up payees and pays them.</p>
<p><strong>&ldquo;Our IT company has that covered.&rdquo;</strong> Only half of it. The most common fraud uses a real email thread, often from your supplier&rsquo;s hacked mailbox rather than yours. No security software can see that the bank details are wrong. What stops it is a finance process, and that is why half of this check is about how you pay, not about technology.</p>
'''),
        ('what', 'What the ten questions check', '''
<p>Each question is one control that stops a payment going to the wrong place. They are weighted by how much fraud each one stops, and the two biggest carry 15 points each:</p>
<ol>
<li><strong>Call back before you pay a new account.</strong> Phone on a number you already had, never one from the email.</li>
<li><strong>Put a second step on every mailbox.</strong> A stolen password alone should get nobody in.</li>
<li><strong>Two people for new payees and big payments.</strong> One person under pressure can be fooled. Two rarely are.</li>
<li><strong>Know who to ring in the first hour.</strong> Banks can sometimes recall a payment, but only if they hear fast.</li>
<li><strong>Make it safe to question the boss.</strong> Fake &ldquo;urgent, confidential&rdquo; requests from the owner rely on staff being afraid to check.</li>
<li><strong>Show finance what a fake invoice looks like.</strong> Today&rsquo;s fakes are real invoices with one detail changed.</li>
<li><strong>Stop criminals sending email as you.</strong> Domain protection (DMARC) stops your exact address being used against your customers.</li>
<li><strong>Limit who can change bank details.</strong> Fewer people means fewer people to fool.</li>
<li><strong>Get alerted to hidden mailbox rules.</strong> Attackers hide the real supplier&rsquo;s replies so nobody notices for weeks.</li>
<li><strong>Set limits and alerts with your bank.</strong> A last chance to stop the payment before it leaves.</li>
</ol>
<p>The full story of how these frauds unfold, step by step, is in our <a href="/invoice-fraud">guide to invoice fraud and payment diversion</a>.</p>
'''),
        ('already', 'If money has already gone', '''
<p>Stop here and ring your bank&rsquo;s 24-hour fraud line. Ask them to recall the payment and contact the receiving bank. Then report it to the Garda and get a reference number. Hours matter: the sooner the bank hears, the better the chance of getting money back.</p>
<p>Keep the six first-hour steps where finance can see them with our <a href="#card">free first-hour fraud card</a> below. Then work through <a href="/been-hacked-first-24-hours">what to do in the first 24 hours</a>.</p>
'''),
        ('card', 'Free first-hour card for your finance team', CARD),
    ],
    faqs=[
        ('How do I check if my business is vulnerable to payment fraud?', 'Ask whether a fraudster could change where a payment goes without anyone checking. The key controls are calling back on a known number before paying a new account, a second approver for new payees and large payments, and multi-factor sign-in on every mailbox. This free check scores your business on ten controls in about three minutes.'),
        ('What is the single most effective control against invoice fraud?', 'Call-back verification: confirming every new payee or change of bank details by phone, on a number you already had before the request arrived. It stops most invoice fraud because the fraudster controls the email but not your phone book.'),
        ('Who do I report payment fraud to in Ireland?', 'Ring your bank&rsquo;s fraud line first so they can try to recall the payment, then report it to An Garda S&iacute;och&aacute;na and get a reference number. Tell your insurer the same day.'),
        ('Do you store my answers?', 'No. The check runs in your browser. If you ask for the full action plan, your name, email, score and the numbers of the questions you did not answer yes to are sent to us so we can follow up once.'),
    ],
    sources=[],
    related=['invoice-fraud', 'email-interception-man-in-the-middle', 'how-to-spot-a-phishing-email', 'been-hacked-first-24-hours', 'cyber-risk-calculator', 'iam'],
    cta_h='Want the technical half closed for you?',
    cta_p='We will check every mailbox for warning signs, switch on the controls in this check and help your finance team put the call-back rule in writing. Twenty minutes to start.',
    cta_secondary=('Read the invoice fraud guide', '/invoice-fraud'),
),
]
