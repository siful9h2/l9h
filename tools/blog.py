#!/usr/bin/env python3
"""Blog release + QA tool for l9hkungfu.com.

  python3 tools/blog.py due [YYYY-MM-DD]        list scheduled posts due on/before the date (default today, PT)
  python3 tools/blog.py release SLUG YYYY-MM-DD  publish a draft from origin/drafts/blog and rebuild indexes
  python3 tools/blog.py check                    pre-release QA over the whole site (exit 1 on problems)
  python3 tools/blog.py photos                   point img/video tags only at photo files that exist (run after adding photos)
  python3 tools/blog.py indexnow URL [URL...]     print IndexNow ping links (fetch each one; 200/202 = accepted)
  python3 tools/blog.py main                     wrap every English page's content in <main> (accessibility)
  python3 tools/blog.py schema                   add picture, time-zone dates and breadcrumbs to every published post's JSON-LD
"""
import json, re, subprocess, sys, os, datetime, html
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)
CAL = 'blog-calendar.json'
DRAFTS = 'origin/drafts/blog'
SITE = 'https://l9hkungfu.com'

def load(): return json.load(open(CAL, encoding='utf-8'))
def save(c): open(CAL, 'w', encoding='utf-8').write(json.dumps(c, indent=2, ensure_ascii=False) + '\n')
def read(f): return open(f, encoding='utf-8').read()
def write(f, s): open(f, 'w', encoding='utf-8').write(s)
def draft(name): return subprocess.run(['git', 'show', f'{DRAFTS}:{name}'], capture_output=True, text=True, check=True).stdout

# Social-share preview image (og:image / twitter:image). Pages with their own photo use it; others the banner.
SOCIAL = {'system-hsing-i': ('images/system-hsing-i.jpg', 960, 632, 'Hsing-I Chuan practice'),
          'system-chen-tai-chi': ('images/system-chen-tai-chi.jpg', 1200, 906, 'Chen style Tai-Chi practice'),
          'instructor': ('images/training-with-mcneil.jpg', 956, 740, 'Sifu Ajay Kumra training with Master James McNeil'),
          'blog': ('images/system-hsing-i.jpg', 960, 632, 'Hsing-I Chuan practice')}
SOCIAL_DEFAULT = ('images/hero.jpg', 2172, 724, 'Gold Lo Shu nine-square diagram glowing on a dark background')
def add_social_image(s, slug):
    """Add og:image + twitter image tags after og:url if the page has none."""
    if 'property="og:image"' in s or 'property="og:url"' not in s: return s
    img, w, h, alt = SOCIAL.get(slug, SOCIAL.get('blog') if slug.startswith('blog') else None) or SOCIAL_DEFAULT
    if not os.path.exists(img): img, w, h, alt = SOCIAL_DEFAULT
    alt = html.escape(alt)
    tags = (f'\n  <meta property="og:image" content="{SITE}/{img}" />'
            f'\n  <meta property="og:image:width" content="{w}" />'
            f'\n  <meta property="og:image:height" content="{h}" />'
            f'\n  <meta property="og:image:alt" content="{alt}" />')
    if 'name="twitter:card"' not in s: tags += '\n  <meta name="twitter:card" content="summary_large_image" />'
    tags += f'\n  <meta name="twitter:image" content="{SITE}/{img}" />'
    return re.sub(r'(<meta property="og:url"[^>]*>)', lambda m: m.group(1) + tags, s, count=1)

LD_RE = re.compile(r'(<script type="application/ld\+json">)(.*?)(</script>)', re.S)
def pacific_dt(d):
    """'2026-12-18' -> '2026-12-18T00:00:00-08:00' (Pacific time, DST-aware); full datetimes are left as they are."""
    if not re.fullmatch(r'\d{4}-\d{2}-\d{2}', d or ''): return d
    from zoneinfo import ZoneInfo
    return datetime.datetime.fromisoformat(d).replace(tzinfo=ZoneInfo('America/Los_Angeles')).isoformat()

