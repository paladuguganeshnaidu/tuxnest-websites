"""Builder for the TuxNest SSH standalone site (tuxnestssh.pages.dev) and TuxNest Desktop GPU utilization page."""
from __future__ import annotations

import json
import re
import shutil
from pathlib import Path

from enterprise_content import (
    CLAIMS,
    INTRO_VIDEO_EMBED,
    INTRO_VIDEO_URL,
    MS_STORE_URL,
    VSCODE_MARKETPLACE_URL,
    build_enterprise_knowledge_json,
    build_enterprise_llms_txt,
    get_enterprise_faq_items,
    update_seo_meta,
)
from ui_components import (
    build_404_page,
    build_dashed_cta,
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
    corner_crosshairs,
    rail_spacer,
)

SSH_ORIGIN = "https://tuxnestssh.pages.dev"
GSV_TOKEN = "PGoKYGWP0GCamPo1DomvnLgz8CsFOt7qEPCDO7UR-lc"
SSH_INDEXNOW_KEY = "8c4a1d7f9b2e5034a1c6d8e9f0b23456"

HEADERS_TXT = """/*
  X-Content-Type-Options: nosniff
  Referrer-Policy: strict-origin-when-cross-origin
  Access-Control-Allow-Origin: *
/llms.txt
  Content-Type: text/plain; charset=utf-8
/llms-full.txt
  Content-Type: text/plain; charset=utf-8
/site-knowledge.json
  Content-Type: application/json; charset=utf-8
"""


def _render_ssh_shell(
    rel: str,
    title: str,
    desc: str,
    body_html: str,
    include_home_ld: bool = False,
) -> str:
    route = "/" if rel == "index.html" else "/" + rel.removesuffix("index.html")
    canonical = f"{SSH_ORIGIN}{route}"
    org_logo = "https://tuxnest.pages.dev/assets/media/tuxnest-icon-transparent.png"
    free_offer = {
        "@type": "Offer",
        "price": "0",
        "priceCurrency": "INR",
        "availability": "https://schema.org/InStock",
    }

    graph_ld = {
        "@context": "https://schema.org",
        "@graph": [
            {
                "@type": "Organization",
                "@id": "https://tuxnest.pages.dev/#organization",
                "name": "TuxNest",
                "url": "https://tuxnest.pages.dev/",
                "logo": org_logo,
                "sameAs": [
                    "https://tuxnest.pages.dev/",
                    "https://tuxnestdesktop.pages.dev/",
                    "https://tuxnestforvscode.pages.dev/",
                    "https://tuxnestlinux.pages.dev/",
                    "https://tuxnestssh.pages.dev/",
                ],
            },
            {
                "@type": "WebSite",
                "@id": f"{SSH_ORIGIN}/#website",
                "name": "TuxNest SSH",
                "url": f"{SSH_ORIGIN}/",
                "description": CLAIMS["tuxnestssh"],
                "publisher": {"@id": "https://tuxnest.pages.dev/#organization"},
                "inLanguage": "en-IN",
            },
            {
                "@type": "WebPage",
                "@id": f"{canonical}#webpage",
                "url": canonical,
                "name": title,
                "description": desc,
                "isPartOf": {"@id": f"{SSH_ORIGIN}/#website"},
                "publisher": {"@id": "https://tuxnest.pages.dev/#organization"},
                "inLanguage": "en-IN",
                "dateModified": "2026-12-18",
            },
            {
                "@type": "SoftwareApplication",
                "@id": f"{SSH_ORIGIN}/#software",
                "name": "TuxNest SSH",
                "url": f"{SSH_ORIGIN}/",
                "description": desc,
                "applicationCategory": "DeveloperApplication",
                "operatingSystem": "Linux, Windows, macOS",
                "offers": free_offer,
                "publisher": {"@id": "https://tuxnest.pages.dev/#organization"},
            },
        ],
    }

    extra_ld = ""
    if include_home_ld:
        faq_obj = {
            "@context": "https://schema.org",
            "@type": "FAQPage",
            "mainEntity": [
                {
                    "@type": "Question",
                    "name": q,
                    "acceptedAnswer": {"@type": "Answer", "text": re.sub(r"<[^>]+>", "", a)},
                }
                for q, a in get_enterprise_faq_items()
            ],
        }
        video_obj = {
            "@context": "https://schema.org",
            "@type": "VideoObject",
            "name": f"{title} — Working Demo & Intro",
            "description": desc,
            "thumbnailUrl": [f"{SSH_ORIGIN}/assets/media/tuxnest-social.jpg"],
            "uploadDate": "2026-11-17T00:00:00+05:30",
            "embedUrl": INTRO_VIDEO_EMBED,
            "contentUrl": INTRO_VIDEO_URL,
            "publisher": {"@type": "Organization", "name": "TuxNest", "url": "https://tuxnest.pages.dev/", "logo": org_logo},
        }
        extra_ld = (
            f'\n<script type="application/ld+json">{json.dumps(faq_obj, ensure_ascii=False)}</script>'
            f'\n<script type="application/ld+json">{json.dumps(video_obj, ensure_ascii=False)}</script>'
        )

    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="color-scheme" content="light">
