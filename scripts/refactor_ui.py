"""Enterprise PrebuiltUI refactoring & AEO/GEO/SEO pipeline for all four TuxNest websites."""
from __future__ import annotations

import datetime
import email.utils
import json
import re
import shutil
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from enterprise_content import (
    CLAIMS,
    build_enterprise_knowledge_json,
    build_enterprise_llms_txt,
    build_enterprise_subpage_override,
    get_enterprise_faq_items,
    sanitize_enterprise_text,
    update_seo_meta,
)
from ssh_site_builder import build_desktop_gpu_utilization_page, build_ssh_site
from ui_components import (
    build_404_page,
    build_dashed_cta,
    build_ecosystem_directory_index,
    build_ecosystem_logos_grid,
    build_footer,
    build_gpu_utilization_and_matrix_section,
    build_header,
    build_interactive_showcase,
    build_marquee_bar,
    build_prebuilt_faq_section,
    build_prebuilt_hero,
    build_suite_bar,
    build_video_showcase,
    rail_spacer,
)

ROOT = Path(__file__).resolve().parents[1]
UI_JS_SRC = ROOT / "src" / "js" / "tuxnest-ui.js"
UI_CSS_SRC = ROOT / "src" / "styles" / "tuxnest-ui.css"

FONT_FILES = [
    ROOT / "node_modules" / "geist" / "dist" / "fonts" / "geist-sans" / "Geist-Variable.woff2",
    ROOT / "node_modules" / "geist" / "dist" / "fonts" / "geist-mono" / "GeistMono-Variable.woff2",
    ROOT / "node_modules" / "@fontsource-variable" / "urbanist" / "files" / "urbanist-latin-wght-normal.woff2",
    ROOT / "node_modules" / "@fontsource-variable" / "urbanist" / "files" / "urbanist-latin-wght-italic.woff2",
]

GOOGLE_FONTS_LINK = (
    '<link rel="preconnect" href="https://fonts.googleapis.com">\n'
    '<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>\n'
    '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Geist:wght@400..700&family=Geist+Mono:wght@400..600&family=Urbanist:ital,wght@0,400..800;1,400..800&display=swap">'
)


BASELINE_REF = "15c978b"


def git_read(rel_path: str) -> str:
    res = subprocess.run(
        ["git", "show", f"{BASELINE_REF}:{rel_path}"],
        cwd=ROOT,
        capture_output=True,
        check=True,
    )
    return res.stdout.decode("utf-8")


def clean_head(orig_html: str, css_href: str, include_google_fonts: bool = False) -> str:
    m = re.search(r"<head\b[^>]*>(.*?)</head>", orig_html, re.S | re.I)
    if not m:
        raise ValueError("Missing <head> block")
    head = m.group(1)
    head = re.sub(r"<style\b[^>]*>.*?</style>", "", head, flags=re.S | re.I)
    head = re.sub(
        r'<link\b[^>]*rel=["\']stylesheet["\'][^>]*>', "", head, flags=re.I
    )
    head = re.sub(r"\n{3,}", "\n", head).strip()
    fonts = f"\n{GOOGLE_FONTS_LINK}" if include_google_fonts else ""
    return f'<head>\n{head}{fonts}\n<link rel="stylesheet" href="{css_href}">\n</head>'


def extract_main(orig_html: str) -> str:
    m = re.search(r"<main\b[^>]*>(.*?)</main>", orig_html, re.S | re.I)
    if not m:
        raise ValueError("Missing <main> block")
    return m.group(1)


def upgrade_faq_details_markup(html_str: str) -> str:
    chevron = (
        '<svg class="tn-faq-chevron size-4 shrink-0 text-zinc-500 transition-transform duration-200" '
        'viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">'
        '<path d="m6 9 6 6 6-6"/></svg>'
    )

    def _repl(match: re.Match[str]) -> str:
        inner = match.group(1)
        if "tn-faq-chevron" in inner:
            return match.group(0)
        inner = re.sub(
            r"<summary\b([^>]*)>(.*?)</summary>",
            lambda sm: (
                f'<summary class="flex cursor-pointer items-center justify-between gap-4 p-4 text-sm sm:text-base font-medium text-zinc-900 hover:bg-zinc-100 transition-colors">'
                f"<span>{sm.group(2)}</span>{chevron}</summary>"
            ),
            inner,
            count=1,
            flags=re.S | re.I,
        )
        return f'<details class="tn-faq-item rounded-md border border-zinc-200 bg-gray-50 overflow-hidden">{inner}</details>'

    return re.sub(r"<details\b[^>]*>(.*?)</details>", _repl, html_str, flags=re.S | re.I)


