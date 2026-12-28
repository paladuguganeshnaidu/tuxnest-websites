"""Validate complete deployable sites without external Python dependencies."""
from refresh_ui import LINUX, pages, read_worker, sync
import json
import re
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SITES = ('tuxnest', 'tuxnestdesktop', 'tuxnestforvscode', 'tuxnestssh')
errors = []
count = 0
for site in SITES:
    root = ROOT / 'sites' / site
    origin = f'https://{site}.pages.dev'
    sitemap = ET.parse(root / 'sitemap.xml')
    urls = [e.text for e in sitemap.findall('.//{*}loc')]
    listed = set(urls)
    expected = {origin + '/' + p.relative_to(root).as_posix().removesuffix('index.html') for p in root.rglob('index.html')}
    if not urls or len(urls) != len(listed) or listed != expected:
        errors.append(f'{site}: sitemap missing, duplicate or noncanonical routes: {listed ^ expected}')
    if sitemap.getroot().tag != '{http://www.sitemaps.org/schemas/sitemap/0.9}urlset':
        errors.append(f'{site}: invalid sitemap namespace')
    robots = (root / 'robots.txt').read_text()
    if f'Sitemap: {origin}/sitemap.xml' not in robots:
        errors.append(f'{site}: missing canonical robots sitemap')
    facts = json.loads((root / 'site-knowledge.json').read_text())
    titles = set()
    for path in root.rglob('*.html'):
        source = path.read_text()
        if path.name == '404.html':
            assert 'noindex' in source
            continue
        count += 1
        rel = path.relative_to(root).as_posix().removesuffix('index.html')
        canonical = origin + '/' + rel
        title = re.findall(r'<title>(.*?)</title>', source, re.S)
        if len(title) != 1 or title[0] in titles:
            errors.append(f'{path}: missing or duplicate title')
        titles.update(title)
        if len(re.findall(r'<h1\b', source, re.I)) != 1:
            errors.append(f'{path}: expected one H1')
        if f'rel="canonical" href="{canonical}"' not in source:
            errors.append(f'{path}: incorrect canonical')
        if re.search(r'<meta[^>]+name="(?:robots|googlebot)"[^>]+content="[^"]*noindex', source, re.I):
            errors.append(f'{path}: listed page contains noindex')
        if canonical not in listed:
            errors.append(f'{path}: not in sitemap')
        for block in re.findall(r'<script[^>]*type="application/ld\+json"[^>]*>(.*?)</script>', source, re.S):
            json.loads(block)
        for ref in re.findall(r'(?:src|href)="(/(?:assets|updates-assets)/[^"?#]+)', source):
            if not (root / ref.lstrip('/')).is_file():
                errors.append(f'{path}: missing asset {ref}')
    for name in ('robots.txt', 'llms.txt', 'llms-full.txt', '_headers', '404.html'):
        if not (root / name).is_file():
            errors.append(f'{site}: missing {name}')
files, _ = read_worker()
listed = {node.text for node in ET.fromstring(files['/sitemap.xml'][0]).findall('.//{*}loc')}
json.loads(files['/site-knowledge.json'][0])
for route, source in pages(LINUX, files):
    count += 1
    canonical = 'https://tuxnestlinux.pages.dev' + route
    if canonical not in listed or f'rel="canonical" href="{canonical}"' not in source:
        errors.append(f'{route}: missing Linux canonical or sitemap entry')
    if len(re.findall(r'<h1\b', source, re.I)) != 1:
        errors.append(f'{route}: expected one Linux H1')
    for block in re.findall(r'<script[^>]*type="application/ld\+json"[^>]*>(.*?)</script>', source, re.S):
        json.loads(block)
    for asset in re.findall(r'(?:href|src)="(/assets/[^"?#]+)', source):
        if asset not in files:
            errors.append(f'{route}: missing Linux asset {asset}')
sync(check=True)
if errors:
    raise SystemExit('\n'.join(errors))
print(f'Validated {count} HTML content pages across {len(SITES)+1} complete sites.')
