/* Cookie notice for visitors in Europe (EU/EEA, UK, Switzerland), owner request 2026-12-14.
   Google Analytics starts with analytics cookies OFF for these visitors (consent mode in each page's <head>).
   This shows a small notice only to visitors whose time zone is in Europe and who haven't chosen yet;
   "Accept" turns analytics cookies on, "Decline" keeps them off. The choice is remembered on this device. */
(function () {
  if (navigator.webdriver) return; // the language-page builder renders pages in a headless browser: leave the notice hidden there
  var KEY = 'l9h-consent';
  function stored() { try { return localStorage.getItem(KEY); } catch (e) { return null; } }
  function save(v) { try { localStorage.setItem(KEY, v); } catch (e) {} }
  function grant() { if (window.gtag) gtag('consent', 'update', { analytics_storage: 'granted' }); }
  var choice = stored();
  if (choice === 'accept') { grant(); return; }
  if (choice === 'decline') return;
  var tz = '';
  try { tz = Intl.DateTimeFormat().resolvedOptions().timeZone || ''; } catch (e) {}
  var europe = /^Europe\//.test(tz) || /^Atlantic\/(Reykjavik|Canary|Madeira|Azores|Faroe)$/.test(tz);
  if (!europe) return;
  var box = document.getElementById('cookie-notice');
  if (!box) return;
  var css = document.createElement('style');
  css.textContent = '#cookie-notice{position:fixed;left:1rem;right:1rem;bottom:1rem;z-index:9999;max-width:560px;margin:0 auto;' +
    'background:#14110c;color:#f7f3ea;border:1px solid rgba(217,168,63,.55);box-shadow:0 8px 30px rgba(0,0,0,.45);' +
    'padding:1rem 1.2rem;font-size:.9rem;line-height:1.5;display:flex;flex-wrap:wrap;align-items:center;gap:.6rem 1rem}' +
    '#cookie-notice p{margin:0;flex:1 1 260px}' +
    '#cookie-notice button{font:inherit;font-size:.78rem;letter-spacing:.12em;text-transform:uppercase;cursor:pointer;padding:.55rem 1rem;border:1px solid #d9a83f}' +
    '#cookie-notice [data-consent=accept]{background:#d9a83f;color:#14110c}' +
    '#cookie-notice [data-consent=decline]{background:transparent;color:#f2d488}';
  document.head.appendChild(css);
  box.hidden = false;
  box.addEventListener('click', function (e) {
    var b = e.target.closest('[data-consent]'); if (!b) return;
    var v = b.getAttribute('data-consent'); save(v); if (v === 'accept') grant(); box.hidden = true;
  });
})();
