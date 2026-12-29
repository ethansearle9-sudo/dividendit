# dividendit.com

Static site on Netlify. Every page shares one shell: nav, footer, CSS and JS.

## Change the nav or footer
Edit `_shell/nav.html` or `_shell/footer.html` (styles in `assets/site.css`, behaviour in `assets/site.js`).
Netlify runs `node tools/shell.js` on every deploy, which copies the shell into every page.
Run it locally before committing so the files in the repo match the live site.

## Service pages, articles and the insights hub
These are written as plain content in `tools/content/*.py` and turned into pages by the builder,
so every one has the same layout, schema and tracking. Styles are in `assets/page.css`.

    python3 tools/build_pages.py   # rebuild the pages from the content files
    node tools/shell.js            # drop in the shared nav and footer
    python3 tools/sitemap.py SLUG  # rebuild sitemap.xml, stamping SLUG as updated today
    python3 tools/llms.py          # rebuild llms.txt (the site map for AI assistants) from the sitemap

To add an article or service page, add an entry to the right content file (copy an existing one),
run the three commands and commit. Do not edit the generated `.html` for these pages by hand:
the next build overwrites it. To list a new article on `/insights`, add its slug in `tools/content/z_insights.py`.

## One-off pages
1. Copy `_template.html` to `new-page.html`.
2. Fill in the CAPS placeholders and the content inside `<main>`.
3. Remove the `noindex` line, then run `python3 tools/sitemap.py new-page`.

Never edit content between `<!-- shell:... -->` markers inside a page; it is overwritten on deploy.

Before building, make sure the clone has history (`git fetch --depth=1000 origin main` on a shallow
clone): byline dates come from git, and a shallow clone stamps every page with today's date.

## Forms
Every form that posts to Formspree is covered by the spam trap in `assets/site.js`: a hidden
`_gotcha` field plus a three-second minimum. Nothing to add per form.

## Own visits
Open `https://dividendit.com/notme` once in each browser that should not be counted. Google Analytics and
HubSpot then ignore it, wherever it connects from. `/notme?off=1` undoes it.
Deploy previews and automated browsers are never counted.

To test a tracked link from an excluded browser, add `testvisit=1` to it: that one page is
counted, and pages opened from it are not.

The check is `_shell/analytics.html`, which `tools/shell.js` puts into every page on deploy. The lasting cookie is
set by `netlify/edge-functions/notme.js`, because Safari deletes anything a script stores after 7 days.

## Housekeeping
- Retired URLs are redirected in `netlify.toml`.
- Old drafts and previews (`v1`, `v2`, `v3`, `old-*`, `*-preview`) carry a `noindex` tag and are not in the sitemap.