def build_enterprise_faq_items(site_key: str) -> list[tuple[str, str]]:
    return get_enterprise_faq_items(site_key)


def strip_legacy_faq_and_dups(main: str, strip_discovery: bool = False) -> str:
    patterns = [
        r'<section class="new-section section">\s*<div class="new-shell container tn-wrap">\s*<h2>TuxNest: quick answers</h2>.*?</section>',
        r'<section id="product-answers".*?</section>',
        r'<section class="tn-section">\s*<div class="tn-wrap">\s*<h2>Questions worth answering before you install</h2>.*?</section>',
        r'<section class="section soft">\s*<div class="shell">\s*<div class="section-head[^>]*>.*?One mascot\. One message\..*?</section>',
        r'<section class="section\s*">\s*<div class="wrap">\s*<div class="section-head">.*?One mascot\. Three existing experiences\..*?</section>',
        r'<section class="section soft">\s*<div class="wrap">\s*<div class="section-head">.*?Original TuxNest media.*?</section>',
        r'<section class="section\s*">\s*<div class="wrap">\s*<div class="section-head">.*?A clear distinction between products and plans\..*?</section>',
    ]
    if strip_discovery:
        patterns.extend([
            r'<section aria-labelledby="tn-discovery-heading".*?</section>',
            r'<section[^>]*class="[^"]*tn-discovery-band[^"]*".*?</section>',
        ])
    for pat in patterns:
        main = re.sub(pat, "", main, flags=re.S | re.I)
    return main


def enhance_common_html(content: str) -> str:
    content = re.sub(
        r'<section aria-labelledby="tn-discovery-heading"[^>]*>',
        '<section aria-labelledby="tn-discovery-heading" '
        'class="border-b border-zinc-200 bg-zinc-50/40 py-12 px-4 sm:px-8">',
        content,
    )
    content = content.replace(
        'style="max-width:1100px;margin:auto"',
        'class="mx-auto max-w-5xl"',
    )
    content = content.replace(
        'style="display:flex;flex-wrap:wrap;gap:12px"',
        'class="mt-5 flex flex-wrap gap-2.5"',
    )
    content = re.sub(
        r'style="display:inline-block;border:1px solid #d5e3f7;padding:10px 15px;border-radius:999px;color:#075cc7;text-decoration:underline"',
        'class="inline-flex items-center rounded-md border border-zinc-200 bg-white px-3.5 py-1.5 text-xs sm:text-sm text-zinc-700 hover:border-zinc-400 hover:text-zinc-950 transition-colors"',
        content,
    )
    content = content.replace(
        '<h2 id="tn-discovery-heading" class="tn-discovery-enter">',
        '<h2 id="tn-discovery-heading" class="font-urbanist text-2xl sm:text-3xl font-semibold tracking-tight text-zinc-950">',
    )
    # Remove any accidental inline video film loops in favor of the clean official YouTube demo showcase
    content = upgrade_faq_details_markup(content)
    return sanitize_enterprise_text(content)


def wrap_in_rail(inner_html: str) -> str:
    if not inner_html.strip():
        return ""
    return (
        '<div class="px-auto">\n'
        '  <div class="mx-auto max-w-7xl border-x border-zinc-200 bg-white">\n'
        f"    {inner_html}\n"
        "  </div>\n"
        "</div>"
    )


