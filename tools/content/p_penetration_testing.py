"""/penetration-testing: the fuller penetration testing page for Irish and UK owners.

noindex while the older /pen-testing page is still live, so the two do not
compete in search. To switch over: drop noindex here, retire pen-testing in
c_cyber_services.py, redirect /pen-testing in netlify.toml and update the links.
"""

STYLE = '''<style>
.pt-fig{margin:2.25rem 0 0}
.pt-fig svg{display:block;width:100%;height:auto}
.pt-fig figcaption{font-size:.88rem;color:#77746d;margin-top:.9rem;text-align:center;line-height:1.55}
.pt-fig .pt-phone{display:none;max-width:360px;margin:0 auto}
@media(max-width:700px){.pt-fig .pt-wide{display:none}.pt-fig .pt-phone{display:block}}
.pt-find{border:1px solid var(--border);border-radius:12px;background:var(--white);margin-top:2rem;overflow:hidden}
.pt-find-h{background:var(--off-white);border-bottom:1px solid var(--border);padding:1.3rem 1.6rem}
.pt-find-h .k{display:block;font-size:.75rem;font-weight:700;letter-spacing:.1em;text-transform:uppercase;color:var(--warn);margin-bottom:.35rem}
.pt-find-h h3{font-size:1.15rem;line-height:1.35}
.pt-find dl{display:grid;grid-template-columns:1fr 1fr}
.pt-find dl>div{padding:1.3rem 1.6rem;border-top:1px solid var(--border)}
.pt-find dl>div:nth-child(-n+2){border-top:0}
.pt-find dl>div:nth-child(odd){border-right:1px solid var(--border)}
.pt-find dt{font-size:.8rem;font-weight:700;color:var(--accent-green);margin-bottom:.3rem}
.pt-find dd{font-size:.96rem;line-height:1.65}
@media(max-width:640px){.pt-find dl{grid-template-columns:1fr}.pt-find dl>div:nth-child(2){border-top:1px solid var(--border)}.pt-find dl>div:nth-child(odd){border-right:0}}
@media(max-width:640px){
.cmp-wrap{overflow:visible}.cmp-wrap .cmp{min-width:0;display:block}
.cmp-wrap .cmp caption{display:block}.cmp-wrap .cmp thead{display:none}
.cmp-wrap .cmp tbody,.cmp-wrap .cmp tr,.cmp-wrap .cmp td,.cmp-wrap .cmp tbody th{display:block;width:100%}
.cmp-wrap .cmp tr{border:1px solid var(--border);border-radius:10px;overflow:hidden;margin-bottom:.9rem}
.cmp-wrap .cmp th,.cmp-wrap .cmp td{border:0;padding:.7rem 1rem}
.cmp-wrap .cmp td{border-top:1px solid var(--border);font-size:.94rem}
.cmp-wrap .cmp td::before{display:block;font-size:.8rem;font-weight:700;color:var(--accent-green)}
.cmp-wrap .cmp td:nth-child(2)::before{content:"Vulnerability scan"}
.cmp-wrap .cmp td:nth-child(3)::before{content:"Risk assessment"}
.cmp-wrap .cmp td:nth-child(4)::before{content:"Penetration test"}
}
</style>'''

LINKS = [
    (('An old supplier', 'login still works'), ('Close accounts', 'when people leave')),
    (('It has no second', 'sign-in step'), ('Two-step sign-in', 'on every account')),
    (('It can see more', 'than it needs'), ('Limit access', 'by role')),
    (('Payroll and client', 'files are open'), ('Lock down and log', 'sensitive files')),
]


def _box(x, y, w, h, lines, green=False):
    fill, stroke, col = ('#e8f4ef', '#2d6a4f', '#24573f') if green else ('#ffffff', '#c9c6c0', '#1a1917')
    t = ''.join(f'<text x="{x + w / 2:g}" y="{y + h / 2 - 5 + i * 20:g}" text-anchor="middle" font-size="14.5" font-weight="{600 if not green else 500}" fill="{col}">{s}</text>'
                for i, s in enumerate(lines))
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="8" fill="{fill}" stroke="{stroke}" stroke-width="1.25"/>{t}'