def post_schema(s, slug):
    """Rich Results Test fixes for a blog post (Dec 18 audit): BlogPosting gets image (from og:image) and
    dates with a time zone; a BreadcrumbList (Home > Blog > post) is added if the page has none."""
    og = re.search(r'<meta property="og:image" content="([^"]+)"', s)
    post = None
    def fix(m):
        nonlocal post
        try: d = json.loads(m.group(2))
        except ValueError: return m.group(0)
        if not isinstance(d, dict) or d.get('@type') != 'BlogPosting': return m.group(0)
        if og and 'image' not in d: d['image'] = og.group(1)
        for k in ('datePublished', 'dateModified'):
            if k in d: d[k] = pacific_dt(d[k])
        post = d
        return m.group(1) + '\n' + json.dumps(d, indent=2, ensure_ascii=False) + '\n' + m.group(3)
    s = LD_RE.sub(fix, s)
    if post and '"BreadcrumbList"' not in s:
        bc = {'@context': 'https://schema.org', '@type': 'BreadcrumbList', 'itemListElement': [
            {'@type': 'ListItem', 'position': 1, 'name': 'Home', 'item': SITE + '/'},
            {'@type': 'ListItem', 'position': 2, 'name': 'Blog', 'item': SITE + '/blog'},
            {'@type': 'ListItem', 'position': 3, 'name': post.get('headline', slug), 'item': f'{SITE}/{slug}'}]}
        block = '<script type="application/ld+json">\n' + json.dumps(bc, indent=2, ensure_ascii=False) + '\n</script>'
        i = s.index('</script>', s.index('"BlogPosting"')) + len('</script>')
        s = s[:i] + '\n  ' + block + s[i:]
    return s

def add_main(s):
    """Wrap the page content (between the nav and the footer) in <main> so screen readers find it
    (PageSpeed accessibility, Dec 18 audit). No visual change: no CSS targets body's direct children."""
    if '<main' in s or '  </nav>\n' not in s or '\n  <footer>' not in s: return s
    s = s.replace('  </nav>\n', '  </nav>\n\n  <main>\n', 1)
    i = s.rindex('\n  <footer>')
    return s[:i] + '\n  </main>\n' + s[i:]

FONT_RE = re.compile(r'<link href="(https://fonts\.googleapis\.com/css2\?[^"]+)" rel="stylesheet"\s*/>')
def async_fonts(s):
    """Load Google Fonts without blocking the first paint, like every other page (page-speed request, Dec 2026)."""
    return FONT_RE.sub(lambda m: f'<link rel="preload" as="style" href="{m.group(1)}" onload="this.onload=null;this.rel=\'stylesheet\'" />'
                                 f'<noscript><link rel="stylesheet" href="{m.group(1)}" /></noscript>', s)

def schema_all():
    for p in published(load()):
        f = p['slug'] + '.html'
        h = read(f); n = post_schema(h, p['slug'])
        if n != h: write(f, n); print('updated', f)

def published(c): return sorted([p for p in c['posts'] if p['status'] == 'published'], key=lambda p: p['release'])

def draft_cards():
    s = draft('blog.html')
    return {m.group(1): m.group(0) for m in re.finditer(r'\s*<a class="post-card" href="([^"]+)\.html">.*?</a>', s, re.S)}

def draft_shorts():
    s = draft('blog-hsing-i-part-1-origins-and-eight-fundamentals.html')
    grid = s[s.index('teachers-nav-grid'):]
    return {m.group(1): html.unescape(m.group(2)) for m in re.finditer(r'<a href="(blog-[^"]+)\.html"[^>]*>([^<]+)</a>', grid)}

def rebuild(c):
    pubs = published(c)
    cards = draft_cards(); shorts = draft_shorts()
    # blog index: newest first
    s = read('blog.html')
    i = s.index('<div class="post-list">') + len('<div class="post-list">')
    j = s.index('\n        </div>', i)
    s = s[:i] + ''.join(cards[p['slug']] for p in reversed(pubs)) + s[j:]
    write('blog.html', s)
    # "From the Blog" box in every published post
    for p in pubs:
        f = p['slug'] + '.html'; s = read(f)
        i = s.index('<div class="teachers-nav-grid">') + len('<div class="teachers-nav-grid">')
        j = s.index('\n      </div>', i)
        # At most 6 links besides "All posts": this post plus the newest others, oldest first.
        others = [q for q in pubs if q['slug'] != p['slug']][-5:]
        shown = sorted(others + [p], key=lambda q: q['release'])
        links = '\n        <a href="blog.html">All posts</a>' + ''.join(
            '\n        <a href="%s.html"%s>%s</a>' % (q['slug'], ' class="current"' if q['slug'] == p['slug'] else '', html.escape(shorts.get(q['slug'], q['slug'])))
            for q in shown)
        write(f, s[:i] + links + s[j:])
    # sitemap
    sm = read('sitemap.xml')
    def upsert(path, date):
        nonlocal sm
        loc = f'<loc>{SITE}/{path}</loc>'
        if loc in sm:
            sm = re.sub(re.escape(loc) + r'<lastmod>[^<]*</lastmod>', f'{loc}<lastmod>{date}</lastmod>', sm)
        else:
            sm = sm.replace('</urlset>', f'  <url>{loc}<lastmod>{date}</lastmod></url>\n</urlset>')
    latest = pubs[-1]['release'] if pubs else datetime.date.today().isoformat()
    upsert('blog', latest)
    for p in pubs: upsert(p['slug'], p['release'])
    write('sitemap.xml', sm)
    write_feed(pubs)

