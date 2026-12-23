#!/usr/bin/env python3
"""Convert the WordPress export (rushis.xml) into Jekyll content.

    python3 tools/wp_import.py rushis.xml

Standard library only. Writes:
  _posts/YYYY-MM-DD-slug.html        one per published post
  _data/comments/<slug>.json         approved comments (no emails / IP addresses)
  _data/tag_slugs.json               tag name -> WordPress slug, where Jekyll would differ
WARNING: re-running overwrites files in _posts that came from WordPress.
"""
import html, json, os, re, sys, unicodedata
import urllib.parse as up
import xml.etree.ElementTree as ET

WP = '{http://wordpress.org/export/1.2/}'
CONTENT = '{http://purl.org/rss/1.0/modules/content/}encoded'
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

LANGS = {'html4strict': 'html', 'dos': 'batchfile', 'reg': 'ini', 'text': 'plaintext'}
BLOCKS = ('table|thead|tfoot|caption|col|colgroup|tbody|tr|td|th|div|dl|dd|dt|ul|ol|li|pre|form|map|area|'
          'blockquote|address|style|p|h[1-6]|hr|fieldset|legend|section|article|aside|hgroup|header|'
          'footer|nav|figure|figcaption|details|menu|summary')


def wpautop(text):
    """Port of WordPress' wpautop(): turn blank lines into <p> and newlines into <br />."""
    if not text.strip():
        return ''
    text += '\n'
    text = re.sub(r'<br\s*/?>\s*<br\s*/?>', '\n\n', text)
    text = re.sub(r'(<(?:%s)[\s/>])' % BLOCKS, r'\n\n\1', text)
    text = re.sub(r'(</(?:%s)>)' % BLOCKS, r'\1\n\n', text)
    text = re.sub(r'(<hr\s*?/?>)', r'\1\n\n', text)
    text = text.replace('\r\n', '\n').replace('\r', '\n')
    # newlines inside a tag must not become <br />
    text = re.sub(r'<[a-zA-Z/!][^<>]*>', lambda m: m.group(0).replace('\n', ' '), text)
    if '<option' in text:
        text = re.sub(r'\s*<option', '<option', text)
        text = re.sub(r'</option>\s*', '</option>', text)
    if '</object>' in text:
        text = re.sub(r'(<object[^>]*>)\s*', r'\1', text)
        text = re.sub(r'\s*</object>', '</object>', text)
        text = re.sub(r'\s*(</?(?:param|embed)[^>]*>)\s*', r'\1', text)
    text = re.sub(r'\n\n+', '\n\n', text)
    text = ''.join('<p>' + p.strip('\n') + '</p>\n' for p in re.split(r'\n\s*\n', text) if p.strip())
    B = BLOCKS
    text = re.sub(r'<p>\s*</p>', '', text)
    text = re.sub(r'<p>([^<]+)</(div|address|form)>', r'<p>\1</p></\2>', text)
    text = re.sub(r'<p>\s*(</?(?:%s)(?:\s[^>]*|/)?>)\s*</p>' % B, r'\1', text)
    text = re.sub(r'<p>(<li.+?)</p>', r'\1', text)
    text = re.sub(r'(?i)<p><blockquote([^>]*)>', r'<blockquote\1><p>', text)
    text = text.replace('</blockquote></p>', '</p></blockquote>')
    text = re.sub(r'<p>\s*(</?(?:%s)(?:\s[^>]*|/)?>)' % B, r'\1', text)
    text = re.sub(r'(</?(?:%s)(?:\s[^>]*|/)?>)\s*</p>' % B, r'\1', text)
    text = re.sub(r'(?s)<(script|style|svg|math).*?</\1>', lambda m: m.group(0).replace('\n', '\x01'), text)
    text = re.sub(r'<br>|<br/>', '<br />', text)
    text = re.sub(r'(?<!<br />)\s*\n', '<br />\n', text)
    text = text.replace('\x01', '\n')
    text = re.sub(r'(</?(?:%s)(?:\s[^>]*|/)?>)\s*<br />' % B, r'\1', text)
    text = re.sub(r'<br />(\s*</?(?:p|li|div|dl|dd|dt|th|pre|td|ul|ol)[^>]*>)', r'\1', text)
    return re.sub(r'\n</p>$', '</p>', text)


