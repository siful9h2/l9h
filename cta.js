/* Lead box A/B test (owner request 2026-12-14). A small box slides into the corner and invites the visitor
   to get in touch. Visitors are split at random, once, into two groups and keep their group:
     A = shown after the visitor has scrolled about halfway down the page
     B = shown after 45 seconds on the page
   Shown at most once every 7 days per visitor, never while the cookie notice is open, never on the contact
   section itself. Google Analytics events: cta_shown, cta_click, cta_close and, on the thank-you page after a
   click, cta_lead - each with cta_variant (A/B) and cta_type (martial / international / general). */
(function () {
  if (navigator.webdriver) return; // language-page builder: keep the box hidden in the saved copies
  var box = document.getElementById('cta-box');
  function get(k) { try { return localStorage.getItem(k); } catch (e) { return null; } }
  function set(k, v) { try { localStorage.setItem(k, v); } catch (e) {} }
  var variant = get('l9h-cta-variant');
  if (variant !== 'A' && variant !== 'B') { variant = Math.random() < 0.5 ? 'A' : 'B'; set('l9h-cta-variant', variant); }
  function ev(name, type) { if (window.gtag) gtag('event', name, { cta_variant: variant, cta_type: type || '' }); }
  if (/thank-you/.test(location.pathname) && get('l9h-cta-clicked')) { ev('cta_lead', get('l9h-cta-clicked')); try { localStorage.removeItem('l9h-cta-clicked'); } catch (e) {} return; }
  if (!box) return;
  var type = box.getAttribute('data-cta') || 'general';
  var last = parseInt(get('l9h-cta-last') || '0', 10);
  if (Date.now() - last < 7 * 864e5) return;
  var shown = false;
  function cookieOpen() { var c = document.getElementById('cookie-notice'); return c && !c.hidden; }
  function show() {
    if (shown) return;
    if (cookieOpen()) { setTimeout(show, 3000); return; }
    shown = true; set('l9h-cta-last', String(Date.now()));
    var css = document.createElement('style');
    css.textContent = '#cta-box{position:fixed;right:1rem;bottom:1rem;z-index:9998;width:min(320px,calc(100vw - 2rem));background:#14110c;color:#f7f3ea;' +
      'border:1px solid rgba(217,168,63,.55);box-shadow:0 8px 30px rgba(0,0,0,.45);padding:1.1rem 1.2rem 1.2rem;font-size:.95rem;line-height:1.5;' +
      'transform:translateY(130%);transition:transform .5s ease}#cta-box.in{transform:none}' +
      '#cta-box p{margin:0 1.4rem .8rem 0}#cta-box .cta-b{display:inline-block;background:#d9a83f;color:#14110c;text-decoration:none;font-size:.78rem;' +
      'letter-spacing:.12em;text-transform:uppercase;padding:.6rem 1rem}#cta-box .cta-x{position:absolute;top:.3rem;right:.5rem;background:none;border:0;' +
      'color:#f2d488;font-size:1.4rem;line-height:1;cursor:pointer;padding:.3rem}';
    document.head.appendChild(css);
    box.hidden = false; requestAnimationFrame(function () { requestAnimationFrame(function () { box.classList.add('in'); }); });
    ev('cta_shown', type);
  }
  box.querySelector('.cta-x').addEventListener('click', function () { box.hidden = true; ev('cta_close', type); });
  box.querySelector('.cta-b').addEventListener('click', function () { set('l9h-cta-clicked', type); ev('cta_click', type); });
  if (variant === 'B') { setTimeout(show, 45000); return; }
  function onScroll() {
    var h = document.documentElement.scrollHeight - innerHeight;
    if (h > 0 && scrollY / h >= 0.5) { removeEventListener('scroll', onScroll); show(); }
  }
  addEventListener('scroll', onScroll, { passive: true });
})();
