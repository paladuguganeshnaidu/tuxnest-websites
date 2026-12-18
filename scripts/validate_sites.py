"""Validate complete deployable sites without external Python dependencies."""
import hashlib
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
    listed = {e.text for e in sitemap.findall('.//{*}loc')}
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
if errors:
    raise SystemExit('\n'.join(errors))
print(f'Validated {count} HTML content pages across {len(SITES)} complete sites.')
