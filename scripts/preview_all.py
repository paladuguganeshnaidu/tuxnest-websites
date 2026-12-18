"""Local multi-site preview server for reviewing all four TuxNest sites before pushing.

Serves:
  - http://localhost:8080/  Review Hub (links to every page across all 4 sites)
  - http://localhost:8081/  TuxNest Ecosystem (sites/tuxnest)
  - http://localhost:8082/  TuxNest Desktop (sites/tuxnestdesktop)
  - http://localhost:8083/  TuxNest for VS Code (sites/tuxnestforvscode)
  - http://localhost:8084/  TuxNest Linux (sites/tuxnestlinux/_worker.js)
"""
from __future__ import annotations

import functools
import http.server
import json
import pathlib
import subprocess
import threading

ROOT = pathlib.Path(__file__).resolve().parents[1]


def load_linux_files() -> dict[str, list[str]]:
    worker_js = (ROOT / "sites" / "tuxnestlinux" / "_worker.js").read_text(
        encoding="utf-8"
    )
    res = subprocess.run(
        [
            "node",
            "-e",
            "const s=require('fs').readFileSync(0,'utf8');"
            "const f=new Function(s.split('export default')[0]+'; return FILES;')();"
            "process.stdout.write(JSON.stringify(f));",
        ],
        input=worker_js,
        text=True,
        capture_output=True,
        check=True,
    )
    return json.loads(res.stdout)


def build_hub_html(linux_files: dict[str, list[str]]) -> str:
    sections = []
    static_sites = [
        ("TuxNest Ecosystem", "tuxnest", 8081),
        ("TuxNest Desktop", "tuxnestdesktop", 8082),
        ("TuxNest for VS Code", "tuxnestforvscode", 8083),
        ("TuxNest SSH", "tuxnestssh", 8085),
    ]
    for title, folder, port in static_sites:
        site_dir = ROOT / "sites" / folder
        pages = sorted(
            "/" + p.relative_to(site_dir).as_posix().removesuffix("index.html")
            for p in site_dir.rglob("*.html")
            if p.name != "404.html"
        )
        links = "".join(
            f'<a href="http://localhost:{port}{route}" target="_blank" '
            f'class="rounded-lg border border-slate-200 bg-slate-50 px-3 py-1.5 text-xs font-medium text-slate-700 hover:border-blue-300 hover:bg-blue-50 hover:text-blue-700">{route}</a>'
            for route in pages
        )
        sections.append(
            f'<section class="rounded-2xl border border-slate-200 bg-white p-6 shadow-xs">'
            f'<div class="flex flex-wrap items-center justify-between gap-3 border-b border-slate-100 pb-4">'
            f'<div><h2 class="text-lg font-bold text-slate-950">{title}</h2>'
            f'<p class="text-xs text-slate-500">sites/{folder} · {len(pages)} pages</p></div>'
            f'<a href="http://localhost:{port}/" target="_blank" class="rounded-full bg-[#1267e9] px-4 py-1.5 text-xs font-semibold text-white hover:bg-[#0c4fb5]">Open http://localhost:{port}/ &#8599;</a>'
            f'</div><div class="mt-4 flex flex-wrap gap-2">{links}</div></section>'
        )

    linux_routes = sorted(
        k for k, v in linux_files.items() if v[1].startswith("text/html")
    )
    linux_links = "".join(
        f'<a href="http://localhost:8084{route}" target="_blank" '
        f'class="rounded-lg border border-slate-200 bg-slate-50 px-3 py-1.5 text-xs font-medium text-slate-700 hover:border-blue-300 hover:bg-blue-50 hover:text-blue-700">{route}</a>'
        for route in linux_routes
    )
    sections.append(
        f'<section class="rounded-2xl border border-slate-200 bg-white p-6 shadow-xs">'
        f'<div class="flex flex-wrap items-center justify-between gap-3 border-b border-slate-100 pb-4">'
        f'<div><h2 class="text-lg font-bold text-slate-950">TuxNest Linux</h2>'
        f'<p class="text-xs text-slate-500">sites/tuxnestlinux/_worker.js · {len(linux_routes)} HTML routes</p></div>'
        f'<a href="http://localhost:8084/" target="_blank" class="rounded-full bg-[#1267e9] px-4 py-1.5 text-xs font-semibold text-white hover:bg-[#0c4fb5]">Open http://localhost:8084/ &#8599;</a>'
        f'</div><div class="mt-4 flex flex-wrap gap-2">{linux_links}</div></section>'
    )

    return f"""<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width,initial-scale=1">
  <title>TuxNest Local Review Hub</title>
  <link rel="stylesheet" href="http://localhost:8081/assets/css/tailwind-ui.css">
</head>
<body class="bg-slate-50 text-slate-950 antialiased">
  <main class="mx-auto max-w-6xl px-4 py-12 sm:px-6 lg:px-8 space-y-8">
    <header class="rounded-2xl border border-slate-200 bg-white p-6 sm:p-8 shadow-xs">
      <span class="inline-flex rounded-full bg-[#edf4ff] px-3 py-1 text-xs font-bold uppercase tracking-widest text-[#0c4fb5]">Pre-push local review</span>
      <h1 class="mt-3 text-3xl font-bold tracking-tight text-slate-950">TuxNest Websites · Local Preview Hub</h1>
      <p class="mt-2 text-sm sm:text-base text-slate-600">Review every refactored page across all four TuxNest sites before pushing to GitHub.</p>
    </header>
    {"".join(sections)}
  </main>
</body>
</html>"""