def video_iframe(src):
    return ('<div class="video"><iframe src="%s" title="Embedded video" loading="lazy" '
            'referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe></div>' % html.escape(src, True))


def video_src(url):
    """Return a modern player URL for a YouTube / Vimeo URL (including old Flash ones), or None."""
    url = html.unescape(url)
    m = re.search(r'youtube\.com/p/([0-9A-F]{16})', url)
    if m:
        return 'https://www.youtube.com/embed/videoseries?list=PL' + m.group(1)
    m = re.search(r'(?:youtube(?:-nocookie)?\.com/(?:v/|embed/|watch\?(?:[^"\s]*&)?v=)|youtu\.be/)([\w-]{11})', url)
    if m:
        lst = re.search(r'[?&]list=([\w-]+)', url)
        start = re.search(r'[?&#](?:start|t)=(\d+)', url)
        q = '&'.join(x for x in ('list=' + lst.group(1) if lst else '', 'start=' + start.group(1) if start else '') if x)
        return 'https://www.youtube.com/embed/%s%s' % (m.group(1), '?' + q if q else '')
    m = re.search(r'vimeo\.com/(?:moogaloop\.swf\?(?:[^"\s]*&)?clip_id=|video/)?(\d+)', url)
    return 'https://player.vimeo.com/video/' + m.group(1) if m else None


def flash(m):
    """Browsers dropped Flash in 2021: swap the old player for a modern one, or say it is gone."""
    block = m.group(0)
    srcs = re.findall(r'(?:src|value|data)=["\'](https?://[^"\']+)', block)
    for s in srcs:
        if video_src(s):
            return video_iframe(video_src(s))
    link = ' (<a href="%s">original source</a>)' % srcs[0] if srcs else ''
    return '<p class="gone">This Flash embed can no longer be played in browsers%s.</p>' % link


def caption(m):
    attrs, inner = m.group(1), m.group(2)
    get = lambda k: (re.search(r'%s="([^"]*)"' % k, attrs) or [None, ''])[1]
    img = re.match(r'(?s)\s*((?:<a [^>]*>)?\s*<img[^>]*>\s*(?:</a>)?)(.*)', inner)
    pic, text = (img.group(1), img.group(2).strip()) if img else (inner, '')
    return '<figure class="wp-caption %s">%s<figcaption>%s</figcaption></figure>' % (
        get('align') or 'alignnone', pic, get('caption') or text)


# Links that were already broken in the original posts: (find, replace)
LINK_FIXES = [
    ('href="www.ubuntu.com', 'href="https://www.ubuntu.com'),
    ('href=" /time/specials/', 'href="http://www.time.com/time/specials/'),
    # The Images section was dropped, and the portfolio moved.
    ('<a href="//rushis.com/wp-content/gallery/pic/RedLeaves.jpg" target="_blank">one of</a> <a href="//rushis.com/images/">my pics</a>', 'one of my pics'),
    ('href="//rushikesh.github.io/"', 'href="/legacy-portfolio/"'),
    ('href="api/auto/service/', 'href="https://docs.angularjs.org/api/auto/service/'),
]


