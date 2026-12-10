/* Dividend IT site shell: nav behaviour. Shared by every page. */
(function(){
  /* Clean up nav-closing on page restore (back/forward cache) */
  window.addEventListener('pageshow', function(){
    document.querySelectorAll('.nav-dd.nav-closing').forEach(function(el){
      el.classList.remove('nav-closing');
    });
  });
  /* Close mega menu when a link inside it is clicked */
  document.querySelectorAll('.nav-mega-menu a').forEach(function(a){
    a.addEventListener('click', function(){
      var dd = this.closest('.nav-dd');
      if(dd){
        dd.classList.add('nav-closing');
        setTimeout(function(){ dd.classList.remove('nav-closing'); }, 800);
      }
    });
  });
  /* Hamburger toggle */
  var toggle = document.querySelector('.nav-toggle');
  var links  = document.querySelector('.nav-links');
  if(toggle) toggle.addEventListener('click', function(){
    toggle.classList.toggle('open');
    links.classList.toggle('open');
    toggle.setAttribute('aria-expanded', links.classList.contains('open'));
  });
})();
/* dd-convtrack-v1 — conversion tracking, delegated.
   Every Calendly and mailto link on the site fires an event, including links
   added later. Links that already carry an inline trackEvent handler keep it
   (their hand-written `location` label is better) and are skipped here, so
   nothing is counted twice. */
(function(){
  function clean(t){ return (t || '').replace(/\s+/g, ' ').trim().slice(0, 48); }
  function label(el){
    /* A readable location in GA4, so a click can be traced to a place on the page. */
    if (el.closest('nav, .nav-links, .nav-cta, header')) return 'nav';
    if (el.closest('footer')) return 'footer';
    var s = el.closest('section, .cta-band, .xlinks, .blk');
    if (s) {
      if (s.id) return s.id;
      var c = (s.className || '').toString().trim().split(/\s+/)[0];
      var h = s.querySelector('h1, h2, h3');
      if (h && clean(h.textContent)) return (c ? c + ':' : '') + clean(h.textContent);
      if (c) return c;
    }
    /* No section wrapper: use the nearest heading above the link. */
    var all = Array.prototype.slice.call(document.querySelectorAll('h1,h2,h3,a'));
    var i = all.indexOf(el);
    for (var j = i - 1; j >= 0; j--) {
      if (/^H[123]$/.test(all[j].tagName) && clean(all[j].textContent)) return clean(all[j].textContent);
    }
    return 'body';
  }
  function pageId(){
    var p = location.pathname.replace(/\.html$/, '').replace(/^\//, '');
    return p === '' ? 'home' : p;
  }
  document.addEventListener('click', function(e){
    var a = e.target && e.target.closest ? e.target.closest('a[href]') : null;
    if (!a) return;
    var href = a.getAttribute('href') || '';
    /* Already instrumented inline — leave it alone, don't double-count. */
    var inline = a.getAttribute('onclick') || '';
    try {
      if (href.indexOf('calendly.com') !== -1) {
        if (inline.indexOf('book_call_click') !== -1) return;
        gtag('event', 'book_call_click', {
          page_id: pageId(),
          location: label(a),
          button_label: (a.textContent || '').trim().slice(0, 48)
        });
      } else if (href.slice(0, 7) === 'mailto:') {
        if (inline.indexOf('trackEvent') !== -1) return;
        gtag('event', 'email_click', {
          page_id: pageId(),
          location: label(a)
        });
      }
    } catch (err) {}
  }, true);
})();
/*dd-drill-v1*/
(function(){
  function isMobile(){ return window.innerWidth <= 960; }
  /* Hamburger: rebind cleanly */
  var oldT = document.querySelector('.nav-toggle');
  if (oldT) {
    var t = oldT.cloneNode(true); oldT.replaceWith(t);
    var links = document.querySelector('.nav-links');
    t.addEventListener('click', function(){
      var open = links.classList.toggle('open');
      t.classList.toggle('open', open);
      t.setAttribute('aria-expanded', open ? 'true' : 'false');
    });
  }
  /* Level 1: dropdown triggers */
  document.querySelectorAll('.nav-dd-trigger').forEach(function(old){
    var el = old.cloneNode(true); old.replaceWith(el);
    el.addEventListener('click', function(e){
      if (!isMobile()) return;
      e.preventDefault();
      var dd = el.parentElement;
      var was = dd.classList.contains('open');
      document.querySelectorAll('.nav-dd.open').forEach(function(d){ d.classList.remove('open'); });
      if (!was) dd.classList.add('open');
    });
  });
  /* Level 2: mega column headings drill down on mobile */
  document.querySelectorAll('.nav-mega-col > .nav-mega-label').forEach(function(old){
    var el = old.cloneNode(true); old.replaceWith(el);
    el.addEventListener('click', function(e){
      if (!isMobile()) return;
      e.preventDefault();
      el.parentElement.classList.toggle('open');
    });
  });
})();

/* Spam trap for every form that posts to Formspree.
   Bots fill every field and submit within a second or two; people do neither.
   1. A hidden "_gotcha" field is added to every form. People never see it.
   2. If it has been filled, or the form is sent less than 3 seconds after the
      page loaded, the submission is dropped here and the bot is shown the
      normal "thanks" message, so it has no reason to try again.
   3. Otherwise the field is passed on, and Formspree drops anything where it
      is filled in as a second check.
   It wraps fetch rather than editing each page, so the nine hand-built forms
   and any added later are all covered. */
(function(){
  var start = Date.now(), lastForm = null;
  function addTrap(f){
    if (f.querySelector('input[name="_gotcha"]')) return;
    var w = document.createElement('div');
    w.setAttribute('aria-hidden', 'true');
    w.style.cssText = 'position:absolute;left:-10000px;top:auto;width:1px;height:1px;overflow:hidden';
    w.innerHTML = '<label>Leave this empty<input type="text" name="_gotcha" tabindex="-1" autocomplete="off"></label>';
    f.appendChild(w);
  }
  document.querySelectorAll('form').forEach(addTrap);
  document.addEventListener('submit', function(e){ lastForm = e.target; }, true);
  var realFetch = window.fetch;
  if (!realFetch) return;
  window.fetch = function(url, opts){
    try {
      if (typeof url === 'string' && url.indexOf('formspree.io') > -1) {
        var trap = lastForm && lastForm.querySelector('input[name="_gotcha"]');
        var filled = trap && trap.value;
        if (filled || Date.now() - start < 3000) {
          return Promise.resolve(new Response('{"ok":true}', {status: 200, headers: {'Content-Type': 'application/json'}}));
        }
        if (opts && typeof opts.body === 'string' && opts.body.charAt(0) === '{') {
          var b = JSON.parse(opts.body); b._gotcha = ''; opts.body = JSON.stringify(b);
        }
      }
    } catch (x) {}
    return realFetch.apply(this, arguments);
  };
})();
