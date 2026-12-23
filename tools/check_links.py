#!/usr/bin/env python3
"""Check every internal link, image, script and stylesheet in _site. Usage: python3 tools/check_links.py"""
import collections, concurrent.futures, os, sys
import urllib.parse as up
from html.parser import HTMLParser

SITE = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), '_site')

class Links(HTMLParser):
    def __init__(self): super().__init__(); self.out = set()
    def handle_starttag(self, tag, attrs):
        for k, v in attrs:
            if k in ('href', 'src') and v: self.out.add(v.strip())

def check(path):
    rel = '/' + os.path.relpath(path, SITE)
    p = Links(); p.feed(open(path, encoding='utf-8', errors='replace').read())
    bad = []
    for u in p.out:
        try: a = up.urlparse(up.urljoin('https://www.rushis.com' + up.quote(rel), u))
        except ValueError: bad.append((u, rel)); continue
        if a.scheme not in ('http', 'https') or a.netloc not in ('www.rushis.com', 'rushis.com'): continue
        f = SITE + up.unquote(a.path)
        ok = os.path.isfile(f + ('index.html' if f.endswith('/') else '')) or os.path.isfile(f + '/index.html') or os.path.isfile(f + '.html')
        if not ok: bad.append((u, rel))
    return bad

if __name__ == '__main__':
    files = [os.path.join(d, f) for d, _, fs in os.walk(SITE) for f in fs if f.endswith(('.html', '.htm'))]
    bad = collections.defaultdict(list)
    with concurrent.futures.ProcessPoolExecutor(4) as ex:
        for r in ex.map(check, files, chunksize=100):
            for u, page in r: bad[u].append(page)
    for u, pages in sorted(bad.items()): print('BROKEN', u, '<-', pages[0], '(+%d more)' % (len(pages) - 1) if len(pages) > 1 else '')
    print('%d pages checked, %d broken internal targets' % (len(files), len(bad)))
    sys.exit(bool(bad))
