#!/usr/bin/env python3
"""SEO build for the NISC static site.

Run from the repository root:  python3 tools/seo.py

It is safe to run again and again. It:
  1. adds canonical URLs, absolute Open Graph / Twitter tags and robots rules to every page head,
  2. writes sitemap.xml (pages + every event, update, project, opportunity, resource,
     milestone, member and story in content/*.json),
  3. writes robots.txt pointing to the sitemap.
The GitHub workflow .github/workflows/seo.yml runs it after content changes.
"""
import json, os, re, html, subprocess, datetime

SITE = 'https://www.nepalgunjitcommunity.com'
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OG_IMAGE = SITE + '/assets/img/brand/og-image.jpg'
SUFFIX = 'NISC Nepalgunj IT Students Community'
NOINDEX = {'404.html', 'search.html', 'events/register.html'}
# Detail templates (?id=...): canonical and og:url are set by assets/js/core.js for each item.
DETAIL = ('/event.html', '/member.html', '/milestone.html', '/opportunity.html',
          '/project.html', '/resource.html', '/story.html', '/update.html')
SKIP_DIRS = {'admin', 'promo-video', 'node_modules', '.git', 'tools'}
# Better, keyword-rich titles for pages whose short title is too generic.
TITLES = {
    'index.html': 'NISC · Nepalgunj IT Students Community, Banke, Nepal',
    'discover/index.html': 'About NISC · ' + SUFFIX,
    'events/index.html': 'Tech Events, Hackathons & Sessions in Nepalgunj · NISC',
    'resources/index.html': 'Free Learning Hub for IT Students · NISC Nepalgunj',
    'join.html': 'Join NISC, Free IT Student Community in Nepalgunj',
    'team/index.html': 'Team · ' + SUFFIX,
    'updates/index.html': 'News & Updates · ' + SUFFIX,
}


def page_url(rel):
    if rel == 'index.html':
        return SITE + '/'
    if rel.endswith('/index.html'):
        return SITE + '/' + rel[:-len('index.html')]
    return SITE + '/' + rel


def html_pages():
    out = []
    for d, dirs, files in os.walk(ROOT):
        dirs[:] = sorted(x for x in dirs if x not in SKIP_DIRS and not x.startswith('.'))
        for f in sorted(files):
            if f.endswith('.html'):
                out.append(os.path.relpath(os.path.join(d, f), ROOT).replace(os.sep, '/'))
    return out


def git_date(path):
    try:
        s = subprocess.check_output(['git', 'log', '-1', '--format=%cs', '--', path], cwd=ROOT, text=True).strip()
        return s or None
    except Exception:
        return None


def fix_head(rel):
    p = os.path.join(ROOT, rel)
    with open(p, encoding='utf-8') as fh:
        s = fh.read()
    orig = s
    url = page_url(rel)
    # title
    if rel in TITLES:
        s = re.sub(r'<title>[^<]*</title>', '<title>' + html.escape(TITLES[rel], quote=False) + '</title>', s, count=1)
    else:
        s = re.sub(r'<title>([^<]*?) · NISC</title>', lambda m: '<title>' + m.group(1) + ' · ' + SUFFIX + '</title>', s, count=1)
    title = html.unescape(re.search(r'<title>([^<]*)</title>', s).group(1))
    s = re.sub(r'(<meta property="og:title" content=")[^"]*(")', lambda m: m.group(1) + html.escape(title) + m.group(2), s, count=1)
    # absolute og:image, drop the old placeholder comment
    s = re.sub(r'\s*<!-- After deployment, replace with the absolute URL[^>]*-->', '', s)
    s = re.sub(r'<meta property="og:image" content="[^"]*">', '<meta property="og:image" content="' + OG_IMAGE + '">', s, count=1)
    desc = re.search(r'<meta name="description"\s+content="([^"]*)"', s)
    desc = desc.group(1) if desc else ''
    s = re.sub(r'<meta property="og:description"\s+content="[^"]*">', lambda m: '<meta property="og:description" content="' + desc + '">', s, count=1)
    if rel == 'faq.html':
        s = faq_ld(s)
    # SEO block (replaced on every run)
    s = re.sub(r'\s*<!-- seo -->.*?<!-- /seo -->', '', s, flags=re.S)
    detail = rel.endswith(DETAIL)
    robots = 'noindex, follow' if rel in NOINDEX else 'index, follow, max-image-preview:large, max-snippet:-1'
    block = ('\n<!-- seo -->\n'
             + ('' if detail else f'<link rel="canonical" href="{url}">\n') +
             f'<meta name="robots" content="{robots}">\n'
             + ('' if detail else f'<meta property="og:url" content="{url}">\n') +
             '<meta property="og:locale" content="en_US">\n'
             f'<meta name="twitter:title" content="{html.escape(title)}">\n'
             f'<meta name="twitter:description" content="{desc}">\n'
             f'<meta name="twitter:image" content="{OG_IMAGE}">\n'
             '<meta name="geo.region" content="NP-P5">\n'
             '<meta name="geo.placename" content="Nepalgunj, Banke, Nepal">\n'
             '<!-- /seo -->')
    s = s.replace('<meta name="twitter:card" content="summary_large_image">',
                  '<meta name="twitter:card" content="summary_large_image">' + block, 1)
    if s != orig:
        with open(p, 'w', encoding='utf-8') as fh:
            fh.write(s)
        return True
    return False