def refactor_tuxnest_page(rel: str, orig_html: str) -> str:
    if rel == "404.html":
        return build_404_page("tuxnest")

    head = sanitize_enterprise_text(clean_head(orig_html, "/assets/css/tailwind-ui.css"))
    override = build_enterprise_subpage_override("tuxnest", rel)
    if override is not None:
        composed = wrap_in_rail(override) + build_dashed_cta("tuxnest")
    else:
        main = extract_main(orig_html)
        main = re.sub(
            r'(<div class="new-actions">.*?</div>)\s*<p>TuxNest is an India-built local-first AI ecosystem.*?</p>',
            r"\1",
            main,
            flags=re.S,
        )
        if rel == "index.html":
            svg_match = re.search(r'<svg class="aurora-character"[^>]*>.*?</svg>', main, re.S)
            aurora_svg = svg_match.group(0).replace('width="620" height="620"', 'width="200" height="200"') if svg_match else ""
            aurora_svg = aurora_svg.replace('class="aurora-character"', 'class="aurora-character tn-aurora-character"')
            main = re.sub(r'<section class="new-hero aurora-hero">.*?</section>', "", main, count=1, flags=re.S)
            main = re.sub(r'<section class="new-section soft">\s*<div class="new-shell">\s*<p class="new-eyebrow">One connected family</p>.*?</section>', "", main, count=1, flags=re.S)
            main = re.sub(r'<section class="new-section\s*">\s*<div class="new-shell">\s*<p class="new-eyebrow">Product reality</p>.*?</section>', "", main, count=1, flags=re.S)
            main = strip_legacy_faq_and_dups(main)
            main = enhance_common_html(main)
            composed = (
                build_prebuilt_hero("tuxnest", aurora_svg=aurora_svg)
                + build_marquee_bar("tuxnest")
                + rail_spacer()
                + build_ecosystem_logos_grid("tuxnest")
                + rail_spacer()
                + build_ecosystem_directory_index()
                + rail_spacer()
                + build_video_showcase("tuxnest")
                + rail_spacer()
                + build_interactive_showcase("tuxnest")
                + wrap_in_rail(main)
                + build_prebuilt_faq_section("Frequently Asked Questions", build_enterprise_faq_items("tuxnest"))
                + build_dashed_cta("tuxnest")
            )
        else:
            main = strip_legacy_faq_and_dups(main)
            main = enhance_common_html(main)
            composed = wrap_in_rail(main) + build_dashed_cta("tuxnest")

    cur_url = "/" + rel.removesuffix("index.html")
    out = f"""<!doctype html>
<html lang="en">
{head}
<body class="bg-white text-zinc-900 antialiased">
<a class="skip-link" href="#main">Skip to content</a>
{build_suite_bar("tuxnest")}
{build_header("tuxnest", cur_url)}
<main id="main" class="overflow-x-clip">
{composed}
</main>
{build_footer("tuxnest")}
<script src="/assets/js/tuxnest-ui.js" defer></script>
</body>
</html>
"""
    return update_seo_meta(out, "tuxnest", rel)


def refactor_desktop_page(rel: str, orig_html: str) -> str:
    if rel == "404.html":
        return build_404_page("tuxnestdesktop")

    head = sanitize_enterprise_text(clean_head(orig_html, "/assets/css/tailwind-ui.css"))
    main = extract_main(orig_html)
    main = main.replace(
        'style="font-size:clamp(40px,4vw,62px);line-height:1.07;letter-spacing:-.06em;margin:0 0 22px"',
        'class="font-urbanist text-3xl sm:text-4xl font-semibold tracking-tight text-zinc-950 mb-4"',
    )
    main = main.replace('style="color:#85b5ff"', "")

    if rel == "index.html":
        main = re.sub(r'<section class="hero">.*?</section>', "", main, count=1, flags=re.S)
        main = re.sub(r'<section class="section soft"><div class="container"><div class="callout".*?</section>', "", main, count=1, flags=re.S)
        main = re.sub(r"TuxNest SSH pairing", "Dedicated GPU Scaling", main)
        main = re.sub(r"TuxNest SSH", "local &amp; remote GPU", main)
        main = strip_legacy_faq_and_dups(main, strip_discovery=True)
        main = enhance_common_html(main)
        main = main.replace('loading="lazy" src="/updates-assets/desktop.png"', 'src="/updates-assets/desktop.png"')

        composed = (
            build_prebuilt_hero("tuxnestdesktop")
            + build_marquee_bar("tuxnestdesktop")
            + rail_spacer()
            + build_ecosystem_logos_grid("tuxnestdesktop")
            + rail_spacer()
            + build_gpu_utilization_and_matrix_section(is_desktop_page=True)
            + rail_spacer()
            + build_video_showcase("tuxnestdesktop")
            + rail_spacer()
            + build_interactive_showcase("tuxnestdesktop")
            + wrap_in_rail(main)
            + build_prebuilt_faq_section("Frequently Asked Questions", build_enterprise_faq_items("tuxnestdesktop"))
            + build_dashed_cta("tuxnestdesktop")
        )
    else:
        main = main.replace("https://tuxnestforvscode.pages.dev/releases/", "/release/")
        main = strip_legacy_faq_and_dups(main, strip_discovery=True)
        main = enhance_common_html(main)
        composed = wrap_in_rail(main) + build_dashed_cta("tuxnestdesktop")

    cur_url = "/" + rel.removesuffix("index.html")
    out = f"""<!doctype html>
<html lang="en">
{head}
<body class="bg-white text-zinc-900 antialiased">
<a class="skip" href="#content">Skip to content</a>
{build_suite_bar("tuxnestdesktop")}
{build_header("tuxnestdesktop", cur_url)}
<main id="content" class="overflow-x-clip">
{composed}
</main>
{build_footer("tuxnestdesktop")}
<script src="/assets/js/tuxnest-ui.js" defer></script>
</body>
</html>
"""
    return update_seo_meta(out, "tuxnestdesktop", rel)