def write_feed(pubs):
    """RSS 2.0 feed of published posts (feed.xml), newest first. Naver, Bing and feed readers pick up new posts from it."""
    from email.utils import format_datetime
    items = []
    for p in reversed(pubs[-20:]):
        s = read(p['slug'] + '.html')
        title = html.unescape(re.search(r'<title>([^<]*)</title>', s).group(1)).split(' | ')[0].strip()
        m = re.search(r'<meta name="description" content="([^"]*)"', s)
        desc = html.unescape(m.group(1)) if m else ''
        y, mo, d = map(int, p['release'].split('-'))
        when = format_datetime(datetime.datetime(y, mo, d, 9, 0, tzinfo=datetime.timezone(datetime.timedelta(hours=-8))))
        url = f"{SITE}/{p['slug']}"
        items.append(f"""  <item>
    <title>{html.escape(title)}</title>
    <link>{url}</link>
    <guid isPermaLink="true">{url}</guid>
    <pubDate>{when}</pubDate>
    <description>{html.escape(desc)}</description>
  </item>""")
    feed = f"""<?xml version="1.0" encoding="UTF-8"?>
<rss version="2.0" xmlns:atom="http://www.w3.org/2005/Atom">
<channel>
  <title>Little Nine Heaven SoCal Blog</title>
  <link>{SITE}/blog</link>
  <atom:link href="{SITE}/feed.xml" rel="self" type="application/rss+xml"/>
  <description>Articles on internal kung fu, Hsing-I, Taoist philosophy and traditional training from Little Nine Heaven SoCal (Sifu Ajay Kumra, Santee, California).</description>
  <language>en</language>
{chr(10).join(items)}
</channel>
</rss>
"""
    write('feed.xml', feed)
    # Point browsers and crawlers at the feed from the blog index and every published post.
    tag = '<link rel="alternate" type="application/rss+xml" title="Little Nine Heaven SoCal Blog" href="https://l9hkungfu.com/feed.xml" />'
    for f in ['blog.html'] + [q['slug'] + '.html' for q in pubs]:
        h = read(f)
        if 'application/rss+xml' not in h:
            write(f, h.replace('<link rel="canonical"', tag + '\n  <link rel="canonical"', 1))

def release(slug, date):
    c = load()
    post = next((p for p in c['posts'] if p['slug'] == slug), None)
    if not post: sys.exit(f'{slug} is not in {CAL}')
    s = draft(slug + '.html').replace('RELEASE_DATE', date)
    s = re.sub(r'\b(src|data-pending-src)="(images/[^"]+)"', lambda m: f'{"src" if os.path.exists(m.group(2)) else "data-pending-src"}="{m.group(2)}"', s)
    if os.path.exists('mobile.css') and 'mobile.css' not in s:
        s = s.replace('</head>', '  <link rel="stylesheet" href="mobile.css" />\n  <script src="mobile-menu.js" defer></script>\n</head>', 1)
    if os.path.exists('i18n.js') and 'i18n.js' not in s:
        s = s.replace('</head>', '  <script src="i18n.js" defer></script>\n</head>', 1)
    s = add_social_image(s, slug)
    s = post_schema(s, slug)
    s = add_main(s)
    s = async_fonts(s)
    # 'MartialArtsSchool' is not a schema.org type (Ahrefs audit, Dec 18): use valid types instead.
    s = re.sub(r'"@type":\s*"MartialArtsSchool"', '"@type": ["EducationalOrganization", "LocalBusiness"]', s)
    # The Systems menu gained Chi-Kung (PR #7); drafts made before that lack it.
    menu_ba_kua = '<a href="system-ba-kua.html">Ba Kua</a>\n'
    if 'href="system-chi-kung.html">Chi-Kung</a>' not in s and menu_ba_kua in s:
        i = s.index(menu_ba_kua)
        indent = s[s.rfind('\n', 0, i) + 1:i]
        s = s.replace(menu_ba_kua, menu_ba_kua + indent + '<a href="system-chi-kung.html">Chi-Kung</a>\n', 1)
    write(slug + '.html', s)
    post['status'] = 'published'; post['release'] = date
    save(c); rebuild(c)
    print(f'released {slug} on {date}')
    print('After pushing and confirming it is live, ping IndexNow with:')
    indexnow([slug, 'blog'])
    return check()

def due(date):
    for p in load()['posts']:
        if p['status'] == 'scheduled' and p['release'] <= date: print(p['slug'], p['release'])

VERIFY_RE = re.compile(r'^(naver[0-9a-f]+|google[0-9a-f]+|seznam[\w-]*)\.html$')  # search-engine ownership files, not pages

