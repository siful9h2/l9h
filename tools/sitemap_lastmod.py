#!/usr/bin/env python3
"""Set sitemap.xml <lastmod> for the English pages from git history.

A page's lastmod is the date (Pacific time) of the most recent commit that changed
what a reader or search engine sees: the visible text, the title, meta description,
headings, image sources/alt text or structured data. Commits that only touch scripts,
styles, icons or other <head> links (e.g. a favicon or a fade-in fix) don't count,
so Google keeps trusting the dates.

Usage: python3 tools/sitemap_lastmod.py [--dry-run]
Run on the staging branch after committing content changes (uncommitted edits
to a page count as today).
"""
import os, re, subprocess, sys, datetime

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ENV = dict(os.environ, TZ='America/Los_Angeles')


def git(*a):
    return subprocess.run(['git', *a], cwd=ROOT, capture_output=True, text=True, env=ENV).stdout


def signature(html):
    """What counts as content: text, title/meta, img src/alt, JSON-LD."""
    ld = ' '.join(re.findall(r'<script type="application/ld\+json">(.*?)</script>', html, re.S))
    meta = ' '.join(re.findall(r'<(?:title|meta name="description")[^>]*>(?:.*?</title>)?', html, re.S))
    imgs = ' '.join(re.findall(r'<img\b[^>]*>', html))
    imgs = ' '.join(sorted(re.findall(r'(?:src|data-pending-src|alt)="([^"]*)"', imgs)))
    body = re.sub(r'<(script|style)\b.*?</\1>', ' ', html, flags=re.S)
    body = re.sub(r'<head\b.*?</head>', ' ', body, flags=re.S)
    body = re.sub(r'<[^>]+>', ' ', body)
    norm = lambda x: re.sub(r'\s+', ' ', x).strip()
    # .webp/<picture> wrapping and lazy-loading don't change content
    imgs = re.sub(r'\.(webp|jpe?g|png)\b', '', imgs)
    return norm(body), norm(meta), norm(ld), imgs


def content_date(path):
    try:
        work = open(os.path.join(ROOT, path)).read()
    except FileNotFoundError:
        return None
    commits = git('log', '--format=%H %ad', '--date=format-local:%Y-%m-%d', '--', path).split('\n')
    commits = [c.split() for c in commits if c.strip()]
    if not commits:
        return datetime.date.today().isoformat()
    head = git('show', f'{commits[0][0]}:{path}')
    if signature(work) != signature(head):
        return datetime.date.today().isoformat()
    cur = signature(head)
    for i, (h, d) in enumerate(commits):
        prev = git('show', f'{h}^:{path}') if i + 1 <= len(commits) else ''
        if not prev or signature(prev) != cur:
            return d
    return commits[-1][1]


def main():
    dry = '--dry-run' in sys.argv
    sm_path = os.path.join(ROOT, 'sitemap.xml')
    sm = open(sm_path).read()
    changed = 0

    def fix(m):
        nonlocal changed
        slug, old = m.group(1), m.group(2)
        d = content_date((slug or 'index') + '.html')
        if not d or d == old:
            return m.group(0)
        changed += 1
        print(f'{slug or "/"}: {old} -> {d}')
        return m.group(0).replace(f'<lastmod>{old}</lastmod>', f'<lastmod>{d}</lastmod>')

    sm = re.sub(r'<loc>https://l9hkungfu\.com/([a-z0-9-]*)</loc><lastmod>([^<]*)</lastmod>', fix, sm)
    if changed and not dry:
        open(sm_path, 'w').write(sm)
    print(f'{changed} lastmod date(s) {"would change" if dry else "updated"}.')


if __name__ == '__main__':
    main()
