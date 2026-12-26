"""Compare published responses with the files from the deployed checkout."""
import subprocess
import sys
import time
from pathlib import Path

site = sys.argv[1]
if site not in ('tuxnest', 'tuxnestdesktop', 'tuxnestforvscode', 'tuxnestssh'):
    raise SystemExit('Unknown site')
root = Path(__file__).resolve().parents[1] / 'sites' / site
names = ['index.html', 'robots.txt', 'sitemap.xml', 'llms.txt', 'llms-full.txt', 'site-knowledge.json']
if site == 'tuxnestdesktop':
    names += ['current-features/index.html', 'previous-features/index.html']
for name in names:
    path = '/' + name.removesuffix('index.html') if name.endswith('index.html') else '/' + name
    for attempt in range(6):
        response = subprocess.run(['curl', '-fLsS', '--retry', '2', '--max-time', '25', f'https://{site}.pages.dev{path}'], capture_output=True)
        if response.returncode == 0 and response.stdout == (root / name).read_bytes():
            print(f'Verified {site}{path}')
            break
        if attempt == 5:
            raise SystemExit(f'Published response does not match source: {site}{path}')
        time.sleep(5)
response = subprocess.run(['curl', '-sS', '--max-time', '25', '-o', '/dev/null', '-w', '%{http_code}', f'https://{site}.pages.dev/missing-page-verification-1729'], capture_output=True, text=True)
if response.stdout != '404':
    raise SystemExit(f'Expected 404 for missing page; got {response.stdout}')
