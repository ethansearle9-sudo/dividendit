"""Cyber security tips for small businesses in Ireland (lead engine test 4).

One exact phrase, one country, numbered tips, a picture and a printable page.
/outsourced-cyber answers "should I outsource it?"; this page answers "what
should I do this week?", so the two link to each other rather than compete.
"""
BPFI_26 = '<a href="https://bpfi.ie/almost-e19-million-lost-by-smes-to-email-related-scams-over-the-past-two-years-fraudsmart/" target="_blank" rel="noopener">Banking &amp; Payments Federation Ireland (FraudSMART), Almost &euro;19 million lost by SMEs to email-related scams over the past two years (27 March 2026)</a>'
NCSC_SME = '<a href="https://sme.ncsc.gov.ie/advice" target="_blank" rel="noopener">National Cyber Security Centre, Advice on cyber security measures for Irish SMEs</a>'
GARDA = '<a href="https://garda.ie/en/crime/cyber-crime/" target="_blank" rel="noopener">An Garda S&iacute;och&aacute;na, Cyber crime</a>'
DPC = '<a href="https://www.dataprotection.ie/organisations/know-your-obligations/breach-notification" target="_blank" rel="noopener">Data Protection Commission, Breach notification</a>'
EI_GRANT = '<a href="https://www.enterprise-ireland.com/en/supports/cyber-security-review-grant" target="_blank" rel="noopener">Enterprise Ireland, Cyber Security Review Grant</a>'
IMPROVE = '<a href="https://ncsc.gov.ie/ncc-ie/grants_for_SMEs/" target="_blank" rel="noopener">National Cyber Security Centre, Cyber Security Improvement Grant (closed)</a>'
NIS2_FAQ = '<a href="https://www.ncsc.gov.ie/nis2/FAQ/" target="_blank" rel="noopener">National Cyber Security Centre, NIS2 frequently asked questions</a>'
AC_BILL = '<a href="https://www.arthurcox.com/knowledge/ireland-publishes-its-national-cyber-security-bill-2026/" target="_blank" rel="noopener">Arthur Cox, Ireland publishes its National Cyber Security Bill 2026</a>'


def _card(x, y, title, tips):
    s = (f'<rect x="{x}" y="{y}" width="166" height="158" rx="8" fill="#e8f4ef" stroke="#2d6a4f" stroke-width="1.5"/>'
         f'<text x="{x + 83}" y="{y + 26}" text-anchor="middle" font-size="14" font-weight="700" fill="#2d6a4f">{title}</text>')
    for i, (n, a, b) in enumerate(tips):
        ty = y + 58 + i * 54
        s += (f'<circle cx="{x + 23}" cy="{ty + 4}" r="12" fill="#2d6a4f"/>'
              f'<text x="{x + 23}" y="{ty + 8.5}" text-anchor="middle" font-size="12.5" font-weight="700" fill="#fff">{n}</text>'
              f'<text x="{x + 43}" y="{ty}" font-size="12.5" fill="#1a1917">{a}</text>'
              f'<text x="{x + 43}" y="{ty + 16}" font-size="12.5" fill="#1a1917">{b}</text>')
    return s


TIPS_SVG = ('<figure style="margin:1.5rem auto 2rem;max-width:520px;text-align:center">'
    '<svg style="width:100%;height:auto;display:block" viewBox="0 0 360 344" role="img" aria-labelledby="ct-t ct-d" xmlns="http://www.w3.org/2000/svg" font-family="DM Sans, Helvetica, Arial, sans-serif">'
    '<title id="ct-t">Eight cyber security tips in four groups</title>'
    '<desc id="ct-d">Money: ring before you pay, and have two people approve. Sign-in: use two-step sign-in, and long, unique passwords. Systems: keep a locked backup, and update automatically. People: make it safe to ask, and write down who to call.</desc>'
    + _card(8, 8, 'Money', [(1, 'Ring before', 'you pay'), (2, 'Two people', 'approve')])
    + _card(186, 8, 'Sign-in', [(3, 'Two-step', 'sign-in'), (4, 'Long, unique', 'passwords')])
    + _card(8, 178, 'Systems', [(5, 'A backup nobody', 'can delete'), (6, 'Automatic', 'updates')])
    + _card(186, 178, 'People', [(7, 'Make it safe', 'to ask'), (8, 'Write down', 'who to call')])
    + '</svg><figcaption style="font-size:.88rem;color:var(--text-muted);margin-top:.6rem">Eight tips, two for each part of the business that criminals go after.</figcaption></figure>')