<meta name="theme-color" content="#ffffff">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="robots" content="index,follow,max-snippet:-1,max-image-preview:large,max-video-preview:-1">
<meta name="google-site-verification" content="{GSV_TOKEN}">
<meta name="author" content="TuxNest">
<link rel="canonical" href="{canonical}">
<link rel="icon" href="/assets/media/tuxnest-icon-transparent.png" type="image/png">
<link rel="apple-touch-icon" href="/assets/media/tuxnest-icon-transparent.png">
<link rel="alternate" type="text/plain" title="TuxNest SSH AI summary" href="/llms.txt">
<link rel="alternate" type="text/plain" title="TuxNest SSH detailed AI reference" href="/llms-full.txt">
<link rel="alternate" type="application/json" title="TuxNest SSH product facts" href="/site-knowledge.json">
<meta property="og:type" content="website">
<meta property="og:site_name" content="TuxNest SSH">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{canonical}">
<meta property="og:locale" content="en_IN">
<meta property="og:image" content="{SSH_ORIGIN}/assets/media/tuxnest-social.jpg">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{title}">
<meta name="twitter:description" content="{desc}">
<meta name="twitter:image" content="{SSH_ORIGIN}/assets/media/tuxnest-social.jpg">
<script type="application/ld+json">{json.dumps(graph_ld, ensure_ascii=False)}</script>{extra_ld}
<link rel="stylesheet" href="/assets/css/tailwind-ui.css">
</head>
<body class="bg-white text-zinc-900 antialiased">
<a class="skip-link" href="#main">Skip to content</a>
{build_suite_bar("tuxnestssh")}
{build_header("tuxnestssh", route)}
<main id="main" class="overflow-x-clip">
{body_html}
</main>
{build_footer("tuxnestssh")}
<script src="/assets/js/tuxnest-ui.js" defer></script>
</body>
</html>
"""


def _subpage_hero(eyebrow: str, h1_text: str, lede: str) -> str:
    return (
        '<div class="px-auto">\n'
        '  <section class="relative mx-auto max-w-7xl border-x border-b border-zinc-200 px-4 py-14 sm:py-20 text-center bg-white">\n'
        '    <div class="bg-grid pointer-events-none absolute inset-0 -z-10" aria-hidden="true"></div>\n'
        f"    {corner_crosshairs(top=True, bottom=True)}\n"
        f'    <span class="inline-flex items-center rounded-full border border-zinc-200 bg-white px-3.5 py-1 text-xs font-medium text-zinc-600">{eyebrow}</span>\n'
        f'    <h1 class="mx-auto mt-5 max-w-4xl font-urbanist text-3xl sm:text-5xl font-bold tracking-tight text-zinc-950">{h1_text}</h1>\n'
        f'    <p class="mx-auto mt-4 max-w-2xl text-sm sm:text-base text-zinc-500 leading-relaxed">{lede}</p>\n'
        "  </section>\n"
        "</div>"
    )


def build_desktop_gpu_utilization_page(orig_desktop_index_html: str) -> str:
    """Build dedicated TuxNest Desktop GPU Utilization & Reasoning page matched to PrebuiltUI."""
    title = "TuxNest Desktop GPU Utilization &amp; LLM Sizing Matrix | 0.5B–1.7T"
    desc = "Run dedicated local reasoning and achieve full GPU &amp; LLM utilization in TuxNest Desktop—covering laptop-optimized 0.5B–14B models, 24GB–48GB workstations, MoE clusters, and TuxNest SSH cross-platform bridging."
    canonical = "https://tuxnestdesktop.pages.dev/gpu-utilization/"

    body = (
        _subpage_hero(
            "TUXNEST DESKTOP · DEDICATED REASONING & FULL GPU UTILIZATION",
            "Dedicated Reasoning &amp; Full GPU Utilization.",
            "Applications inside TuxNest Desktop run dedicated multi-step reasoning pipelines with full GPU and unified-memory utilization—matched cleanly to your laptop, workstation, or TuxNest SSH cluster from 0.5B up to 1.7T MoE.",
        )
        + rail_spacer()
        + build_gpu_utilization_and_matrix_section(is_desktop_page=True)
        + rail_spacer()
        + build_interactive_showcase("tuxnestdesktop")
        + build_prebuilt_faq_section("Desktop GPU &amp; LLM Sizing FAQ", get_enterprise_faq_items())
        + build_dashed_cta("tuxnestdesktop")
    )

    page_ld = {
        "@context": "https://schema.org",
        "@graph": [
            {
                "@type": "WebPage",
                "@id": f"{canonical}#webpage",
                "url": canonical,
                "name": "TuxNest Desktop GPU Utilization & LLM Sizing Matrix | 0.5B–1.7T",
                "description": desc,
                "isPartOf": {"@id": "https://tuxnestdesktop.pages.dev/#website"},
                "inLanguage": "en-IN",
                "dateModified": "2026-12-18",
            },
            {
                "@type": "FAQPage",
                "mainEntity": [
                    {
                        "@type": "Question",
                        "name": q,
                        "acceptedAnswer": {"@type": "Answer", "text": re.sub(r"<[^>]+>", "", a)},
                    }
                    for q, a in get_enterprise_faq_items()
                ],
            },
        ],
    }

    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="color-scheme" content="light">
<meta name="theme-color" content="#ffffff">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="robots" content="index,follow,max-snippet:-1,max-image-preview:large,max-video-preview:-1">
<meta name="google-site-verification" content="{GSV_TOKEN}">
<meta name="author" content="TuxNest">
<link rel="canonical" href="{canonical}">
<link rel="icon" href="https://tuxnest.pages.dev/assets/media/tuxnest-icon.png" type="image/png">
<meta property="og:type" content="website">
<meta property="og:site_name" content="TuxNest Desktop">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{canonical}">
<meta property="og:image" content="https://tuxnestdesktop.pages.dev/updates-assets/desktop.png">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{title}">
<meta name="twitter:description" content="{desc}">
<meta name="twitter:image" content="https://tuxnestdesktop.pages.dev/updates-assets/desktop.png">
<script type="application/ld+json">{json.dumps(page_ld, ensure_ascii=False)}</script>
<link rel="stylesheet" href="/assets/css/tailwind-ui.css">
</head>
<body class="bg-white text-zinc-900 antialiased">
<a class="skip" href="#content">Skip to content</a>
{build_suite_bar("tuxnestdesktop")}
{build_header("tuxnestdesktop", "/gpu-utilization/")}
<main id="content" class="overflow-x-clip">
{body}
</main>
{build_footer("tuxnestdesktop")}
<script src="/assets/js/tuxnest-ui.js" defer></script>
</body>
</html>
"""