def refactor_vscode_page(rel: str, orig_html: str) -> str:
    if rel == "404.html":
        return build_404_page("tuxnestforvscode")

    head = sanitize_enterprise_text(clean_head(orig_html, "/assets/css/tailwind-ui.css"))
    override = build_enterprise_subpage_override("tuxnestforvscode", rel)
    main_match = re.search(r"<main\b([^>]*)>(.*?)</main>", orig_html, re.S | re.I)
    if not main_match:
        raise ValueError(f"Missing <main> in {rel}")
    main_attrs = main_match.group(1)

    if override is not None:
        composed = wrap_in_rail(override) + build_dashed_cta("tuxnestforvscode")
    else:
        main = main_match.group(2)
        if rel == "index.html":
            main = re.sub(r'<section class="hero">.*?</section>', "", main, count=1, flags=re.S)
            main = re.sub(r'<section class="cta">.*?</section>', "", main, count=1, flags=re.S)
            main = strip_legacy_faq_and_dups(main, strip_discovery=True)
            main = enhance_common_html(main)

            composed = (
                build_prebuilt_hero("tuxnestforvscode")
                + build_marquee_bar("tuxnestforvscode")
                + rail_spacer()
                + build_ecosystem_logos_grid("tuxnestforvscode")
                + rail_spacer()
                + build_video_showcase("tuxnestforvscode")
                + rail_spacer()
                + build_interactive_showcase("tuxnestforvscode")
                + wrap_in_rail(main)
                + build_prebuilt_faq_section("Frequently Asked Questions", build_enterprise_faq_items("tuxnestforvscode"))
                + build_dashed_cta("tuxnestforvscode")
            )
        else:
            main = strip_legacy_faq_and_dups(main, strip_discovery=True)
            main = enhance_common_html(main)
            composed = wrap_in_rail(main) + build_dashed_cta("tuxnestforvscode")

    cur_url = "/" + rel.removesuffix("index.html")
    out = f"""<!doctype html>
<html lang="en">
{head}
<body class="bg-white text-zinc-900 antialiased">
<a class="skip-link" href="#content">Skip to content</a>
{build_suite_bar("tuxnestforvscode")}
{build_header("tuxnestforvscode", cur_url)}
<main{main_attrs}>
{composed}
</main>
{build_footer("tuxnestforvscode")}
<script src="/assets/js/tuxnest-ui.js" defer></script>
</body>
</html>
"""
    return update_seo_meta(out, "tuxnestforvscode", rel)