def _figure():
    label = 'Four small gaps join up into one way in, and fixing any one of them breaks the path'
    mk = lambda i: f'<defs><marker id="{i}" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0L10 5L0 10z" fill="#8a8780"/></marker></defs>'
    font = 'font-family="DM Sans, Arial, sans-serif"'
    cap = lambda x, y, s, c, a='middle': f'<text x="{x}" y="{y}" text-anchor="{a}" font-size="13" font-weight="600" fill="{c}">{s}</text>'
    # wide: four equal columns, 10px margins, 32px gaps
    w = [f'<svg class="pt-wide" viewBox="0 0 760 262" role="img" aria-label="{label}" {font}>', mk('ptw'),
         cap(380, 18, 'What the tester finds', '#77746d')]
    for i, (gap, fix) in enumerate(LINKS):
        x = 10 + i * 193
        w.append(_box(x, 34, 161, 78, gap))
        w.append(_box(x, 150, 161, 78, fix, True))
        w.append(f'<path d="M{x + 80.5} 150V114" stroke="#2d6a4f" stroke-width="1.5" stroke-dasharray="4 4"/>')
        if i < 3:
            w.append(f'<path d="M{x + 163} 73H{x + 191}" stroke="#8a8780" stroke-width="1.5" marker-end="url(#ptw)"/>')
    w.append(cap(380, 254, 'What closes it', '#2d6a4f') + '</svg>')
    # phone: the same four rows stacked, two equal columns
    p = [f'<svg class="pt-phone" viewBox="0 0 340 460" role="img" aria-label="{label}" {font}>', mk('ptp'),
         cap(82, 18, 'What the tester finds', '#77746d'), cap(258, 18, 'What closes it', '#2d6a4f')]
    for i, (gap, fix) in enumerate(LINKS):
        y = 34 + i * 108
        p.append(_box(2, y, 160, 78, gap))
        p.append(_box(178, y, 160, 78, fix, True))
        p.append(f'<path d="M162 {y + 39}H178" stroke="#2d6a4f" stroke-width="1.5" stroke-dasharray="4 4"/>')
        if i < 3:
            p.append(f'<path d="M82 {y + 80}V{y + 106}" stroke="#8a8780" stroke-width="1.5" marker-end="url(#ptp)"/>')
    p.append('</svg>')
    return (STYLE + '<figure class="pt-fig">' + ''.join(w) + ''.join(p)
            + '<figcaption>None of these gaps looks serious on its own. Together they are a way in. Fix any one and the path is broken.</figcaption></figure>')


FINDING = '''<section class="blk"><div class="wrap"><div class="narrow">
  <div class="label">What you receive</div>
  <h2 class="h2">What a finding looks like in the report</h2>
  <p class="intro">A report is only useful if you can act on it. Each finding should answer four questions in language a director can follow, with the technical detail behind it for your IT team. This is an invented example.</p>
  <div class="pt-find">
    <div class="pt-find-h"><span class="k">Example finding &middot; Fix first</span><h3>A former supplier&rsquo;s login still opens your file server</h3></div>
    <dl>
      <div><dt>What we found</dt><dd>An account set up for a supplier three years ago is still active, with a weak password and no second sign-in step.</dd></div>
      <div><dt>What it means for the business</dt><dd>Anyone who guesses or buys that password can read payroll and client files without setting off an alert.</dd></div>
      <div><dt>What to do about it</dt><dd>Close the account today. Then review every outside login, and require two-step sign-in on the ones you keep.</dd></div>
      <div><dt>How you know it is fixed</dt><dd>The tester tries the same route again. The report is updated to show the finding as closed, with the date.</dd></div>
    </dl>
  </div>
</div></div></section>
'''