def faq_ld(s):
    """FAQPage structured data built from the <details> questions on faq.html."""
    s = re.sub(r'\s*<script type="application/ld\+json" data-ld="faq">.*?</script>', '', s, flags=re.S)
    qa = []
    for q, a in re.findall(r'<summary>(.*?)<span class="acc-icon".*?</summary>\s*<div class="acc-body">(.*?)</div>\s*</details>', s, flags=re.S):
        clean = lambda t: html.unescape(re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', '', t))).strip()
        qa.append({'@type': 'Question', 'name': clean(q), 'acceptedAnswer': {'@type': 'Answer', 'text': clean(a)}})
    if not qa:
        return s
    ld = json.dumps({'@context': 'https://schema.org', '@type': 'FAQPage', 'mainEntity': qa}, ensure_ascii=False).replace('</', '<\\/')
    return s.replace('</head>', '<script type="application/ld+json" data-ld="faq">' + ld + '</script>\n</head>', 1)


def load(name):
    p = os.path.join(ROOT, 'content', name + '.json')
    if not os.path.exists(p):
        return []
    with open(p, encoding='utf-8') as fh:
        d = json.load(fh)
    if isinstance(d, dict):
        d = next((v for v in d.values() if isinstance(v, list)), [])
    return [x for x in d if isinstance(x, dict) and x.get('id') and not x.get('template')]


def item_date(x, fallback):
    for k in ('updated', 'date', 'publishedAt', 'start'):
        v = x.get(k)
        if isinstance(v, str) and re.match(r'\d{4}-\d{2}-\d{2}', v):
            d = v[:10]
            return min(d, datetime.date.today().isoformat())
    return fallback


def sitemap(pages):
    rows = []
    for rel in pages:
        if rel in NOINDEX or rel.endswith(DETAIL):
            continue
        pr = '1.0' if rel == 'index.html' else ('0.9' if rel in ('events/index.html', 'join.html') else '0.7')
        rows.append((page_url(rel), git_date(rel), pr, 'weekly' if rel.endswith('index.html') else 'monthly'))
    details = [('events', 'events/event.html', '0.8'), ('updates', 'updates/update.html', '0.7'),
               ('projects', 'projects/project.html', '0.6'), ('opportunities', 'opportunities/opportunity.html', '0.6'),
               ('milestones', 'discover/milestone.html', '0.5'), ('members', 'team/member.html', '0.5'),
               ('stories', 'community/story.html', '0.5'), ('resources', 'resources/resource.html', '0.4')]
    for name, tpl, pr in details:
        fb = git_date('content/' + name + '.json')
        for x in load(name):
            rows.append((SITE + '/' + tpl + '?id=' + x['id'], item_date(x, fb), pr, 'monthly'))
    out = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    for loc, lm, pr, cf in rows:
        out.append('  <url><loc>' + html.escape(loc) + '</loc>' + (f'<lastmod>{lm}</lastmod>' if lm else '') +
                   f'<changefreq>{cf}</changefreq><priority>{pr}</priority></url>')
    out.append('</urlset>\n')
    open(os.path.join(ROOT, 'sitemap.xml'), 'w', encoding='utf-8').write('\n'.join(out))
    return len(rows)


def robots():
    open(os.path.join(ROOT, 'robots.txt'), 'w').write(
        'User-agent: *\nAllow: /\nDisallow: /admin/\nDisallow: /promo-video/\n\n'
        f'Sitemap: {SITE}/sitemap.xml\n')


if __name__ == '__main__':
    pages = html_pages()
    changed = [p for p in pages if fix_head(p)]
    n = sitemap(pages)
    robots()
    print(f'{len(pages)} pages checked, {len(changed)} heads updated, {n} URLs in sitemap.xml')