def refactor_linux_worker(compiled_css: str, ui_js: str) -> None:
    """Rebuild sites/tuxnestlinux/_worker.js cleanly with enterprise copy & PrebuiltUI design."""
    raw_worker = git_read("sites/tuxnestlinux/_worker.js")
    tmp_dump = subprocess.run(
        [
            "node",
            "-e",
            "const src = require('fs').readFileSync(0,'utf8');"
            "const files = new Function(src.split('export default')[0] + '; return FILES;')();"
            "process.stdout.write(JSON.stringify(files));",
        ],
        input=raw_worker,
        text=True,
        capture_output=True,
        check=True,
    )
    files: dict[str, list[str]] = json.loads(tmp_dump.stdout)

    new_files: dict[str, list[str]] = {}
    for route, (content, ctype) in files.items():
        if route == "/assets/linux.css":
            linux_css = re.sub(r"@font-face\{[^}]*\}", "", compiled_css)
            new_files[route] = [linux_css, "text/css; charset=utf-8"]
        elif route == "/assets/linux.js":
            new_files[route] = [ui_js, "application/javascript; charset=utf-8"]
        elif route == "/llms.txt" or route == "/llms-full.txt":
            new_files[route] = [build_enterprise_llms_txt("tuxnestlinux"), "text/plain; charset=utf-8"]
        elif route == "/sitemap.xml":
            updated_sm = re.sub(r"<lastmod>[^<]+</lastmod>", "<lastmod>2026-12-18</lastmod>", content)
            new_files[route] = [updated_sm, ctype]
        elif route == "/site-knowledge.json":
            new_files[route] = [build_enterprise_knowledge_json("tuxnestlinux"), "application/json; charset=utf-8"]
        elif ctype.startswith("text/html"):
            head = sanitize_enterprise_text(clean_head(content, "/assets/linux.css", include_google_fonts=True))
            override = build_enterprise_subpage_override("tuxnestlinux", route)
            if override is not None:
                composed = wrap_in_rail(override) + build_dashed_cta("tuxnestlinux")
            else:
                main = extract_main(content)
                if route == "/":
                    main = re.sub(r'<section class="hero">.*?</section>', "", main, count=1, flags=re.S)
                    main = strip_legacy_faq_and_dups(main, strip_discovery=True)
                    main = enhance_common_html(main)
                    composed = (
                        build_prebuilt_hero("tuxnestlinux")
                        + build_marquee_bar("tuxnestlinux")
                        + rail_spacer()
                        + build_ecosystem_logos_grid("tuxnestlinux")
                        + rail_spacer()
                        + build_video_showcase("tuxnestlinux")
                        + rail_spacer()
                        + build_interactive_showcase("tuxnestlinux")
                        + wrap_in_rail(main)
                        + build_prebuilt_faq_section("Frequently Asked Questions", build_enterprise_faq_items("tuxnestlinux"))
                        + build_dashed_cta("tuxnestlinux")
                    )
                else:
                    main = strip_legacy_faq_and_dups(main, strip_discovery=True)
                    main = enhance_common_html(main)
                    composed = wrap_in_rail(main) + build_dashed_cta("tuxnestlinux")

            new_html = f"""<!doctype html>
<html lang="en-IN">
{head}
<body class="bg-white text-zinc-900 antialiased">
<a href="#main" class="skip">Skip to content</a>
{build_suite_bar("tuxnestlinux")}
{build_header("tuxnestlinux", route)}
<main id="main" class="overflow-x-clip">
{composed}
</main>
{build_footer("tuxnestlinux")}
<script src="/assets/linux.js" defer></script>
</body>
</html>
"""
            new_files[route] = [update_seo_meta(new_html, "tuxnestlinux", route), ctype]
        else:
            new_files[route] = [content, ctype]

    fetch_part = raw_worker[raw_worker.index("export default") :]
    worker_out = f"const FILES={json.dumps(new_files, ensure_ascii=False)};\n{fetch_part}"
    (ROOT / "sites" / "tuxnestlinux" / "_worker.js").write_text(
        worker_out, encoding="utf-8"
    )


def compile_tailwind(out_path: Path) -> str:
    out_path.parent.mkdir(parents=True, exist_ok=True)
    cmd = ROOT / "node_modules" / ".bin" / "tailwindcss.cmd"
    subprocess.run(
        [str(cmd), "-i", str(UI_CSS_SRC), "-o", str(out_path), "--minify"],
        cwd=ROOT,
        check=True,
    )
    return out_path.read_text(encoding="utf-8")


def copy_fonts(site_dir: Path) -> None:
    fonts_dir = site_dir / "assets" / "fonts"
    fonts_dir.mkdir(parents=True, exist_ok=True)
    for src in FONT_FILES:
        shutil.copy2(src, fonts_dir / src.name)