class Converter:
    def __init__(self, slugs):
        self.slugs = slugs

    def local(self, m):
        """Links to rushis.com become root-relative; old dated permalinks lose the date."""
        path = m.group(3) or '/'
        d = re.match(r'/\d{4}/\d{2}/(?:\d{2}/)?([\w-]+)/?$', path)
        if d and d.group(1) in self.slugs:
            path = '/%s/' % d.group(1)
        return '%s%s%s' % (m.group(1), m.group(2), path)

    def own_url(self, url):
        """Own-site URL -> root-relative; anything else unchanged."""
        return re.sub(r'^(\s*)()https?://(?:www\.)?rushis\.com(/.*)?$', self.local, url)

    def fix_tag(self, m):
        tag = re.sub(r'''(?i)(\s(?:href|src)=)(["'])(?:https?:)?//(?:www\.)?rushis\.com(/[^"']*)?(?=["'])''', self.local, m.group(0))
        if re.match(r'(?i)<(?:img|script)', tag):
            tag = re.sub(r'(src=["\'])http://', r'\1https://', tag)
            if tag[1:4].lower() == 'img' and 'loading=' not in tag:
                tag = tag[:4] + ' loading="lazy"' + tag[4:]
        return tag

    def body(self, raw):
        raw = raw.replace('\r\n', '\n')
        for find, repl in LINK_FIXES:
            raw = raw.replace(find, repl)
        kept = []

        def keep(s):
            kept.append(s)
            return '<pre data-keep="%d"></pre>' % (len(kept) - 1)

        def pre(m):
            attrs, code = m.group(1), m.group(2)
            lang = re.search(r'lang=["\']([^"\']+)', attrs)
            if lang:   # wp-syntax plugin: contents are raw, unescaped source code
                lang = LANGS.get(lang.group(1).lower(), lang.group(1).lower())
                return keep('<pre><code class="language-%s">%s</code></pre>' % (lang, html.escape(code.strip('\n'), False)))
            return keep(m.group(0))

        text = re.sub(r'(?is)<pre([^>]*)>(.*?)</pre>', pre, raw)
        text = re.sub(r'(?is)<object.*?</object>', flash, text)
        text = re.sub(r'(?is)<embed[^>]*>(?:\s*</embed>)?', flash, text)

        def iframe(m):
            v = video_src(m.group(1))
            if v or 'youtube.com/embed/videoseries' in m.group(1):
                return video_iframe(v or m.group(1))
            return re.sub(r'(src=["\'])(?:https?:)?//', r'\1https://', m.group(0))
        text = re.sub(r'(?is)<iframe[^>]*src=["\']([^"\']+)["\'][^>]*>.*?</iframe>', iframe, text)

        # a video URL alone on a line is a WordPress auto-embed
        def embed(m):
            v = video_src(m.group(2))
            return m.group(1) + video_iframe(v) + m.group(3) if v else m.group(0)
        text = re.sub(r'(?m)^([ \t]*)(https?://[^\s<>"]+)([ \t]*)$', embed, text)
        text = re.sub(r'(<[a-zA-Z][^<>]*>)', self.fix_tag, text)
        text = re.sub(r'(?s)\[caption([^\]]*)\](.*?)\[/caption\]', lambda m: keep(caption(m)), text)
        text = re.sub(r'<div class="video">.*?</div>', lambda m: keep(m.group(0)), text)

        if '<!-- wp:' in text:   # block editor: already HTML; only text outside blocks needs paragraphs
            out, pos, depth, start = [], 0, 0, 0
            for m in re.finditer(r'(?s)<!-- (/?)wp:\S+.*?(/?)-->', text):
                if m.group(1):
                    depth -= 1
                    if depth == 0:
                        out.append(re.sub(r'(?s)<!-- /?wp:.*?-->\n?', '', text[start:m.start()]))
                        pos = m.end()
                elif not m.group(2):
                    if depth == 0:
                        out.append(wpautop(text[pos:m.start()]))
                        start = m.end()
                    depth += 1
            out.append(wpautop(text[pos:]))
            text = '\n'.join(s.strip('\n') for s in out if s.strip())
        else:
            text = wpautop(text)
        text = re.sub(r'<!--more-->', '', text)
        return re.sub(r'<pre data-keep="(\d+)"></pre>', lambda m: kept[int(m.group(1))], text).strip() + '\n'


def q(s):
    return json.dumps(s, ensure_ascii=False)


def jekyll_slug(name):
    """Same as Jekyll::Utils.slugify (default mode)."""
    return ''.join(c if unicodedata.category(c)[0] in 'LMN' and unicodedata.category(c) in
                   ('Lu', 'Ll', 'Lt', 'Lm', 'Lo', 'Mn', 'Mc', 'Me', 'Nd') else '-' for c in name).strip('-').lower()


def clean_comment(s):
    s = re.sub(r'(?is)<(script|style|iframe|object)[^>]*>.*?</\1>', '', s)
    s = re.sub(r'(?i)<(?!/?(?:a|b|strong|em|i|code|blockquote|pre|br|p)\b)[^>]*>', '', s)
    s = re.sub(r'(?i)\son\w+\s*=\s*("[^"]*"|\'[^\']*\')', '', s)
    s = re.sub(r'(?i)javascript:', '', s)
    return wpautop(re.sub(r'(?i)<a ', '<a rel="nofollow ugc" ', s)).strip()


