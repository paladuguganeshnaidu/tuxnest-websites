"""Compare published responses with the files from the deployed checkout."""
import subprocess
import sys
import time
import re
import xml.etree.ElementTree as ET
from pathlib import Path

site = sys.argv[1]
if site not in ('tuxnest', 'tuxnestdesktop', 'tuxnestforvscode', 'tuxnestssh'):
    raise SystemExit('Unknown site')
root = Path(__file__).resolve().parents[1] / 'sites' / site
names = ['index.html', 'robots.txt', 'sitemap.xml', 'llms.txt', 'llms-full.txt', 'site-knowledge.json']
names = sorted(set(names + [p.relative_to(root).as_posix() for p in root.rglob('index.html')]))
if site == 'tuxnest':
    names += ['sitemap-2026.xml']
for name in names:
    path = '/' + name.removesuffix('index.html') if name.endswith('index.html') else '/' + name
    for attempt in range(6):
        response = subprocess.run(['curl', '-fsS', '--retry', '2', '--max-time', '25', '-D', '-', f'https://{site}.pages.dev{path}'], capture_output=True)
        raw_headers, sep, body = response.stdout.partition(b'\r\n\r\n')
        headers = raw_headers.decode('latin-1').lower()
        ok = bool(sep) and bool(re.search(r'^http/\S+ 200\b', headers)) and not re.search(r'^x-robots-tag:.*noindex', headers, re.M)
        if name.startswith('sitemap') and name.endswith('.xml'):
            ok = ok and bool(re.search(r'^content-type:.*(?:application|text)/xml', headers, re.M))
            if ok:
                ET.fromstring(body)
        if response.returncode == 0 and ok and body == (root / name).read_bytes():
            print(f'Verified {site}{path}')
            break
        if attempt == 5:
            raise SystemExit(f'Published response does not match source: {site}{path}')
        time.sleep(5)
response = subprocess.run(['curl', '-sS', '--max-time', '25', '-o', '/dev/null', '-w', '%{http_code}', f'https://{site}.pages.dev/missing-page-verification-1729'], capture_output=True, text=True)
if response.stdout != '404':
    raise SystemExit(f'Expected 404 for missing page; got {response.stdout}')
