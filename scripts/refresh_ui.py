"""Sync presentation assets without regenerating any marketing or reference content."""
from pathlib import Path
import base64
import html
import json
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
SITES = ROOT / 'sites'
SRC = ROOT / 'src'
LINUX = 'tuxnestlinux'
# Product label, accent, landscape tint
PRODUCTS = {
    'tuxnest': ('Ecosystem', '#5940c6', 0),
    'tuxnestdesktop': ('Desktop', '#1e56c1', -32),
    'tuxnestforvscode': ('VS Code', '#006a75', -68),
    'tuxnestssh': ('SSH', '#9b3265', 63),
    LINUX: ('Linux', '#a23d16', 131),
}
MARKER = '\n/* TuxNest presentation */\n'


def read_worker():
    source = (SITES / LINUX / '_worker.js').read_text()
    data, handler = source.removeprefix('const FILES=').split(';\nexport default', 1)
    return json.loads(data), handler


def pages(key, files):
    if key == LINUX:
        for route, (body, mime) in files.items():
            if mime.startswith('text/html'):
                yield route, body
    else:
        root = SITES / key
        for path in sorted(root.rglob('index.html')):
            yield '/' + path.relative_to(root).as_posix().removesuffix('index.html'), path.read_text()


def build_index(files):
    rows = []
    for key, (label, _, _) in PRODUCTS.items():
        for route, source in pages(key, files):
            url = f'https://{key}.pages.dev{route}'
            if f'rel="canonical" href="{url}"' not in source:
                raise ValueError(f'Unexpected canonical URL for {url}')
            title = html.unescape(re.search(r'<title>(.*?)</title>', source, re.S)[1]).strip()
            rows.append([label, title, url])
    rows.sort(key=lambda row: row[2].count('/'))
    return json.dumps(rows, ensure_ascii=False, indent=2) + '\n'


def sync(check=False):
    files, handler = read_worker()
    index = build_index(files)
    css = (SRC / 'styles/experience.css').read_text()
    js = (SRC / 'js/tuxnest-ui.js').read_text()
    landscape = (SRC / 'range.svg').read_text()
    mascot = (SRC / 'mascot.webp').read_bytes()
    stale = []

    def emit(path, body):
        data = body.encode() if isinstance(body, str) else body
        if not path.exists() or path.read_bytes() != data:
            if check:
                stale.append(str(path.relative_to(ROOT)))
            else:
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_bytes(data)

    for key, (_, accent, tint) in PRODUCTS.items():
        assets = SITES / key / 'assets'
        css_file = assets / 'css/tailwind-ui.css'
        original = files['/assets/linux.css'][0] if key == LINUX else css_file.read_text()
        base = original.split(MARKER)[0]
        image = '/assets/mascot.webp'
        if key == LINUX:
            # The original Linux worker serves UTF-8 strings only.
            image = 'data:image/webp;base64,' + base64.b64encode(mascot).decode()
        variables = f':root {{ --accent: {accent}; --tint: {tint}deg; --mascot: url("{image}"); }}\n'
        bundle = base + MARKER + variables + css
        if key == LINUX:
            files['/assets/linux.css'][0] = bundle
            files['/assets/linux.js'][0] = js
            files['/assets/range.svg'] = [landscape, 'image/svg+xml; charset=utf-8']
            files['/assets/page-index.json'] = [index, 'application/json; charset=utf-8']
            worker = 'const FILES=' + json.dumps(files, ensure_ascii=False) + ';\nexport default' + handler
            emit(SITES / key / '_worker.js', worker)
        else:
            emit(css_file, bundle)
            emit(assets / 'js/tuxnest-ui.js', js)
            emit(assets / 'page-index.json', index)
            emit(assets / 'range.svg', landscape)
            emit(assets / 'mascot.webp', mascot)
    if stale:
        raise SystemExit('Run python3 scripts/refresh_ui.py to update ' + ', '.join(stale))
    print(f'Checked {len(PRODUCTS)} product bundles and {len(json.loads(index))} search destinations.')


if __name__ == '__main__':
    sync('--check' in sys.argv)