def threaded(comments):
    """Oldest first, with replies directly after the comment they answer."""
    ids, out = {c['id'] for c in comments}, []

    def add(parent):
        for c in sorted((c for c in comments if c['parent'] == parent), key=lambda c: c['date']):
            out.append(c)
            add(c['id'])
    for c in comments:
        if c['parent'] not in ids:
            c['parent'] = 0
    add(0)
    return out


def write(path, data):
    path = os.path.join(ROOT, path)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, 'w', encoding='utf-8') as f:
        f.write(data if isinstance(data, str) else json.dumps(data, ensure_ascii=False, indent=1) + '\n')


def main(xml):
    items = ET.parse(xml).getroot().find('channel').findall('item')
    posts = [i for i in items if i.findtext(WP + 'post_type') == 'post' and i.findtext(WP + 'status') == 'publish']
    slug_of = lambda i: up.unquote(up.urlparse(i.findtext('link')).path.strip('/'))
    conv = Converter({slug_of(i) for i in posts})
    tag_slugs, ncom = {}, 0
    for i in items:
        if i.findtext(WP + 'status') != 'publish' or i.findtext(WP + 'post_type') not in ('post', 'page'):
            continue
        slug, is_post = slug_of(i), i.findtext(WP + 'post_type') == 'post'
        thread = []
        for c in i.findall(WP + 'comment'):
            if c.findtext(WP + 'comment_approved') != '1':
                continue
            url = (c.findtext(WP + 'comment_author_url') or '').strip()
            thread.append({'id': int(c.findtext(WP + 'comment_id')), 'parent': int(c.findtext(WP + 'comment_parent') or 0),
                           'type': c.findtext(WP + 'comment_type') or 'comment',
                           'author': html.unescape(c.findtext(WP + 'comment_author') or 'Anonymous'),
                           'url': conv.own_url(url) if re.match(r'https?://', url) else '',
                           'date': c.findtext(WP + 'comment_date') + ' -0800',
                           'html': clean_comment(c.findtext(WP + 'comment_content') or '')})
        if thread and slug != 'images':   # the Images section was dropped
            ncom += len(thread)
            write('_data/comments/%s.json' % slug, threaded(thread))
        if not is_post:
            continue
        date = i.findtext(WP + 'post_date')
        meta = {m.findtext(WP + 'meta_key'): m.findtext(WP + 'meta_value') for m in i.findall(WP + 'postmeta')}
        cats = [c.get('nicename') for c in i.findall('category') if c.get('domain') == 'category']
        tags = []
        for c in i.findall('category'):
            if c.get('domain') == 'post_tag':
                name = html.unescape(c.text)
                tags.append(name)
                s = up.unquote(c.get('nicename'))
                if jekyll_slug(name) != s:
                    tag_slugs[name] = s
        front = ['---', 'title: ' + q(html.unescape(i.findtext('title'))), 'date: %s -0800' % date]
        desc = meta.get('_aioseo_description') or ''
        if desc.strip() and '#' not in desc:
            front.append('description: ' + q(html.unescape(desc.strip())))
        front += ['categories: [%s]' % ', '.join(map(q, cats)), 'tags: [%s]' % ', '.join(map(q, tags))]
        if not slug.isascii():
            front.append('permalink: ' + q('/%s/' % slug))
        olds = [m.findtext(WP + 'meta_value') for m in i.findall(WP + 'postmeta') if m.findtext(WP + 'meta_key') == '_wp_old_slug']
        if olds:
            front.append('redirect_from: [%s]' % ', '.join(q('/%s/' % o) for o in olds))
        front += ['wp_id: ' + i.findtext(WP + 'post_id'), 'render_with_liquid: false', '---', '']
        write('_posts/%s-%s.html' % (date[:10], slug), '\n'.join(front) + conv.body(i.findtext(CONTENT) or ''))
    write('_data/tag_slugs.json', dict(sorted(tag_slugs.items())))
    print('%d posts, %d comments, %d custom tag slugs' % (len(posts), ncom, len(tag_slugs)))


if __name__ == '__main__':
    main(sys.argv[1] if len(sys.argv) > 1 else os.path.join(ROOT, 'rushis.xml'))
