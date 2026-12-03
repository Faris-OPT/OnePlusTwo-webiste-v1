#!/usr/bin/env python3
"""Set each page's <lastmod> in sitemap.xml to the date its content last really changed.

Run from the repository root, after the other build steps and before build-og-images.js:

    python3 tools/update-sitemap-lastmod.py

"Content" means what is inside <main>, plus the page title and meta description. Changes
to the header, footer, stylesheet version or structured data don't count, so a footer link
added to every page doesn't make Google think every page was rewritten.

For each page it walks back through the git history and finds when that content took its
current form. Pages with uncommitted content changes get today's date. Blog articles are
left alone: build-blog.py dates them from their date: and updated: fields.
Needs the full git history (not a shallow clone). No dependencies beyond Python 3.
"""
import datetime
import os
import re
import subprocess

SITE = 'https://www.oneplustwo.co.uk'
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def git(*args):
    return subprocess.run(['git', *args], cwd=ROOT, capture_output=True, text=True).stdout


def content(page):
    if page is None:
        return None
    main = re.search(r'<main\b.*?</main>', page, re.S)
    title = re.search(r'<title>.*?</title>', page, re.S)
    desc = re.search(r'<meta name="description" content="[^"]*">', page)
    parts = [m.group(0) if m else '' for m in (title, desc, main)]
    text = '\n'.join(parts)
    # Ignore attribute-only tidy-ups made by optimise-images.py (width, height, lazy loading).
    text = re.sub(r'\s(?:loading|decoding|width|height|fetchpriority)="[^"]*"', '', text)
    return re.sub(r'\s+', ' ', text)


def last_changed(path):
    with open(os.path.join(ROOT, path), encoding='utf-8') as f:
        current = content(f.read())
    history = [line.split(' ', 1) for line in git('log', '--format=%H %cs', '--', path).splitlines()]
    if not history:
        return datetime.date.today().isoformat()
    head = git('show', f'HEAD:{path}') or None
    if content(head) != current:
        return datetime.date.today().isoformat()
    date = history[0][1]
    for sha, day in history:
        if content(git('show', f'{sha}:{path}') or None) != current:
            break
        date = day
    return date


def main():
    with open(os.path.join(ROOT, 'sitemap.xml'), encoding='utf-8') as f:
        sitemap = f.read()

    def fix(m):
        loc = m.group(1)
        path = loc[len(SITE):].strip('/')
        if path == 'blog' or path.startswith('blog/'):
            return m.group(0)
        file = (path or 'index') + '.html'
        if not os.path.exists(os.path.join(ROOT, file)):
            return m.group(0)
        return re.sub(r'<lastmod>[^<]*</lastmod>', f'<lastmod>{last_changed(file)}</lastmod>', m.group(0))

    new = re.sub(r'<url><loc>([^<]+)</loc>.*?</url>', fix, sitemap)
    if new != sitemap:
        with open(os.path.join(ROOT, 'sitemap.xml'), 'w', encoding='utf-8') as f:
            f.write(new)
    dates = re.findall(r'<loc>([^<]+)</loc><lastmod>([^<]+)</lastmod>', new)
    print('\n'.join(f'{d}  {u[len(SITE):] or "/"}' for u, d in dates))


if __name__ == '__main__':
    main()