def update_geo_files(site_key: str, site_dir: Path) -> None:
    llms = build_enterprise_llms_txt(site_key)
    (site_dir / "llms.txt").write_text(llms, encoding="utf-8")
    (site_dir / "llms-full.txt").write_text(llms, encoding="utf-8")
    (site_dir / "site-knowledge.json").write_text(
        build_enterprise_knowledge_json(site_key), encoding="utf-8"
    )
    sm_orig = git_read(f"sites/{site_key}/sitemap.xml")
    sm_new = re.sub(r"<lastmod>[^<]+</lastmod>", "<lastmod>2026-12-18</lastmod>", sm_orig)
    if site_key == "tuxnestdesktop" and "https://tuxnestdesktop.pages.dev/gpu-utilization/" not in sm_new:
        sm_new = sm_new.replace(
            "</urlset>",
            "<url><loc>https://tuxnestdesktop.pages.dev/gpu-utilization/</loc><lastmod>2026-12-18</lastmod></url>\n</urlset>",
        )
    (site_dir / "sitemap.xml").write_text(sm_new, encoding="utf-8")
    if site_key == "tuxnest":
        pub_dt = email.utils.format_datetime(
            datetime.datetime(2026, 12, 18, 0, 0, tzinfo=datetime.timezone.utc), usegmt=True
        )
        rss = (
            '<?xml version="1.0" encoding="UTF-8"?><rss version="2.0"><channel>'
            "<title>TuxNest Ecosystem Updates</title>"
            "<link>https://tuxnest.pages.dev/</link>"
            "<description>India’s First Hybrid-Compute Agentic AI Ecosystem — platform releases and architecture updates</description>"
            "<language>en-IN</language>"
            "<item>"
            "<title>TuxNest SSH Cross-Platform Orchestrator &amp; 0.5B–1.7T GPU Sizing Matrix</title>"
            "<link>https://tuxnestssh.pages.dev/</link>"
            "<guid>https://tuxnestssh.pages.dev/#2026-12-18</guid>"
            f"<pubDate>{pub_dt}</pubDate>"
            "<description>Launched TuxNest SSH across Linux, Windows, and macOS plus TuxNest Desktop dedicated reasoning and full GPU utilization across 0.5B–1.7T models.</description>"
            "</item>"
            "</channel></rss>\n"
        )
        (site_dir / "updates.xml").write_text(rss, encoding="utf-8")


def main() -> None:
    ui_js = UI_JS_SRC.read_text(encoding="utf-8")

    site_handlers = {
        "tuxnest": refactor_tuxnest_page,
        "tuxnestdesktop": refactor_desktop_page,
        "tuxnestforvscode": refactor_vscode_page,
    }

    for site_key, handler in site_handlers.items():
        site_dir = ROOT / "sites" / site_key
        js_dest = site_dir / "assets" / "js" / "tuxnest-ui.js"
        js_dest.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(UI_JS_SRC, js_dest)
        copy_fonts(site_dir)
        update_geo_files(site_key, site_dir)

        ls = subprocess.run(
            ["git", "ls-tree", "-r", "--name-only", BASELINE_REF, f"sites/{site_key}"],
            cwd=ROOT,
            text=True,
            capture_output=True,
            check=True,
        )
        html_paths = [p for p in ls.stdout.splitlines() if p.endswith(".html")]
        for git_path in html_paths:
            rel = git_path.removeprefix(f"sites/{site_key}/")
            orig = git_read(git_path)
            updated = handler(rel, orig)
            h1_count = len(re.findall(r"<h1\b", updated, re.I))
            if h1_count != 1:
                raise AssertionError(f"{site_key}/{rel}: expected 1 <h1>, got {h1_count}")
            (site_dir / rel).write_text(updated, encoding="utf-8")
        print(f"Refactored {len(html_paths)} enterprise HTML pages + GEO files for {site_key}")

    desktop_gpu_html = build_desktop_gpu_utilization_page(
        (ROOT / "sites" / "tuxnestdesktop" / "index.html").read_text(encoding="utf-8")
    )
    gpu_page_path = ROOT / "sites" / "tuxnestdesktop" / "gpu-utilization" / "index.html"
    gpu_page_path.parent.mkdir(parents=True, exist_ok=True)
    gpu_page_path.write_text(desktop_gpu_html, encoding="utf-8")
    print("Generated dedicated TuxNest Desktop /gpu-utilization/ page.")

    build_ssh_site(ROOT, FONT_FILES, UI_JS_SRC, None)
    refactor_linux_worker("/* pending */", ui_js)

    css_tuxnest = compile_tailwind(
        ROOT / "sites" / "tuxnest" / "assets" / "css" / "tailwind-ui.css"
    )
    for target_site in ("tuxnestdesktop", "tuxnestforvscode", "tuxnestssh"):
        dest_css = ROOT / "sites" / target_site / "assets" / "css" / "tailwind-ui.css"
        dest_css.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(
            ROOT / "sites" / "tuxnest" / "assets" / "css" / "tailwind-ui.css",
            dest_css,
        )

    build_ssh_site(ROOT, FONT_FILES, UI_JS_SRC, ROOT / "sites" / "tuxnest" / "assets" / "css" / "tailwind-ui.css")
    refactor_linux_worker(css_tuxnest, ui_js)
    print("Compiled PrebuiltUI Tailwind v4 CSS & enterprise metadata across all 5 sites.")


if __name__ == "__main__":
    main()
