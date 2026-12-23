// Google Analytics 4. Runs only on the live site, so local previews are not counted.
if (location.hostname === 'www.rushis.com') {
  const id = 'G-999ZLX9JNJ';
  const script = document.createElement('script');
  script.async = true;
  script.src = 'https://www.googletagmanager.com/gtag/js?id=' + id;
  document.head.append(script);
  window.dataLayer = window.dataLayer || [];
  window.gtag = function () { window.dataLayer.push(arguments); };
  gtag('js', new Date());
  gtag('config', id);
}