def check():
    problems = []
    files = sorted(f for f in os.listdir('.') if f.endswith('.html') and not VERIFY_RE.match(f))
    sm = read('sitemap.xml')
    pubs = {p['slug'] for p in published(load())}
    for f in files:
        s = read(f); slug = f[:-5]
        for m in re.findall(r'<script type="application/ld\+json">(.*?)</script>', s, re.S):
            try: json.loads(m)
            except Exception as e: problems.append(f'{f}: invalid JSON-LD ({e})')
        if 'RELEASE_DATE' in s: problems.append(f'{f}: RELEASE_DATE placeholder left in page')
        for h in re.findall(r'href="([^"#:?]+\.html)', s):
            if not os.path.exists(h): problems.append(f'{f}: broken link to {h}')
        for h in re.findall(r'(?<![-\w])src="(images/[^"]+)"', s):
            if not os.path.exists(h): problems.append(f'{f}: {h} does not exist (run tools/blog.py photos)')
        if os.path.exists('mobile.css') and 'href="mobile.css"' not in s: problems.append(f'{f}: missing mobile.css link')
        if '<div class="dropdown">' in s and 'system-ba-kua.html">Ba Kua</a>' in s and 'system-chi-kung.html">Chi-Kung</a>' not in s: problems.append(f'{f}: Systems menu is missing Chi-Kung')
        if os.path.exists('i18n.js') and 'src="i18n.js"' not in s: problems.append(f'{f}: missing i18n.js (translation) script')
        if 'property="og:url"' in s and 'property="og:image"' not in s: problems.append(f'{f}: no og:image (social preview picture)')
        for m in re.findall(r'property="og:image" content="' + re.escape(SITE) + r'/([^"]+)"', s):
            if not os.path.exists(m): problems.append(f'{f}: og:image file {m} does not exist')
        if f.startswith('blog'):
            t = html.unescape(re.search(r'<title>(.*?)</title>', s).group(1))
            d = re.search(r'name="description" content="([^"]*)"', s).group(1)
            canon = re.search(r'rel="canonical" href="([^"]+)"', s).group(1)
            want = f'{SITE}/blog' if f == 'blog.html' else f'{SITE}/{slug}'
            if len(t) > 60: problems.append(f'{f}: title is {len(t)} chars (keep under 60)')
            if not 70 <= len(d) <= 160: problems.append(f'{f}: meta description is {len(d)} chars (aim for 70-160)')
            if canon != want: problems.append(f'{f}: canonical {canon} should be {want}')
            if f'<loc>{want}</loc>' not in sm: problems.append(f'{f}: not in sitemap.xml')
            if f != 'blog.html' and slug not in pubs: problems.append(f'{f}: page is public but not marked published in {CAL}')
    for p in pubs:
        if f'href="{p}.html"' not in read('blog.html'): problems.append(f'blog.html: no card for {p}')
    if problems:
        print('QA FAILED:'); [print(' -', x) for x in problems]; return 1
    print(f'QA passed: {len(files)} pages, {len(pubs)} blog posts published.')
    return 0

def photos():
    """Missing photo files cause 404s (console errors in PageSpeed). Tags for missing files keep the
    path in data-pending-src; once the file is added, this restores src."""
    changed = 0
    for f in sorted(x for x in os.listdir('.') if x.endswith('.html')):
        s0 = s = read(f)
        def fix(m):
            attr, path = m.group(1), m.group(2)
            return f'{"src" if os.path.exists(path) else "data-pending-src"}="{path}"'
        s = re.sub(r'\b(src|data-pending-src)="(images/[^"]+)"', fix, s)
        if s != s0: write(f, s); changed += 1
    pending = sorted({p for f in os.listdir('.') if f.endswith('.html') for p in re.findall(r'data-pending-src="(images/[^"]+)"', read(f))})
    print(f'updated {changed} pages; {len(pending)} photo files still missing:')
    for p in pending: print('  ', p)

INDEXNOW_KEY = '212a9b89e41f158056d6f3102f117957'
def indexnow(urls):
    from urllib.parse import quote
    for u in urls:
        if not u.startswith('http'): u = f'{SITE}/{u.lstrip("/")}'
        print(f'https://api.indexnow.org/indexnow?url={quote(u, safe=":/")}&key={INDEXNOW_KEY}')

if __name__ == '__main__':
    a = sys.argv[1:]
    if not a: sys.exit(__doc__)
    if a[0] == 'due': due(a[1] if len(a) > 1 else datetime.date.today().isoformat())
    elif a[0] == 'release': sys.exit(release(a[1], a[2]))
    elif a[0] == 'check': sys.exit(check())
    elif a[0] == 'indexnow': indexnow(a[1:])
    elif a[0] == 'photos': photos()
    elif a[0] == 'schema': schema_all()
    elif a[0] == 'main':
        import glob
        for f in sorted(glob.glob('*.html')):
            h = read(f); n = add_main(h)
            if n != h: write(f, n); print('main:', f)
    elif a[0] == 'feed': write_feed(published(load()))
    else: sys.exit(__doc__)
