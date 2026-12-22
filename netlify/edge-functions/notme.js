// /notme       stop counting this browser in Google Analytics and HubSpot
// /notme?off=1 count it again
// The cookie is set here, not by a script, because Safari deletes script-set
// storage after 7 days. The check itself is in _shell/analytics.html.
export default async (request) => {
  const off = new URL(request.url).searchParams.has('off');
  const age = off ? 0 : 34560000; // 400 days, the longest browsers allow
  const title = off ? 'This browser is being counted again' : 'Done. This browser is no longer counted';
  const text = off
    ? 'Visits from this browser will show in the website reports.'
    : 'Visits from this browser stay out of the website reports. You can close this page.';
  const other = off ? '<a href="/notme">Stop counting this browser</a>' : '<a href="/notme?off=1">Undo</a>';
  const store = off
    ? "localStorage.removeItem('ddit_optout');localStorage.removeItem('ddit_notme_at')"
    : "localStorage.setItem('ddit_optout','1');localStorage.setItem('ddit_notme_at',String(Date.now()))";
  const html = `<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex">
<title>${title}</title>
<style>
body{margin:0;min-height:100vh;display:grid;place-items:center;font:18px/1.5 system-ui,sans-serif;color:#1c2b24;background:#f7f6f2;text-align:center}
main{padding:24px;max-width:480px}
h1{font-size:28px;line-height:1.25;margin:0 0 12px}
a{color:#2d6a4f}
</style>
</head>
<body>
<main><h1>${title}</h1><p>${text}</p><p>${other}</p></main>
<script>try{${store}}catch(e){}</script>
</body>
</html>`;
  return new Response(html, {
    headers: {
      'content-type': 'text/html; charset=utf-8',
      'cache-control': 'no-store',
      'x-robots-tag': 'noindex',
      'set-cookie': `ddit_notme=1; Path=/; Max-Age=${age}; Secure; SameSite=Lax`,
    },
  });
};

export const config = { path: '/notme' };
