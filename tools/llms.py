#!/usr/bin/env python3
"""Rebuild llms.txt: a plain-text map of the site for AI assistants.

llms.txt (llmstxt.org) gives ChatGPT, Claude, Perplexity and similar tools a
short, clean summary of who we are and which pages answer which questions,
without them having to parse navigation and scripts. It lists every page in
sitemap.xml with its title and meta description, grouped by type.

Run after tools/sitemap.py:  python3 tools/llms.py
"""
import html, pathlib, re

ROOT = pathlib.Path(__file__).resolve().parent.parent
SITE = 'https://dividendit.com'
# Live pages we deliberately do not point AI assistants at.
SKIP = set()

GROUPS = [
    ('Tools', lambda s: 'calculator' in s),
    ('Where we work', lambda s: s.startswith('it-support-') and s.split('it-support-')[1] in
        ('dublin', 'limerick', 'galway', 'shannon', 'ennis-shannon', 'winchester', 'london', 'edinburgh')),
    ('Industries', lambda s: s.startswith('it-support-')),
    ('Owner guides and research', lambda s: s in (
        'guide', 'exit-value', 'succession', 'startup-survival', 'own-vs-rent-compute', 'true-cost',
        'cyber-risk', 'how-to-value-a-business-ireland', 'increase-business-value-before-selling',
        'do-i-need-an-it-manager', 'cyber-security-tips-small-business-ireland', 'outsourced-it-cost', 'insights')),
    ('Cyber incidents and fraud', lambda s: s in (
        'been-hacked-first-24-hours', 'signs-your-business-has-been-hacked', 'invoice-fraud',
        'how-to-spot-a-phishing-email', 'email-interception-man-in-the-middle', 'cyber-insurance')),
    ('Company', lambda s: s in ('', 'about', 'contact', 'services', 'who-we-serve', 'where-we-work', 'privacy')),
    ('Services', lambda s: True),
]

def meta(f):
    s = f.read_text(encoding='utf-8')
    t = re.search(r'<title>([^<]*)</title>', s)
    d = re.search(r'<meta name="description" content="([^"]*)"', s)
    title = html.unescape(t.group(1)).replace(' | Dividend IT', '').replace(' — Dividend IT', '').strip() if t else f.stem
    return title, html.unescape(d.group(1)).strip() if d else ''

locs = re.findall(r'<loc>([^<]+)</loc>', (ROOT / 'sitemap.xml').read_text())
buckets = {g: [] for g, _ in GROUPS}
for loc in locs:
    slug = loc[len(SITE):].strip('/')
    f = ROOT / ((slug or 'index') + '.html')
    if not f.exists() or slug in SKIP:
        continue
    for g, test in GROUPS:
        if test(slug):
            buckets[g].append((loc, *meta(f)))
            break

out = ['# Dividend IT', '',
       '> Outsourced IT support and cyber security for business owners and shareholders of companies '
       'with six or more people, in Ireland (Dublin, Limerick, Galway, Ennis and Shannon) and the UK '
       '(London, Edinburgh, and Winchester and Hampshire). Founded by Ethan Searle. Written for '
       'the person who signs the cheque: what technology costs, what it risks, and what it does to the '
       'value of the business.', '',
       'Contact: info@dividendit.com. Book a 20-minute call: https://calendly.com/dividendit/an-honest-read-on-your-it', '']
for g, _ in GROUPS:
    if buckets[g]:
        out.append(f'## {g}')
        out.append('')
        for loc, t, d in sorted(buckets[g], key=lambda r: r[1]):
            out.append(f'- [{t}]({loc}): {d}' if d else f'- [{t}]({loc})')
        out.append('')
(ROOT / 'llms.txt').write_text('\n'.join(out), encoding='utf-8')
print(f'llms.txt: {sum(len(v) for v in buckets.values())} pages')
