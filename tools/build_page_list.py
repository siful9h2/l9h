#!/usr/bin/env python3
"""Build the owner's page list spreadsheet: every page of the site, by language and by country.

Usage:  python3 tools/build_page_list.py [out.xlsx]      (default: tools/page-list.xlsx)

Live pages come from sitemap.xml on origin/main (what's live). Pages in staging's sitemap that
aren't on main yet get their own tab, "Not live yet". Hidden (noindex) pages are never in the
sitemap, so they are left out. Run `git fetch origin main staging` first.
Owner rule (2026-12-19): rebuild this whenever a page is added or removed, and send him the file.
"""
import html, json, re, subprocess, sys
from collections import Counter
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill

OUT = sys.argv[1] if len(sys.argv) > 1 else 'tools/page-list.xlsx'
SITE = 'https://l9hkungfu.com/'
LANGS = {'en': 'English', 'zh': 'Chinese', 'es': 'Spanish', 'fr': 'French', 'de': 'German',
         'pt': 'Portuguese', 'ru': 'Russian', 'ja': 'Japanese', 'th': 'Thai', 'ar': 'Arabic',
         'hi': 'Hindi', 'it': 'Italian', 'el': 'Greek', 'ko': 'Korean', 'cs': 'Czech', 'vi': 'Vietnamese'}
ORDER = list(LANGS)
FIXED = {'index': 'Home page', 'instructor': 'Instructor: Ajay Kumra', 'lineage': 'Lineage',
         'blog': 'Blog (list of posts)', 'worldwide': 'Worldwide: Marrow Washing & Taoist Lovemaking'}


def show(ref, path):
    return subprocess.run(['git', 'show', f'{ref}:{path}'], capture_output=True, text=True).stdout


def locs(ref):
    return re.findall(r'<loc>([^<]+)</loc>', show(ref, 'sitemap.xml'))


def title(ref, path):
    m = re.search(r'<title>(.*?)</title>', show(ref, path), re.S)
    return html.unescape(m.group(1).strip()) if m else ''


def build_rows(urls, ref, countries):
    def ename(slug):
        if slug in FIXED:
            return FIXED[slug]
        if slug.startswith('marrow-washing-'):
            c = countries.get(slug[15:])
            return 'Travel page: ' + (c['name'] if c else slug[15:].replace('-', ' ').title())
        if slug.startswith('blog-'):
            return 'Blog: ' + title(ref, slug + '.html').split(' | ')[0]
        m = re.search(r'<h1[^>]*>(.*?)</h1>', show(ref, slug + '.html'), re.S)
        return html.unescape(re.sub('<[^>]+>', '', m.group(1))).strip() if m else slug
    rows, names = [], {}
    for u in urls:
        parts = u[len(SITE):].split('/')
        if parts[0] in LANGS and parts[0] != 'en':
            lang, slug = parts[0], (parts[1] if len(parts) > 1 and parts[1] else 'index')
        else:
            lang, slug = 'en', (parts[0] or 'index')
        f = (slug if lang == 'en' else f'{lang}/{slug}') + '.html'
        if slug not in names:
            names[slug] = ename(slug)
        c = countries.get(slug[15:]) if slug.startswith('marrow-washing-') else None
        rows.append(dict(lang=lang, slug=slug, en=names[slug], title=title(ref, f), url=u,
                         enurl=SITE + ('' if slug == 'index' else slug), country=c['name'] if c else ''))
    seq = {s: i for i, s in enumerate(dict.fromkeys(r['slug'] for r in rows if r['lang'] == 'en'))}
    rows.sort(key=lambda r: (ORDER.index(r['lang']), seq.get(r['slug'], 999), r['slug']))
    return rows


HDR, FILL = Font(name='Arial', bold=True, color='FFFFFF'), PatternFill('solid', fgColor='7A1F1F')
BODY, LINK = Font(name='Arial'), Font(name='Arial', color='0563C1', underline='single')


def sheet(ws, heads, data, widths, linkcols):
    ws.append(heads)
    for c in ws[1]:
        c.font, c.fill = HDR, FILL
    for d in data:
        ws.append(d)
        for i, c in enumerate(ws[ws.max_row], 1):
            c.font = BODY
            if i in linkcols and c.value:
                c.hyperlink, c.font = c.value, LINK
    for i, w in enumerate(widths):
        ws.column_dimensions[chr(65 + i)].width = w
    ws.freeze_panes = 'A2'
    ws.auto_filter.ref = ws.dimensions


def main():
    countries = {c['slug']: c for c in json.loads(show('origin/staging', 'tools/countries.json'))['countries']}
    live = locs('origin/main')
    rows = build_rows(live, 'origin/main', countries)
    pending_urls = [u for u in locs('origin/staging') if u not in set(live)]
    pending = build_rows(pending_urls, 'origin/staging', countries)
    removed = [u for u in live if u not in set(locs('origin/staging'))]

    wb = Workbook()
    ws = wb.active
    ws.title = 'By language'
    sheet(ws, ['Language', 'English page name', 'Page title in that language', 'Link (live)', 'English version'],
          [[LANGS[r['lang']], r['en'], r['title'], r['url'], r['enurl']] for r in rows], [13, 48, 60, 62, 58], {4, 5})
    cr = sorted([r for r in rows if r['country']], key=lambda r: (r['country'], r['lang'] != 'en'))
    sheet(wb.create_sheet('By country'), ['Country', 'Language', 'English page name', 'Page title in that language', 'Link (live)'],
          [[r['country'], LANGS[r['lang']], r['en'], r['title'], r['url']] for r in cr], [18, 13, 48, 60, 62], {5})
    if pending or removed:
        data = [[LANGS[r['lang']], r['en'], r['title'], r['url'], 'Added, goes live at the next publish'] for r in pending]
        data += [['', '', '', u, 'Being removed at the next publish'] for u in removed]
        sheet(wb.create_sheet('Not live yet'), ['Language', 'English page name', 'Page title in that language', 'Link (after publish)', 'Status'],
              data, [13, 48, 60, 62, 36], {4})
    ws3 = wb.create_sheet('Count by language')
    cnt = Counter(r['lang'] for r in rows)
    sheet(ws3, ['Language', 'Pages'], [[LANGS[l], cnt[l]] for l in ORDER if cnt[l]], [16, 10], set())
    n = ws3.max_row
    ws3.append(['Total', f'=SUM(B2:B{n})'])
    for c in ws3[n + 1]:
        c.font = Font(name='Arial', bold=True)
    when = subprocess.run(['git', 'log', '-1', '--format=%cd', '--date=format:%Y-%m-%d', 'origin/main'],
                          capture_output=True, text=True).stdout.strip()
    ws3.append([])
    ws3.append([f'Source: the live sitemap (last publish {when}). Hidden pages that are not translated yet are left out.'])
    wb.save(OUT)
    print(f'{OUT}: {len(rows)} live pages, {len(pending)} not live yet, {len(removed)} being removed')


if __name__ == '__main__':
    main()