class QuietStaticHandler(http.server.SimpleHTTPRequestHandler):
    def end_headers(self) -> None:
        self.send_header("Access-Control-Allow-Origin", "*")
        super().end_headers()

    def log_message(self, format: str, *args: object) -> None:
        pass


def make_linux_handler(linux_files: dict[str, list[str]]):
    class LinuxWorkerHandler(http.server.BaseHTTPRequestHandler):
        def do_GET(self) -> None:
            path = self.path.split("?", 1)[0]
            if path != "/" and not path.endswith("/") and (path + "/") in linux_files:
                self.send_response(308)
                self.send_header("Location", path + "/")
                self.end_headers()
                return
            entry = linux_files.get(path)
            if not entry:
                self.send_response(404)
                self.send_header("Content-Type", "text/plain; charset=utf-8")
                self.end_headers()
                self.wfile.write(b"Not found - TuxNest Linux")
                return
            body, ctype = entry
            self.send_response(200)
            self.send_header("Content-Type", ctype)
            self.end_headers()
            self.wfile.write(body.encode("utf-8"))

        def log_message(self, format: str, *args: object) -> None:
            pass

    return LinuxWorkerHandler


def make_hub_handler(hub_html: str):
    class HubHandler(http.server.BaseHTTPRequestHandler):
        def do_GET(self) -> None:
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.end_headers()
            self.wfile.write(hub_html.encode("utf-8"))

        def log_message(self, format: str, *args: object) -> None:
            pass

    return HubHandler


def serve(server: http.server.ThreadingHTTPServer) -> None:
    server.serve_forever()


def main() -> None:
    linux_files = load_linux_files()
    hub_html = build_hub_html(linux_files)

    servers = [
        http.server.ThreadingHTTPServer(("127.0.0.1", 8080), make_hub_handler(hub_html)),
        http.server.ThreadingHTTPServer(
            ("127.0.0.1", 8081),
            functools.partial(QuietStaticHandler, directory=str(ROOT / "sites" / "tuxnest")),
        ),
        http.server.ThreadingHTTPServer(
            ("127.0.0.1", 8082),
            functools.partial(QuietStaticHandler, directory=str(ROOT / "sites" / "tuxnestdesktop")),
        ),
        http.server.ThreadingHTTPServer(
            ("127.0.0.1", 8083),
            functools.partial(QuietStaticHandler, directory=str(ROOT / "sites" / "tuxnestforvscode")),
        ),
        http.server.ThreadingHTTPServer(("127.0.0.1", 8084), make_linux_handler(linux_files)),
        http.server.ThreadingHTTPServer(
            ("127.0.0.1", 8085),
            functools.partial(QuietStaticHandler, directory=str(ROOT / "sites" / "tuxnestssh")),
        ),
    ]

    print("Preview servers running:")
    print("  Hub:      http://localhost:8080/")
    print("  TuxNest:  http://localhost:8081/")
    print("  Desktop:  http://localhost:8082/")
    print("  VS Code:  http://localhost:8083/")
    print("  Linux:    http://localhost:8084/")
    print("  SSH:      http://localhost:8085/")

    for srv in servers[1:]:
        t = threading.Thread(target=serve, args=(srv,), daemon=True)
        t.start()
    servers[0].serve_forever()


if __name__ == "__main__":
    main()