def build_ssh_site(root: Path, font_files: list[Path], ui_js_src: Path, css_src: Path | None) -> None:
    """Create/update the entire sites/tuxnestssh static site cleanly."""
    site_dir = root / "sites" / "tuxnestssh"
    site_dir.mkdir(parents=True, exist_ok=True)

    # Copy media assets, fonts, and JS
    media_dest = site_dir / "assets" / "media"
    media_dest.mkdir(parents=True, exist_ok=True)
    src_media = root / "sites" / "tuxnest" / "assets" / "media"
    for fname in ("tuxnest-icon.webp", "tuxnest-icon-transparent.png", "tuxnest-social.jpg"):
        shutil.copy2(src_media / fname, media_dest / fname)

    fonts_dest = site_dir / "assets" / "fonts"
    fonts_dest.mkdir(parents=True, exist_ok=True)
    for f in font_files:
        shutil.copy2(f, fonts_dest / f.name)

    js_dest = site_dir / "assets" / "js" / "tuxnest-ui.js"
    js_dest.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy2(ui_js_src, js_dest)

    if css_src and css_src.exists():
        css_dest = site_dir / "assets" / "css" / "tailwind-ui.css"
        css_dest.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(css_src, css_dest)

    # GEO + Search files
    llms = build_enterprise_llms_txt("tuxnestssh")
    (site_dir / "llms.txt").write_text(llms, encoding="utf-8")
    (site_dir / "llms-full.txt").write_text(llms, encoding="utf-8")
    (site_dir / "site-knowledge.json").write_text(build_enterprise_knowledge_json("tuxnestssh"), encoding="utf-8")
    (site_dir / "_headers").write_text(HEADERS_TXT, encoding="utf-8")
    (site_dir / f"{SSH_INDEXNOW_KEY}.txt").write_text(SSH_INDEXNOW_KEY, encoding="utf-8")
    (site_dir / "robots.txt").write_text(
        f"User-agent: *\nAllow: /\n\nSitemap: {SSH_ORIGIN}/sitemap.xml\n", encoding="utf-8"
    )
    (site_dir / "404.html").write_text(build_404_page("tuxnestssh"), encoding="utf-8")

    # Pages
    home_body = (
        build_prebuilt_hero("tuxnestssh")
        + build_marquee_bar()
        + rail_spacer()
        + build_ecosystem_logos_grid("tuxnestssh")
        + rail_spacer()
        + build_gpu_utilization_and_matrix_section(is_desktop_page=False)
        + rail_spacer()
        + build_video_showcase()
        + rail_spacer()
        + build_interactive_showcase("tuxnestssh")
        + build_prebuilt_faq_section("Frequently Asked Questions", get_enterprise_faq_items())
        + build_dashed_cta("tuxnestssh")
    )

    gpu_sizing_body = (
        _subpage_hero(
            "0.5B LAPTOP MODELS TO 1.7T MOE CLUSTERS",
            "LLM Parameter &amp; GPU Memory Sizing Matrix.",
            "Every workload matched cleanly to hardware: laptop-optimized small LLMs (0.5B–14B), dedicated single and dual-GPU workstations (22B–72B), and multi-node H100/H200 clusters (120B–1.7T MoE).",
        )
        + rail_spacer()
        + build_gpu_utilization_and_matrix_section(is_desktop_page=False)
        + build_dashed_cta("tuxnestssh")
    )

    startups_body = (
        _subpage_hero(
            "STARTUP AI COST ELIMINATION · ZERO GPU EXPERTISE NEEDED",
            "Cut Startup AI Costs With Zero DevOps or GPU Knowledge.",
            "Founders and engineering teams do not need CUDA engineers or Linux sysadmins. TuxNest SSH provides a unified interface across Linux, Windows, and macOS that connects your team to owned or rented GPUs in minutes.",
        )
        + rail_spacer()
        + '<div class="px-auto"><section class="mx-auto max-w-7xl border-x border-b border-zinc-200 bg-white grid grid-cols-1 md:grid-cols-3 border-l border-zinc-200">'
        '<div class="border-r border-b border-zinc-200 p-6 sm:p-8"><span class="text-xs font-semibold text-indigo-700">01 · ZERO CLI COMPLEXITY</span><h2 class="mt-2 font-urbanist text-xl font-semibold text-zinc-950">Visual Tunnel Provisioning</h2><p class="mt-2 text-sm text-zinc-600">Generate verified SSH keys, map remote inference ports safely, and inspect active GPUs without touching raw config files.</p></div>'
        '<div class="border-r border-b border-zinc-200 p-6 sm:p-8"><span class="text-xs font-semibold text-indigo-700">02 · CAPACITY AUTO-MATCH</span><h2 class="mt-2 font-urbanist text-xl font-semibold text-zinc-950">Smart Model Selection</h2><p class="mt-2 text-sm text-zinc-600">Enter your available VRAM or select your laptop/server preset—TuxNest recommends the highest-accuracy model architecture that fits cleanly.</p></div>'
        '<div class="border-r border-b border-zinc-200 p-6 sm:p-8"><span class="text-xs font-semibold text-indigo-700">03 · PREDICTABLE COSTS</span><h2 class="mt-2 font-urbanist text-xl font-semibold text-zinc-950">Eliminate Token Bills</h2><p class="mt-2 text-sm text-zinc-600">Replace unpredictable per-token cloud SaaS billing with full utilization of your own workstations, startup credits, or dedicated servers.</p></div>'
        "</section></div>"
        + rail_spacer()
        + build_gpu_utilization_and_matrix_section(is_desktop_page=False)
        + build_dashed_cta("tuxnestssh")
    )

    platforms_body = (
        _subpage_hero(
            "CROSS-PLATFORM SSH CONTROL INTERFACE",
            "Native Interface Across Linux, Windows &amp; macOS.",
            "One consistent orchestration experience across every engineer’s machine—driving local small LLMs on laptops or encrypted remote GPUs over SSH.",
        )
        + rail_spacer()
        + '<div class="px-auto"><section class="mx-auto max-w-7xl border-x border-b border-zinc-200 bg-white grid grid-cols-1 md:grid-cols-3 border-l border-zinc-200">'
        '<div class="border-r border-b border-zinc-200 p-6 sm:p-8"><span class="text-xs font-semibold text-indigo-700">LINUX WORKSTATIONS</span><h2 class="mt-2 font-urbanist text-xl font-semibold text-zinc-950">Ubuntu · Debian · Fedora · Arch</h2><p class="mt-2 text-sm text-zinc-600">Guided SSH host keys, systemd-friendly Ollama/vLLM endpoints, and direct pairs with TuxNest Linux.</p></div>'
        '<div class="border-r border-b border-zinc-200 p-6 sm:p-8"><span class="text-xs font-semibold text-indigo-700">WINDOWS 10 &amp; 11</span><h2 class="mt-2 font-urbanist text-xl font-semibold text-zinc-950">Built Alongside TuxNest Desktop</h2><p class="mt-2 text-sm text-zinc-600">Zero-code Windows bridge connecting TuxNest Desktop and VS Code directly to Linux GPU boxes.</p></div>'
        '<div class="border-r border-b border-zinc-200 p-6 sm:p-8"><span class="text-xs font-semibold text-indigo-700">MACOS · APPLE SILICON</span><h2 class="mt-2 font-urbanist text-xl font-semibold text-zinc-950">Unified Memory + Remote GPU</h2><p class="mt-2 text-sm text-zinc-600">Leverage unified memory locally on MacBooks or offload heavy 70B–1.7T MoE runs over SSH seamlessly.</p></div>'
        "</section></div>"
        + rail_spacer()
        + build_interactive_showcase("tuxnestssh")
        + build_dashed_cta("tuxnestssh")
    )

    arch_body = (
        _subpage_hero(
            "SPLIT-PLANE SECURITY & FULL GPU UTILIZATION",
            "Local Workspace Sovereignty. Remote Heavy Compute.",
            "Keep proprietary source code, files, and human approval gates inside your local workstation while forwarding encrypted model inference to dedicated GPU nodes.",
        )
        + rail_spacer()
        + build_interactive_showcase("tuxnestssh")
        + rail_spacer()
        + build_video_showcase()
        + build_dashed_cta("tuxnestssh")
    )

    faq_body = (
        _subpage_hero(
            "FREQUENTLY ASKED QUESTIONS · TUXNEST SSH",
            "Architecture, Hardware Sizing &amp; Startup Deployment FAQ.",
            "Answers on laptop optimization, 0.5B–1.7T GPU capacity selection, Linux/Windows/macOS UI workflows, and security boundaries.",
        )
        + build_prebuilt_faq_section("TuxNest SSH Questions", get_enterprise_faq_items())
        + build_dashed_cta("tuxnestssh")
    )

    pages_spec = [
        (
            "index.html",
            "TuxNest SSH | India’s First Zero-Ops Cross-Platform SSH GPU AI Orchestrator",
            "TuxNest SSH is India’s First Zero-Ops Cross-Platform SSH GPU AI Orchestrator for Linux, Windows, and macOS—scaling dedicated reasoning from 0.5B laptops to 1.7T MoE clusters with zero GPU expertise required.",
            home_body,
            True,
        ),
        (
            "gpu-sizing/index.html",
            "TuxNest SSH GPU Sizing Matrix | 0.5B Laptops to 1.7T MoE Clusters",
            "Exact LLM parameter to VRAM/RAM requirements from 0.5B (2GB VRAM) to 1.7T MoE (1.5TB+ VRAM), pairing laptop optimization and owned GPU hardware with TuxNest architectures.",
            gpu_sizing_body,
            False,
        ),
        (
            "startups/index.html",
            "TuxNest SSH for Startups | Slash AI API Costs Without GPU Expertise",
            "Cut startup AI spending completely with TuxNest SSH—a zero-knowledge cross-platform interface for Linux, Windows, and macOS that orchestrates local and remote GPUs cleanly.",
            startups_body,
            False,
        ),
        (
            "platforms/index.html",
            "TuxNest SSH Platforms | Unified UI for Linux, Windows &amp; macOS",
            "Native guided SSH GPU orchestration interface across Linux, Windows, and macOS—eliminating complex CLI tunnels for startups and engineering teams.",
            platforms_body,
            False,
        ),
        (
            "architecture/index.html",
            "TuxNest SSH Architecture | Split-Plane Security &amp; GPU Saturation",
            "How TuxNest SSH keeps repositories and execution approvals local while utilizing remote single-GPU, multi-GPU, and multi-node H100/H200 clusters.",
            arch_body,
            False,
        ),
        (
            "faq/index.html",
            "TuxNest SSH FAQ | Cross-Platform GPU &amp; Small-LLM Questions",
            "Frequently asked questions covering TuxNest SSH cross-platform interfaces (Linux, Windows, macOS), startup cost reduction, and 0.5B–1.7T VRAM scaling.",
            faq_body,
            True,
        ),
    ]

    sitemap_urls = []
    for rel, title, desc, body, include_ld in pages_spec:
        html_out = _render_ssh_shell(rel, title, desc, body, include_home_ld=include_ld)
        html_out = update_seo_meta(html_out, "tuxnestssh", rel) if rel == "index.html" else html_out
        out_path = site_dir / rel
        out_path.parent.mkdir(parents=True, exist_ok=True)
        out_path.write_text(html_out, encoding="utf-8")
        route = "/" if rel == "index.html" else "/" + rel.removesuffix("index.html")
        sitemap_urls.append(f"<url><loc>{SSH_ORIGIN}{route}</loc><lastmod>2026-12-18</lastmod></url>")

    sitemap_xml = (
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        + "\n".join(sitemap_urls)
        + "\n</urlset>\n"
    )
    (site_dir / "sitemap.xml").write_text(sitemap_xml, encoding="utf-8")