PAGES = [dict(
    kind='service', slug='penetration-testing', noindex=True,
    service_name='Penetration Testing', card_kind='Cyber security service', card_title='Penetration Testing in Ireland',
    card_desc='What a penetration test covers, what you get back and when you need one.',
    eyebrow='Outsourced Cyber Security',
    trail=[('Outsourced Cyber Security', '/outsourced-cyber'), ('Penetration Testing', '/penetration-testing')],
    title="Penetration Testing Ireland | Dividend IT",
    meta="Penetration testing for businesses in Ireland and the UK. Independent testers try to break in, then show you what they reached and what to fix first.",
    h1="Penetration testing in Ireland: <em>find out if your defences work</em>",
    lead="A penetration test is a controlled break-in, carried out with your permission. Independent testers use the methods a criminal would, then show you what they reached, what it would mean for the business and what to fix first. We scope the test with you, help you act on the results and have the fixes checked.",
    glance=[('Best for', 'Owners who need proof, for themselves or for someone asking'),
            ('What can be tested', 'Networks, web applications, cloud, WiFi and people'),
            ('What you get', 'Ranked findings in plain English, clear fixes and a retest'),
            ('How often', 'Usually once a year, and after a major change')],
    problem_label='Why test',
    problem_h="You have paid for security. Does it work?",
    problem=[
        "Most owners cannot answer that. You have a firewall, antivirus and an IT provider who says everything is fine. It may well be. But nobody has tried the doors.",
        "Think of it like a financial audit. Your finance team keeps the books every day, and once a year someone independent checks them. A penetration test does the same job for your security.",
        "What testers find is often undramatic: a few small gaps that nobody has joined up. <strong>A good tester joins them up before a criminal does.</strong>"],
    figure=_figure(),
    included_h="Six types of penetration test",
    included_intro="You are unlikely to need all six. We start with what would hurt the business most, and test that first.",
    included=[
        ("External network", "What can someone on the internet see and get into? This covers remote access, exposed systems and weak sign-in. It is the usual place to start."),
        ("Internal network", "If one laptop or password were stolen, how far could someone get? This shows whether a small problem stays small."),
        ("Web applications and APIs", "Can a customer portal, online shop or booking system be tricked into showing one customer another customer&rsquo;s data?"),
        ("Cloud and Microsoft 365", "Are your email, files and cloud systems set up safely? One wrong setting can share far more than you intended."),
        ("WiFi", "Can someone in the car park reach your business systems? Is the guest network really separate?"),
        ("People and process", "Would a convincing email or phone call get a password or a payment out of your team? This is agreed with you first, and it is never about blaming staff.")],
    comparison=dict(
        label='Which one do you need?',
        heading='Penetration test, vulnerability scan or risk assessment?',
        intro="These three are often sold as if they were the same thing. They answer different questions.",
        caption='Vulnerability scan, risk assessment and penetration test compared',
        columns=['Vulnerability scan', 'Risk assessment', 'Penetration test'],
        rows=[
            ('The question it answers', 'Do we have known weak spots?', 'Where is the business most exposed?', 'Can someone actually get in?'),
            ('Who does it', 'Software, on a schedule', 'An adviser, with your team', 'A skilled, independent tester'),
            ('What you get', 'A list of known weaknesses', 'Gaps ranked by business impact, with a plan', 'Proof of what was reached, and how to close it'),
            ('When to use it', 'All year round', 'First, if you have never had a review', 'Once the basics are in place')],
        note='Never had a security review? Start with a <a href="/cyber-risk-assessment">cyber risk assessment</a>. A penetration test would mostly tell you what a review can find for less.'),
    steps_h="How a penetration test works",
    steps=[
        ("Agree the scope", "We agree what matters most, what will be tested and when, and what is off limits. You get a written scope and a price before you commit."),
        ("Test", "The testers do their work inside those limits. If they find something critical, you hear about it straight away."),
        ("Explain and fix", "We go through the findings with you in plain English. Your IT team or ours makes the fixes, in order of risk."),
        ("Retest", "The testers check that the fixes hold. You are left with a report you can show to anyone who asks.")],
    after_steps=FINDING,
    value_h="Proof is worth more than reassurance",
    value_intro="Sooner or later, someone outside the business will ask how you know your security works. A recent independent test, with the findings closed, is a strong answer.",
    value=[
        ("It helps you win and keep customers. ", "Larger customers and public tenders may ask suppliers for evidence of independent testing. Having it ready keeps the sale moving."),
        ("It puts your money in the right place. ", "You fix what a tester could really use against you, not what a salesperson says you need."),
        ("It protects the value you have built. ", "Whether you plan to keep the business, hand it on or sell it, a clean and recent report is one less question about what it is worth.")],
    fit=(["A customer, insurer, auditor or buyer has asked for one",
          "You have launched or changed a website, portal or application",
          "You have invested in security and want to know it works",
          "You are getting the business ready to sell or hand on"],
         ["You have never reviewed your security. Start with a <a href=\"/cyber-risk-assessment\">risk assessment</a>",
          "You only want an automated scan. That is a lighter, cheaper job",
          "You have nobody to make the fixes. Sort out <a href=\"/fully-managed-cyber\">managed security</a> first",
          "You think you are being attacked now. Go to our <a href=\"/been-hacked-first-24-hours\">first 24 hours guide</a>"]),
    faqs=[
        ("What is penetration testing?", "Penetration testing, or pen testing, is an authorised attempt to break into a business's systems using the methods a real attacker would use. The aim is to find the weaknesses and fix them before a criminal finds them."),
        ("How much does a penetration test cost in Ireland?", "It depends on what is tested. The main factors are the number of systems and applications, how complex they are and how deep the test goes, because most of the cost is the tester's time. One small external test costs far less than a full test of networks, applications and people. We agree the scope first and give you a price before any work begins."),
        ("How often should we have a penetration test?", "Once a year is common, plus another after a major change such as a new application, an office move or a new cloud platform. A test shows how things stood on the day, so it works alongside regular scanning and updates and does not replace them. Our <a href=\"/services\">Grow service level</a> includes a yearly independent test."),
        ("Will it disrupt the business?", "It should not. Timing and limits are agreed in writing, riskier techniques are kept away from live systems and you have a direct contact throughout. No test is completely free of risk, so we also agree what happens if something reacts unexpectedly."),
        ("Is penetration testing a legal requirement in Ireland?", "Not for most businesses. GDPR does not name penetration testing, but Article 32 does expect a process for regularly testing and evaluating your security. Financial firms covered by the EU's DORA rules have specific testing duties, and card payment rules (PCI DSS) can require a test depending on how you take payments. Customer contracts may ask for one too. Check your own obligations with your legal adviser."),
        ("Who carries out the test?", "Specialist testers who are independent of the people who run your IT day to day. That matters most if we manage your IT ourselves, because nobody should mark their own work."),
        ("How do I choose a penetration testing company?", "Ask five things. Are the testers independent of whoever runs your systems? What qualifications do they hold, such as CREST or OSCP? Is the scope in writing? Can they show you a sample report you can understand? Is a retest included in the price?")],
    related=['cyber-risk-assessment', 'cyber-risk-management', 'ma-cyber-due-diligence'],
    cta_h="Find out what a tester would find.",
    cta_p="Book a 20-minute call. We will talk through what needs testing and why, and tell you if something else should come first.",
)]
