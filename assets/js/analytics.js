// Google Analytics 4 with a cookie consent banner.
// Nothing is loaded from Google Analytics, and no cookie is set, until the visitor accepts.
// The banner shows everywhere, but tracking runs only on the live site.
(() => {
  const ID = 'G-999ZLX9JNJ';
  const LIVE_HOST = 'www.rushis.com';
  const KEY = 'analytics-consent'; // 'yes' or 'no', kept in localStorage

  const read = () => { try { return localStorage.getItem(KEY); } catch { return null; } };
  const save = value => { try { localStorage.setItem(KEY, value); } catch { /* ask again next time */ } };

  let loaded = false;
  function load() {
    if (loaded || location.hostname !== LIVE_HOST) return;
    loaded = true;
    const script = document.createElement('script');
    script.async = true;
    script.src = 'https://www.googletagmanager.com/gtag/js?id=' + ID;
    document.head.append(script);
    window.dataLayer = window.dataLayer || [];
    window.gtag = function () { window.dataLayer.push(arguments); };
    gtag('js', new Date());
    gtag('config', ID);
  }

  function clearCookies() {
    const domains = ['', '; domain=' + location.hostname, '; domain=.' + location.hostname.replace(/^www\./, '')];
    for (const cookie of document.cookie.split('; ')) {
      const name = cookie.split('=')[0];
      if (/^_ga(_|$)/.test(name)) for (const d of domains) document.cookie = name + '=; max-age=0; path=/' + d;
    }
  }

  function choose(value) {
    save(value);
    document.getElementById('consent-banner')?.remove();
    window['ga-disable-' + ID] = value !== 'yes'; // also stops tracking that had already started
    if (value === 'yes') return load();
    clearCookies();
  }

  function ask() {
    if (document.getElementById('consent-banner')) return;
    const host = document.createElement('div');
    host.id = 'consent-banner';
    // Shadow DOM: the same banner looks right on the blog, the portfolio and the games.
    host.attachShadow({ mode: 'open' }).innerHTML = `
      <style>
        section{position:fixed;inset:auto 0 0;z-index:2147483647;box-sizing:border-box;display:flex;flex-wrap:wrap;align-items:center;justify-content:center;gap:12px 24px;padding:16px 20px;background:#3e3e42;color:#fff;border-top:4px solid #79b69d;font:15px/1.5 "Open Sans",system-ui,sans-serif;text-align:left}
        p{margin:0;max-width:620px}a{color:#fff}div{display:flex;gap:12px}
        button{font:inherit;font-weight:600;min-width:104px;padding:9px 18px;border:2px solid #fff;border-radius:4px;background:#fff;color:#3e3e42;cursor:pointer}
        button:hover{background:#dcebe4}button:focus-visible,a:focus-visible{outline:3px solid #79b69d;outline-offset:2px}
      </style>
      <section aria-label="Cookie consent">
        <p>May I use Google Analytics cookies to see which posts get read? The site works the same either way. <a href="/privacy/">Privacy</a></p>
        <div><button type="button" value="no">Decline</button><button type="button" value="yes">Accept</button></div>
      </section>`;
    host.shadowRoot.addEventListener('click', e => { if (e.target.value) choose(e.target.value); });
    document.body.append(host);
  }

  // Any element with data-cookie-settings reopens the banner.
  document.addEventListener('click', e => { if (e.target.closest?.('[data-cookie-settings]')) ask(); });

  const consent = read();
  if (consent === 'yes') load();
  else {
    clearCookies(); // left over from before the banner existed
    if (consent !== 'no') ask();
  }
})();
