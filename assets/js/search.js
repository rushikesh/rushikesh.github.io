(async () => {
  const src = document.currentScript.dataset.index;
  const query = (new URLSearchParams(location.search).get('q') || '').trim();
  const status = document.getElementById('status'), list = document.getElementById('results');
  document.getElementById('q').value = query;
  if (!query) return;
  status.textContent = 'Searching…';
  try {
    const words = query.toLowerCase().split(/\s+/);
    const hits = (await (await fetch(src)).json()).map(p => {
      const t = p.t.toLowerCase(), g = p.g.toLowerCase(), x = p.x.toLowerCase();
      let score = 0;
      for (const w of words) {
        const s = (t.includes(w) ? 10 : 0) + (g.includes(w) ? 4 : 0) + (x.includes(w) ? 1 : 0);
        if (!s) return null;
        score += s;
      }
      return { p, score };
    }).filter(Boolean).sort((a, b) => b.score - a.score);
    status.textContent = `${hits.length} result${hits.length === 1 ? '' : 's'} for “${query}”`;
    for (const { p } of hits) {
      const li = document.createElement('li'), a = document.createElement('a'), d = document.createElement('small');
      a.href = p.u; a.textContent = p.t; d.textContent = ' ' + p.d;
      li.append(a, d); list.append(li);
    }
  } catch { status.textContent = 'Search could not load. Please try again.'; }
})();
