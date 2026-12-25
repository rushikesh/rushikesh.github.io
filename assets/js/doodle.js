---
layout: null
sitemap: false
---
// Header doodles. Edit _data/doodles.yml to add or change one.
(() => {
  const doodles = {{ site.data.doodles | jsonify }};
  const FRAME_MS = 450, PLAY_MS = 5000;

  // Uses the visitor's own date, so a doodle starts at their midnight.
  const now = new Date(), two = n => String(n).padStart(2, '0');
  const day = `${two(now.getMonth() + 1)}-${two(now.getDate())}`, full = `${now.getFullYear()}-${day}`;
  const wanted = new URLSearchParams(location.search).get('doodle');
  const doodle = doodles.find(d => d.id === wanted) || doodles.find(d => d.dates.includes(day) || d.dates.includes(full));
  const box = document.getElementById('doodle');
  if (!doodle || !box) return;

  const art = box.querySelector('pre'), link = box.querySelector('a'), last = doodle.art.length - 1;
  art.textContent = doodle.art[last];
  art.style.color = doodle.color;
  // Fixed to the widest frame, so the text beside it never moves.
  art.style.width = Math.max(...doodle.art.join('\n').split('\n').map(line => line.length)) + 'ch';
  link.textContent = doodle.title;
  link.href = doodle.link;
  box.querySelector('span').textContent = doodle.text;
  box.hidden = false;

  // Plays for a few seconds, then rests on the last frame. Pointing at it plays it again.
  const still = matchMedia('(prefers-reduced-motion: reduce)');
  let timer = 0;
  const play = () => {
    if (timer || still.matches || !last) return;
    let shown = 0;
    const total = Math.ceil(PLAY_MS / FRAME_MS / (last + 1)) * (last + 1);
    timer = setInterval(() => {
      if (still.matches) shown = total;
      art.textContent = doodle.art[shown < total ? shown % (last + 1) : last];
      if (++shown >= total) { clearInterval(timer); timer = 0; }
    }, FRAME_MS);
  };
  play();
  box.addEventListener('pointerenter', play);
  box.addEventListener('focusin', play);
})();