PDF = '/assets/downloads/cyber-security-tips-small-business-ireland.pdf'

PAGES = [
dict(
    kind='article', slug='cyber-security-tips-small-business-ireland',
    title='Cyber Security Tips for Small Businesses in Ireland',
    meta='Eight cyber security tips for small businesses in Ireland, in plain English: what to do today, this week and this month, plus a free one-page guide to print.',
    card_kind='Owner guide', card_title='Cyber Security Tips for Small Businesses in Ireland',
    card_desc='Eight practical steps for this week, with a one-page guide to print.',
    trail=[('Insights', '/insights'), ('Managing cyber risk', '/cyber-risk-management'), ('Cyber security tips', '/cyber-security-tips-small-business-ireland')],
    eyebrow='Owner guide', read=5, mid_cta=False,
    h1='Cyber security tips <em>for small businesses in Ireland</em>',
    sub='The best cyber security tips for a small business in Ireland are simple. Ring suppliers before you change their bank details, turn on two-step sign-in, keep a backup nobody can delete, let updates install themselves, and agree who to call if something goes wrong. The first one costs nothing, and you can start it today.',
    sections=[
        ('myth', 'Do small businesses in Ireland really get hacked?', '''
<p><strong>Yes, but rarely the way people picture it.</strong> The myth is a genius in a hoodie breaking through your firewall. The reality is usually an email that asks you for money, and looks like it came from someone you know.</p>
<p>In a survey of Irish SME Association members in February and March 2026, 67% had been targeted by a scam in the previous 12 months. It was a small survey, with 65 replies, but the losses are real. Irish SMEs lost about &euro;18.9 million to email scams over two years, at an average of more than &euro;22,000 a time, according to Banking &amp; Payments Federation Ireland.</p>
<p>So don&rsquo;t panic, and don&rsquo;t start by buying software. Start with the eight habits below.</p>
'''),
        ('tips', 'What are the best cyber security tips for a small business?', '''
<p>These eight tips cover the four things criminals go after: your money, your sign-ins, your systems and your people.</p>
''' + TIPS_SVG + '''
<ol>
<li><strong>Ring before you pay a new account.</strong>
<ul><li>Confirm every new payee or change of bank details by phone.</li><li>Use a number you already had, never the one in the email.</li></ul></li>
<li><strong>Put two people on every new payee and large payment.</strong>
<ul><li>One sets it up and another approves it in the banking app.</li><li>No exceptions for the boss. Fraudsters love to pretend to be the boss.</li></ul></li>
<li><strong>Turn on two-step sign-in.</strong>
<ul><li>Start with email, then banking, accounts and remote access.</li><li>Use an app instead of a text message where you can.</li></ul></li>
<li><strong>Use long passwords, and never the same one twice.</strong>
<ul><li>The National Cyber Security Centre advises at least 12 characters. A password manager remembers them for you.</li><li>Close a leaver&rsquo;s accounts on their last day.</li></ul></li>
<li><strong>Keep one backup that nobody can delete.</strong>
<ul><li>Criminals go for backups first. An <a href="/immutable-backups">immutable backup</a> is one they can&rsquo;t change or wipe.</li><li>Restore something from it regularly. Until you have, you don&rsquo;t know that it works.</li></ul></li>
<li><strong>Let updates install themselves.</strong>
<ul><li>Switch on automatic updates for computers, phones and apps.</li><li>Replace anything the maker no longer supports.</li></ul></li>
<li><strong>Make it safe to ask, &ldquo;Is this real?&rdquo;</strong>
<ul><li>In the same survey, 53% had no fraud guidelines or staff training. Ten minutes at a team meeting is a start.</li><li>Tell people they will never be in trouble for pausing a payment or owning up to a click.</li></ul></li>
<li><strong>Write down who to call.</strong>
<ul><li>Your bank&rsquo;s fraud line, your IT provider and your insurer.</li><li>Keep it on paper. Our <a href="/payment-fraud-check#card">first-hour fraud card</a> has the blanks ready to fill in.</li></ul></li>
</ol>
<div class="note"><p><strong>Print it for the office wall.</strong> <a href="''' + PDF + '''" target="_blank" rel="noopener" onclick="trackEvent('file_download',{file:'cyber-tips-pdf'})">Open the one-page guide (PDF)</a>. No form to fill in.</p></div>
'''),
        ('first', 'Which cyber security tip should you do first?', '''
<p>Start with the call-back rule. It needs no technology, and you can bring it in today. Then work down this table.</p>
<div class="tbl-wrap"><table class="cmp" style="table-layout:fixed"><colgroup><col style="width:20%"><col style="width:44%"><col style="width:36%"></colgroup>
<tr><th>When</th><th>What to do</th><th>What it helps stop</th></tr>
<tr><td>Today</td><td>Call-back rule, two approvers, list of who to call</td><td>Money going to the wrong account</td></tr>
<tr><td>This week</td><td>Two-step sign-in, leavers&rsquo; accounts closed, automatic updates</td><td>Someone getting into your email and files</td></tr>
<tr><td>This month</td><td>Password manager, locked backup with a test restore, team talk</td><td>A bad day turning into a lost month</td></tr>
</table></div>
<p>Once these are in place, <a href="/cyber-risk-management">our guide to managing cyber risk</a> shows you how to decide what else is worth paying for. If nobody in the business has time to keep on top of it, see <a href="/outsourced-cyber">what outsourced cyber security covers</a>.</p>
'''),
        ('report', 'Who do you contact after a cyber attack in Ireland?', '''
<p>If money has moved, ring your bank first. The sooner it knows, the better the chance of stopping the payment.</p>
<ol>
<li><strong>Your bank&rsquo;s fraud team,</strong> by phone, to try to recall the payment.</li>
<li><strong>Your IT provider,</strong> to shut the attacker out and keep the evidence.</li>
<li><strong>Your local Garda station.</strong> Bring copies of the emails and the account details.</li>
<li><strong>Your insurer,</strong> before you agree to any large repair costs.</li>
<li><strong>The Data Protection Commission,</strong> within 72 hours of becoming aware, if the breach puts people&rsquo;s personal data at risk.</li>
</ol>
<p>For the full list, see <a href="/been-hacked-first-24-hours">what to do in the first 24 hours</a>.</p>
'''),
    ],
    faqs=[
        ('What is the biggest cyber threat to small businesses in Ireland?', 'Payment fraud by email. Banking &amp; Payments Federation Ireland names invoice redirection and CEO impersonation as the top threats. In both, someone pretends to be a supplier or your boss and asks for a payment to a new account. See <a href="/business-email-compromise">how business email compromise works</a>.'),
        ('What does the National Cyber Security Centre advise small businesses to do?', 'It sets out six measures: identify what matters most, keep devices and software up to date, put basic protections in place, turn on multi-factor authentication (two-step sign-in), back up your information, and create long, strong passwords. Its guidance for Irish SMEs is free.'),
        ('Is there a cyber security grant for small businesses in Ireland?', 'Enterprise Ireland has a Cyber Security Review Grant that covers 80% of a &euro;3,000 security review. Check with them that your business qualifies before you book anything. The separate Cyber Security Improvement Grant has closed and won&rsquo;t reopen.'),
        ('Is cyber security a legal requirement for small businesses in Ireland?', 'Partly. If you hold personal data, GDPR says you must protect it, and report a breach that puts people at risk within 72 hours. The EU&rsquo;s NIS2 rules mostly cover medium and large organisations in critical sectors, with a few smaller ones included. The Irish law behind them, the National Cyber Security Bill 2026, was published on 11 December 2026 and has not been passed yet.'),
        ('Can a small business manage cyber security without an IT person?', 'Partly. An owner can bring in the call-back rule, two approvers and two-step sign-in without technical help. Backups that can&rsquo;t be deleted, and someone watching for attacks at night, usually need an IT provider.'),
    ],
    sources=[BPFI_26, NCSC_SME, GARDA, DPC, EI_GRANT, IMPROVE, NIS2_FAQ, AC_BILL],
    related=['payment-fraud-check', 'cyber-risk-management', 'outsourced-cyber'],
    cta_h='Would a fake invoice get past your business?',
    cta_p='Ten questions, about three minutes. You&rsquo;ll see where a payment could be diverted and what to fix first.',
    cta_primary=('Take the free payment fraud check', '/payment-fraud-check#check'),
),
]
