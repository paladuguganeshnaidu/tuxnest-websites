"""Enterprise PrebuiltUI-modeled Tailwind CSS v4 component builders for all four TuxNest sites."""
from __future__ import annotations

MS_STORE_URL = "https://apps.microsoft.com/detail/9mwj3jmm9nhb?hl=en-US&gl=IN"
VSCODE_MARKETPLACE_URL = "https://marketplace.visualstudio.com/items?itemName=tuxnest.tuxnest-vscode"
INTRO_VIDEO_URL = "https://www.youtube.com/watch?v=KCp_XawG1fU"
INTRO_VIDEO_EMBED = "https://www.youtube-nocookie.com/embed/KCp_XawG1fU?rel=0"


def corner_crosshairs(top: bool = True, bottom: bool = True) -> str:
    """Signature PrebuiltUI rotated 45deg diamond markers at section rail intersections."""
    out = []
    if top:
        out.append(
            '<span class="pointer-events-none absolute -top-1.5 -left-1.5 z-20 size-2.5 rotate-45 border border-zinc-200 bg-white" aria-hidden="true"></span>'
            '<span class="pointer-events-none absolute -top-1.5 -right-1.5 z-20 size-2.5 rotate-45 border border-zinc-200 bg-white" aria-hidden="true"></span>'
        )
    if bottom:
        out.append(
            '<span class="pointer-events-none absolute -bottom-1.5 -left-1.5 z-20 size-2.5 rotate-45 border border-zinc-200 bg-white" aria-hidden="true"></span>'
            '<span class="pointer-events-none absolute -bottom-1.5 -right-1.5 z-20 size-2.5 rotate-45 border border-zinc-200 bg-white" aria-hidden="true"></span>'
        )
    return "".join(out)


def new_badge_with_ticks(label: str = "NEW") -> str:
    """PrebuiltUI corner-tick dashed badge."""
    tick = '<svg width="5" height="5" viewBox="0 0 5 5" class="fill-indigo-300 pointer-events-none absolute {pos}" aria-hidden="true"><path d="M2 0h1v2h2v1H3v2H2V3H0V2h2V0z"/></svg>'
    ticks = (
        tick.format(pos="-top-0.5 -left-0.5")
        + tick.format(pos="-top-0.5 -right-0.5")
        + tick.format(pos="-bottom-0.5 -left-0.5")
        + tick.format(pos="-bottom-0.5 -right-0.5")
    )
    return (
        '<span class="group relative ml-1.5 inline-flex items-center px-1.5 py-0.5 text-[11px] font-medium leading-none text-indigo-800 '
        'border border-dashed border-indigo-300/60 bg-indigo-400/10">'
        f"{ticks}{label}</span>"
    )


def rail_spacer() -> str:
    """PrebuiltUI empty architectural spacer band between major sections."""
    return (
        '<div class="px-auto"><div class="relative mx-auto h-12 sm:h-14 max-w-7xl border-x border-b border-zinc-200 bg-white">'
        f"{corner_crosshairs(top=False, bottom=True)}"
        "</div></div>"
    )


def build_suite_bar(site_key: str) -> str:
    """Top indigo-gradient enterprise announcement bar modeled directly on prebuiltui.com."""
    if site_key == "tuxnestdesktop":
        msg = (
            "INDIA’S FIRST LOCAL AGENTIC AI HARNESS FOR SMALL LLMS "
            '<span class="mx-1.5 text-indigo-200">·</span> '
            f'<a href="{MS_STORE_URL}" class="underline underline-offset-4 font-semibold hover:text-indigo-100">Get on Microsoft Store &#8599;</a>'
        )
        pill = "WIN 10 / 11"
    elif site_key == "tuxnestforvscode":
        msg = (
            "INDIA’S FIRST LOCAL AGENTIC CODING HARNESS FOR SMALL LLMS "
            '<span class="mx-1.5 text-indigo-200">·</span> '
            f'<a href="{VSCODE_MARKETPLACE_URL}" class="underline underline-offset-4 font-semibold hover:text-indigo-100">VS Code Marketplace &#8599;</a>'
        )
        pill = "VS CODE 1.106+"
    elif site_key == "tuxnestlinux":
        msg = (
            "INDIA’S FIRST LIGHTWEIGHT AGENTIC AI HARNESS FOR LINUX "
            '<span class="mx-1.5 text-indigo-200">·</span> '
            '<a href="/roadmap/" class="underline underline-offset-4 font-semibold hover:text-indigo-100">Explore roadmap &#8594;</a>'
        )
        pill = "LINUX HARNESS"
    elif site_key == "tuxnestssh":
        msg = (
            "INDIA’S FIRST ZERO-OPS CROSS-PLATFORM SSH GPU AI ORCHESTRATOR "
            '<span class="mx-1.5 text-indigo-200">·</span> '
            '<a href="/gpu-sizing/" class="underline underline-offset-4 font-semibold hover:text-indigo-100">Explore 0.5B–1.7T Matrix &#8594;</a>'
        )
        pill = "LINUX · WIN · MAC"
    else:
        msg = (
            "INDIA’S FIRST HYBRID-COMPUTE AGENTIC AI ECOSYSTEM "
            '<span class="mx-1.5 text-indigo-200">·</span> '
            f'<a href="{INTRO_VIDEO_URL}" class="underline underline-offset-4 font-semibold hover:text-indigo-100">Watch live demo &#8599;</a>'
        )
        pill = "LOCAL + SSH GPU"

    if site_key == "tuxnest":
        sites = [
            ("Ecosystem", "https://tuxnest.pages.dev/", True),
            ("Desktop", "https://tuxnestdesktop.pages.dev/", False),
            ("VS Code", "https://tuxnestforvscode.pages.dev/", False),
            ("SSH", "https://tuxnestssh.pages.dev/", False),
            ("Linux", "https://tuxnestlinux.pages.dev/", False),
        ]
        switcher = "".join(
            f'<a href="{u}" class="{"font-semibold text-white underline underline-offset-4" if act else "text-indigo-100 hover:text-white"} text-xs transition-colors">{lbl}</a>'
            for lbl, u, act in sites
        )
    else:
        switcher = (
            '<a href="https://tuxnest.pages.dev/" class="text-xs font-medium text-indigo-100 hover:text-white transition-colors">'
            "Part of TuxNest Ecosystem &#8594;</a>"
        )

    return (
        '<div class="bg-gradient-to-b from-indigo-600 to-indigo-700 text-white py-1.5 px-4 text-xs sm:text-sm" '
        'role="navigation" aria-label="TuxNest product suite">\n'
        '  <div class="mx-auto flex max-w-7xl flex-wrap items-center justify-between gap-2">\n'
        '    <div class="flex flex-wrap items-center gap-2 font-medium">\n'
        f"      <span>{msg}</span>\n"
        f'      <span class="rounded-full bg-white/15 px-2.5 py-0.5 text-[11px] font-semibold tracking-wide tabular-nums">{pill}</span>\n'
        "    </div>\n"
        f'    <div class="hidden md:flex items-center gap-4">{switcher}</div>\n'
        "  </div>\n"
        "</div>"
    )


def get_logo_src(site_key: str) -> str:
    if site_key == "tuxnest":
        return "/assets/media/tuxnest-icon-transparent.png"
    if site_key == "tuxnestdesktop":
        return "https://tuxnest.pages.dev/assets/media/tuxnest-icon.png"
    if site_key in ("tuxnestforvscode", "tuxnestssh"):
        return "/assets/media/tuxnest-icon.webp"
    return "https://tuxnest.pages.dev/assets/media/tuxnest-icon.webp"


def build_header(site_key: str, current_rel: str) -> str:
    """Sticky frosted PrebuiltUI navbar aligned to the 1184px framed rail (no GitHub/private links)."""
    norm_rel = "/" + current_rel.strip("/") + ("/" if current_rel.strip("/") else "")
    logo_src = get_logo_src(site_key)

    brand_labels = {
        "tuxnest": ("tuxnest", None),
        "tuxnestdesktop": ("tuxnest", "desktop"),
        "tuxnestforvscode": ("tuxnest", "vscode"),
        "tuxnestlinux": ("tuxnest", "linux"),
        "tuxnestssh": ("tuxnest", "ssh"),
    }
    main_word, sub_word = brand_labels.get(site_key, ("tuxnest", None))
    sub_html = (
        f'<span class="font-normal text-zinc-500 ml-1">{sub_word}</span>'
        if sub_word
        else ""
    )

    logo_html = (
        f'<a href="/" class="inline-flex items-center gap-2.5 shrink-0" aria-label="TuxNest home">'
        f'<img src="{logo_src}" width="32" height="32" alt="TuxNest" class="h-8 w-8 object-contain">'
        f'<span class="font-urbanist text-xl font-bold tracking-tight text-zinc-950">{main_word}{sub_html}</span>'
        "</a>"
    )

    play_icon = (
        '<svg class="size-3.5 shrink-0" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true">'
        '<path d="M8 5.14v14l11-7-11-7z"/>'
        "</svg>"
    )

    if site_key == "tuxnest":
        nav_items = [
            ("/", "Ecosystem", False),
            ("/platform/", "Products", False),
            ("/local-first-ai/", "Architecture", False),
            ("/remote-gpu/", "Remote GPU", False),
            ("/enterprise/", "Enterprise", True),
            ("/faq/", "FAQ", False),
        ]
        cta_href = "/platform/"
        cta_text = "Explore Suite"
        cta_icon = ""
        util_link = f'<a href="{INTRO_VIDEO_URL}" class="hidden lg:inline-flex items-center gap-1.5 text-sm text-zinc-600 hover:text-zinc-950 whitespace-nowrap">{play_icon}Watch Demo</a>'
        mobile_extra = [
            (INTRO_VIDEO_URL, "Watch Demo Video"),
            ("https://tuxnestdesktop.pages.dev/", "TuxNest Desktop"),
            ("https://tuxnestforvscode.pages.dev/", "TuxNest for VS Code"),
            ("https://tuxnestlinux.pages.dev/", "TuxNest Linux"),
        ]
    elif site_key == "tuxnestdesktop":
        nav_items = [
            ("/", "Home", False),
            ("/product/", "Harness", False),
            ("/gpu-utilization/", "GPU Matrix", True),
            ("/download/", "Download", False),
            ("/guides/", "Workflows", False),
            ("/privacy/", "Security", False),
        ]
        cta_href = MS_STORE_URL
        cta_text = "Microsoft Store"
        cta_icon = ""
        util_link = f'<a href="{INTRO_VIDEO_URL}" class="hidden lg:inline-flex items-center gap-1.5 text-sm text-zinc-600 hover:text-zinc-950 whitespace-nowrap">{play_icon}Watch Demo</a>'
        mobile_extra = [
            (INTRO_VIDEO_URL, "Watch Demo Video"),
            ("/remote-gpu/", "Remote GPU Guide"),
            ("https://tuxnest.pages.dev/", "TuxNest Ecosystem"),
        ]
    elif site_key == "tuxnestssh":
        nav_items = [
            ("/", "Overview", False),
            ("/gpu-sizing/", "GPU Matrix", True),
            ("/startups/", "Startups", False),
            ("/platforms/", "Linux · Win · Mac", False),
            ("/architecture/", "Architecture", False),
            ("/faq/", "FAQ", False),
        ]
        cta_href = "/gpu-sizing/"
        cta_text = "GPU Sizing Matrix"
        cta_icon = ""
        util_link = f'<a href="{INTRO_VIDEO_URL}" class="hidden lg:inline-flex items-center gap-1.5 text-sm text-zinc-600 hover:text-zinc-950 whitespace-nowrap">{play_icon}Watch Demo</a>'
        mobile_extra = [
            (INTRO_VIDEO_URL, "Watch Demo Video"),
            ("https://tuxnest.pages.dev/", "TuxNest Ecosystem"),
        ]
    elif site_key == "tuxnestforvscode":
        nav_items = [
            ("/", "Home", False),
            ("/vscode/", "Harness", False),
            ("/documentation/", "Docs", False),
            ("/models/", "Small LLMs", False),
            ("/remote-gpu/", "Remote GPU", True),
            ("/enterprise/", "Enterprise", False),
        ]
        cta_href = VSCODE_MARKETPLACE_URL
        cta_text = "Install Extension"
        cta_icon = ""
        util_link = f'<a href="{INTRO_VIDEO_URL}" class="hidden lg:inline-flex items-center gap-1.5 text-sm text-zinc-600 hover:text-zinc-950 whitespace-nowrap">{play_icon}Watch Demo</a>'
        mobile_extra = [
            (INTRO_VIDEO_URL, "Watch Demo Video"),
            ("/product/", "Harness Overview"),
            ("/gpu/", "GPU Connection"),
            ("/use-cases/", "Use Cases"),
            ("/releases/", "Releases"),
            ("/articles/", "Guides"),
            ("/download/", "Download"),
        ]
    else:  # tuxnestlinux
        nav_items = [
            ("/", "Overview", False),
            ("/features/", "Harness", False),
            ("/how-it-works/", "Architecture", False),
            ("/hardware/", "Hardware", False),
            ("/roadmap/", "Roadmap", True),
            ("/faq/", "FAQ", False),
        ]
        cta_href = "/roadmap/"
        cta_text = "Linux Roadmap"
        cta_icon = ""
        util_link = f'<a href="{INTRO_VIDEO_URL}" class="hidden lg:inline-flex items-center gap-1.5 text-sm text-zinc-600 hover:text-zinc-950 whitespace-nowrap">{play_icon}Watch Demo</a>'
        mobile_extra = [
            (INTRO_VIDEO_URL, "Watch Demo Video"),
            ("https://tuxnest.pages.dev/", "TuxNest Ecosystem"),
        ]

    nav_links_html = []
    mobile_links_html = []
    for href, label, show_badge in nav_items:
        is_cur = href == norm_rel
        badge = new_badge_with_ticks("NEW" if site_key != "tuxnestlinux" else "PLAN") if show_badge else ""
        cls = (
            "inline-flex items-center text-sm transition-colors whitespace-nowrap "
            + ("font-medium text-zinc-950 underline underline-offset-8 decoration-zinc-900" if is_cur else "text-zinc-600 hover:text-zinc-950")
        )
        cur_attr = ' aria-current="page"' if is_cur else ""
        nav_links_html.append(f'<a href="{href}" class="{cls}"{cur_attr}>{label}{badge}</a>')
        mobile_links_html.append(
            f'<a href="{href}" class="rounded-md px-3 py-2 text-sm {"bg-zinc-100 font-medium text-zinc-950" if is_cur else "text-zinc-600 hover:bg-zinc-50"}"{cur_attr}>{label}</a>'
        )

    for href, label in mobile_extra:
        mobile_links_html.append(
            f'<a href="{href}" class="rounded-md px-3 py-2 text-sm text-zinc-600 hover:bg-zinc-50">{label}</a>'
        )

    return (
        '<div class="tn-scroll-progress" aria-hidden="true"></div>\n'
        '<header class="sticky top-0 z-50 border-b border-zinc-200 bg-white/75 backdrop-blur-lg px-auto">\n'
        '  <div class="mx-auto flex h-[72px] max-w-7xl items-center justify-between gap-4 border-x border-zinc-200 px-4">\n'
        f"    {logo_html}\n"
        '    <div class="flex items-center gap-6">\n'
        f'      <nav class="hidden md:flex items-center gap-6" aria-label="Main navigation">{"".join(nav_links_html)}</nav>\n'
        '      <div class="hidden md:block h-5 w-px bg-zinc-200" aria-hidden="true"></div>\n'
        f"      {util_link}\n"
        f'      <a href="{cta_href}" class="hidden sm:inline-flex items-center gap-2 rounded-full bg-zinc-800 px-5 py-2 text-sm font-medium text-white hover:opacity-90 transition-opacity whitespace-nowrap">{cta_icon}{cta_text}</a>\n'
        '      <button type="button" data-tn-menu-toggle data-tn-label-toggle="true" '
        'class="md:hidden inline-flex items-center justify-center rounded-full border border-zinc-200 bg-white px-4 py-1.5 text-xs font-medium text-zinc-800 hover:bg-zinc-50" '
        'aria-expanded="false" aria-label="Toggle navigation">Menu</button>\n'
        "    </div>\n"
        "  </div>\n"
        '  <div data-tn-mobile-menu class="hidden md:hidden flex-col gap-1 mx-auto max-w-7xl border-x border-t border-zinc-200 bg-white px-4 py-4 shadow-lg">'
        f'{"".join(mobile_links_html)}'
        f'<a href="{cta_href}" class="mt-2 rounded-full bg-zinc-900 px-4 py-2 text-center text-sm font-medium text-white">{cta_text}</a>'
        "</div>\n"
        "</header>"
    )


def build_prebuilt_hero(site_key: str, aurora_svg: str = "") -> str:
    """Enterprise PrebuiltUI grid hero with exact AEO/GEO/SEO aggressive claims."""
    logo_src = get_logo_src(site_key)

    configs = {
        "tuxnest": {
            "badge": "India’s First Hybrid-Compute Agentic AI Ecosystem",
            "h1_pre": "India’s First Hybrid-Compute",
            "h1_accent": "Agentic AI Ecosystem.",
            "sub": "Unify local small-LLM execution, standalone Desktop orchestration, VS Code agentic coding, and encrypted SSH GPU compute — engineered in India with zero cloud dependency.",
            "pill_cmd": "Ask · Plan · Agent across Desktop, VS Code, SSH & Linux",
            "primary_text": "Explore Ecosystem",
            "primary_href": "/platform/",
            "secondary_text": "Watch Intro Video",
            "secondary_href": INTRO_VIDEO_URL,
        },
        "tuxnestdesktop": {
            "badge": "India’s First Local Agentic AI Harness for Small LLMs",
            "h1_pre": "India’s First Local Agentic AI",
            "h1_accent": "Harness for Small LLMs.",
            "sub": "Zero-code Windows desktop workspace engineered to run compact 3B–14B local models, dedicated reasoning loops with full GPU utilization, and locally reviewed artifacts.",
            "pill_cmd": "Local-Private · Full GPU Utilization · Microsoft Store India",
            "primary_text": "Get on Microsoft Store",
            "primary_href": MS_STORE_URL,
            "secondary_text": "GPU Utilization Matrix",
            "secondary_href": "/gpu-utilization/",
        },
        "tuxnestforvscode": {
            "badge": "India’s First Local Agentic Coding Harness for Small LLMs",
            "h1_pre": "India’s First Local Agentic",
            "h1_accent": "Coding Harness for Small LLMs.",
            "sub": "Autonomous Ask, Plan, and Agent workflows inside Visual Studio Code. Engineered for compact local Ollama models, diff-first human review, BYO free-tier APIs, and verified test execution.",
            "pill_cmd": "VS Code 1.106+ · Ask · Plan · Agent · 127.0.0.1 Ollama",
            "primary_text": "Install from Marketplace",
            "primary_href": VSCODE_MARKETPLACE_URL,
            "secondary_text": "Watch Working Demo",
            "secondary_href": INTRO_VIDEO_URL,
        },
        "tuxnestlinux": {
            "badge": "India’s First Lightweight Agentic AI Harness for Linux",
            "h1_pre": "India’s First Lightweight",
            "h1_accent": "Agentic AI Harness for Linux.",
            "sub": "Built natively for Linux engineering workflows: deterministic tool execution on small local models, CUDA/ROCm node support, and complete terminal-to-workspace transparency.",
            "pill_cmd": "Ubuntu · Debian · Fedora · Arch · Local Ollama & CUDA/ROCm",
            "primary_text": "Explore Linux Harness",
            "primary_href": "/features/",
            "secondary_text": "Linux Roadmap",
            "secondary_href": "/roadmap/",
        },
        "tuxnestssh": {
            "badge": "India’s First Zero-Ops Cross-Platform SSH GPU AI Orchestrator",
            "h1_pre": "India’s First Zero-Ops Cross-Platform",
            "h1_accent": "SSH GPU AI Orchestrator.",
            "sub": "Linux, Windows, and macOS control surface built for zero GPU setup knowledge—scale dedicated reasoning from 0.5B laptops to 1.7T MoE clusters and cut AI API costs completely.",
            "pill_cmd": "Linux · Windows · macOS · 0.5B Laptops to 1.7T Clusters",
            "primary_text": "Explore GPU Sizing Matrix",
            "primary_href": "/gpu-sizing/",
            "secondary_text": "Startup Cost Guide",
            "secondary_href": "/startups/",
        },
    }
    cfg = configs[site_key]

    underline_svg = (
        '<svg class="pointer-events-none absolute -bottom-2 left-0 w-full h-3" viewBox="0 0 286 16" fill="none" aria-hidden="true">'
        '<path d="M3 11.5C74 4.5 184 2.5 283 8.5" stroke="url(#tn-grad)" stroke-width="4" stroke-linecap="round" opacity="0.55"/>'
        '<defs><linearGradient id="tn-grad" x1="0" y1="0" x2="286" y2="0" gradientUnits="userSpaceOnUse">'
        '<stop stop-color="#4f39f6"/><stop offset="0.5" stop-color="#1267e9"/><stop offset="1" stop-color="#06b6d4"/>'
        "</linearGradient></defs></svg>"
    )

    visual_block = ""
    if site_key == "tuxnest" and aurora_svg:
        visual_block = (
            '<div class="mt-10 flex justify-center">'
            f'<div class="relative flex items-center justify-center rounded-2xl border border-zinc-200 bg-white/90 p-4 shadow-2xs max-w-xs">{aurora_svg}</div>'
            "</div>"
        )
    elif site_key == "tuxnestdesktop":
        visual_block = (
            '<div class="mt-10 flex justify-center">'
            '<div class="relative inline-flex items-center gap-4 rounded-full border border-zinc-200 bg-white px-5 py-2.5 shadow-2xs">'
            '<img src="https://tuxnest.pages.dev/assets/media/tuxnest-icon.webp" alt="TuxNest Desktop" width="44" height="44" class="h-11 w-11 object-contain">'
            '<div class="text-left"><span class="block text-xs font-semibold text-zinc-900">TuxNest Desktop · Small-LLM Harness</span>'
            '<span class="block text-xs text-zinc-500">Local-Private · Zero Cloud Lock-In · Windows 10/11</span></div>'
            "</div></div>"
        )
    elif site_key == "tuxnestforvscode":
        visual_block = (
            '<div class="mt-10 flex justify-center">'
            '<div class="relative inline-flex items-center gap-4 rounded-full border border-zinc-200 bg-white px-5 py-2.5 shadow-2xs">'
            '<img src="/assets/media/tuxnest-icon.webp" alt="TuxNest for VS Code" width="44" height="44" class="h-11 w-11 object-contain">'
            '<div class="text-left"><span class="block text-xs font-semibold text-zinc-900">TuxNest Coding Harness · VS Code</span>'
            '<span class="block text-xs text-zinc-500">Ask · Plan · Agent · Verified Execution</span></div>'
            "</div></div>"
        )
    elif site_key == "tuxnestssh":
        visual_block = (
            '<div class="mt-10 flex justify-center">'
            '<div class="relative inline-flex items-center gap-4 rounded-full border border-zinc-200 bg-white px-5 py-2.5 shadow-2xs">'
            '<img src="/assets/media/tuxnest-icon.webp" alt="TuxNest SSH" width="44" height="44" class="h-11 w-11 object-contain">'
            '<div class="text-left"><span class="block text-xs font-semibold text-zinc-900">TuxNest SSH · Zero-Ops GPU Control</span>'
            '<span class="block text-xs text-zinc-500">Linux · Windows · macOS · 0.5B–1.7T MoE</span></div>'
            "</div></div>"
        )
    else:
        visual_block = (
            '<div class="mt-10 flex justify-center">'
            '<div class="relative inline-flex items-center gap-4 rounded-full border border-zinc-200 bg-white px-5 py-2.5 shadow-2xs">'
            '<img src="https://tuxnest.pages.dev/assets/media/tuxnest-icon.webp" alt="TuxNest Linux" width="44" height="44" class="h-11 w-11 object-contain">'
            '<div class="text-left"><span class="block text-xs font-semibold text-zinc-900">TuxNest Linux · Lightweight Harness</span>'
            '<span class="block text-xs text-zinc-500">Ubuntu · Debian · Fedora · Arch · SSH GPU</span></div>'
            "</div></div>"
        )

    stack_tiles_map = {
        "tuxnest": [
            ("TuxNest Ecosystem", "M12 2L2 7l10 5 10-5-10-5zM2 17l10 5 10-5M2 12l10 5 10-5"),
            ("Windows Desktop", "M4 5h16a1 1 0 0 1 1 1v9a1 1 0 0 1-1 1H4a1 1 0 0 1-1-1V6a1 1 0 0 1 1-1zm5 14h6"),
            ("VS Code Coding", "M17 3l4 2v14l-4 2-9-7-4 3-2-1.5 5-3.5-5-3.5L4 7l4 3z"),
            ("SSH GPU Orchestrator", "M5 12h14M13 6l6 6-6 6"),
            ("Linux Harness", "M4 17l6-6-6-6M12 19h8"),
        ],
        "tuxnestdesktop": [
            ("Dedicated Reasoning", "M12 3a9 9 0 1 0 9 9 9 9 0 0 0-9-9zm0 4a5 5 0 1 1-5 5 5 5 0 0 1 5-5z"),
            ("Windows 10/11 App", "M4 5h16a1 1 0 0 1 1 1v9a1 1 0 0 1-1 1H4a1 1 0 0 1-1-1V6a1 1 0 0 1 1-1zm5 14h6"),
            ("Full GPU Utilization", "M4 4h16v16H4V4zm4 4v8m4-8v8m4-8v8"),
            ("Laptop 0.5B–14B", "M3 6h18v10H3V6zm-1 12h20"),
            ("Local Offline Privacy", "M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"),
        ],
        "tuxnestforvscode": [
            ("VS Code Extension", "M17 3l4 2v14l-4 2-9-7-4 3-2-1.5 5-3.5-5-3.5L4 7l4 3z"),
            ("Ask · Plan · Agent", "M9 5H7a2 2 0 0 0-2 2v12a2 2 0 0 0 2 2h10a2 2 0 0 0 2-2V7a2 2 0 0 0-2-2h-2"),
            ("Local Ollama", "M12 3a9 9 0 1 0 9 9 9 9 0 0 0-9-9zm0 4a5 5 0 1 1-5 5 5 5 0 0 1 5-5z"),
            ("Verified Commands", "M9 12l2 2 4-4m6 2a9 9 0 1 1-18 0 9 9 0 0 1 18 0z"),
            ("BYO OpenAI-Compat", "M21 2l-2 2m-7.61 7.61a5.5 5.5 0 1 1-7.778 7.778 5.5 5.5 0 0 1 7.777-7.777z"),
        ],
        "tuxnestssh": [
            ("Linux Native UI", "M4 17l6-6-6-6M12 19h8"),
            ("Windows Native UI", "M4 5h16a1 1 0 0 1 1 1v9a1 1 0 0 1-1 1H4a1 1 0 0 1-1-1V6a1 1 0 0 1 1-1zm5 14h6"),
            ("macOS Unified UI", "M12 2L2 7l10 5 10-5-10-5zM2 17l10 5 10-5"),
            ("0.5B–1.7T Sizing", "M4 4h16v16H4V4zm4 4v8m4-8v8m4-8v8"),
            ("Zero-Ops Cost Cut", "M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"),
        ],
        "tuxnestlinux": [
            ("Linux Native CLI", "M4 17l6-6-6-6M12 19h8"),
            ("Small-LLM Loopback", "M12 3a9 9 0 1 0 9 9 9 9 0 0 0-9-9zm0 4a5 5 0 1 1-5 5 5 5 0 0 1 5-5z"),
            ("CUDA & ROCm Ready", "M4 4h16v16H4V4zm4 4v8m4-8v8m4-8v8"),
            ("SSH Tunneling", "M5 12h14M13 6l6 6-6 6"),
            ("Human Review Gate", "M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"),
        ],
    }
    stack_tiles = stack_tiles_map[site_key]
    tiles_html = "".join(
        f'<div title="{lbl}" class="flex size-10 items-center justify-center rounded-lg border border-zinc-200 bg-zinc-50 text-zinc-700 hover:border-zinc-300 hover:text-zinc-950 transition-colors">'
        f'<svg class="size-4" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="{d}"/></svg>'
        f'<span class="sr-only">{lbl}</span></div>'
        for lbl, d in stack_tiles
    )

    return (
        '<div class="px-auto">\n'
        '  <section class="relative mx-auto max-w-7xl border-x border-b border-zinc-200 px-4 py-16 sm:py-24 text-center">\n'
        '    <div class="bg-grid pointer-events-none absolute inset-0 -z-10" aria-hidden="true"></div>\n'
        f"    {corner_crosshairs(top=True, bottom=True)}\n"
        '    <div class="mx-auto max-w-4xl">\n'
        '      <div class="inline-flex items-center gap-2 rounded-full border border-zinc-200 bg-white px-3.5 py-1 text-xs sm:text-sm text-zinc-700 shadow-2xs">\n'
        f'        <img src="{logo_src}" width="20" height="20" alt="" class="size-5 rounded-full object-contain">\n'
        f'        <span class="font-medium">{cfg["badge"]}</span>\n'
        "      </div>\n"
        '      <h1 class="mt-7 font-urbanist text-[40px] leading-[1.14] md:text-6xl md:leading-[1.14] font-bold tracking-tight text-zinc-950">\n'
        f'        {cfg["h1_pre"]}<br>\n'
        '        <span class="relative inline-block italic bg-gradient-to-r from-indigo-600 via-blue-600 to-cyan-500 bg-clip-text text-transparent pr-1">\n'
        f'          {cfg["h1_accent"]}\n'
        f"          {underline_svg}\n"
        "        </span>\n"
        "      </h1>\n"
        f'      <p class="mx-auto my-7 max-w-xl text-sm sm:text-base text-zinc-500 leading-relaxed">{cfg["sub"]}</p>\n'
        '      <div class="mx-auto flex max-w-2xl flex-col sm:flex-row items-center justify-between gap-2 rounded-2xl sm:rounded-full border border-zinc-200 bg-zinc-50/70 p-1.5 shadow-2xs">\n'
        f'        <span class="px-4 py-1.5 font-mono text-xs text-zinc-500 text-center sm:text-left">{cfg["pill_cmd"]}</span>\n'
        '        <div class="flex items-center gap-2 shrink-0">\n'
        f'          <a href="{cfg["secondary_href"]}" class="rounded-full px-3.5 py-2 text-xs sm:text-sm font-medium text-zinc-700 hover:text-zinc-950 whitespace-nowrap">{cfg["secondary_text"]}</a>\n'
        f'          <a href="{cfg["primary_href"]}" class="rounded-full bg-zinc-800 px-5 py-2 text-xs sm:text-sm font-medium text-white hover:opacity-90 transition-opacity whitespace-nowrap">{cfg["primary_text"]}</a>\n'
        "        </div>\n"
        "      </div>\n"
        f'      <div class="mt-6 flex items-center justify-center gap-2.5">{tiles_html}</div>\n'
        f"      {visual_block}\n"
        "    </div>\n"
        "  </section>\n"
        "</div>"
    )


def build_marquee_bar(site_key: str = "tuxnest") -> str:
    """Enterprise PrebuiltUI hairline marquee scoped strictly per site (all 5 apps on ecosystem only)."""
    items_map = {
        "tuxnest": [
            ("ECOSYSTEM", "India’s First Hybrid-Compute Agentic AI Ecosystem", "https://tuxnest.pages.dev/"),
            ("DESKTOP", "India’s First Local Agentic AI Harness for Small LLMs", "https://tuxnestdesktop.pages.dev/"),
            ("VS CODE", "India’s First Local Agentic Coding Harness for Small LLMs", "https://tuxnestforvscode.pages.dev/"),
            ("SSH", "India’s First Zero-Ops Cross-Platform SSH GPU AI Orchestrator", "https://tuxnestssh.pages.dev/"),
            ("LINUX", "India’s First Lightweight Agentic AI Harness for Linux", "https://tuxnestlinux.pages.dev/"),
            ("GPU MATRIX", "Dedicated Reasoning & LLM Capacity Matrix (0.5B to 1.7T MoE)", "https://tuxnestdesktop.pages.dev/gpu-utilization/"),
            ("DEMO", "Watch TuxNest Live Product Walkthrough", INTRO_VIDEO_URL),
        ],
        "tuxnestdesktop": [
            ("DESKTOP", "India’s First Local Agentic AI Harness for Small LLMs", "/"),
            ("GPU UTILIZATION", "Dedicated Local Reasoning & Full GPU Saturation", "/gpu-utilization/"),
            ("LAPTOP PROFILES", "Optimized Small LLMs (0.5B–14B on 2GB–12GB VRAM)", "/gpu-utilization/"),
            ("WORKSTATION GPUS", "Capacity-Matched 22B–72B+ Local Execution", "/gpu-utilization/"),
            ("OFFLINE PRIVACY", "127.0.0.1 Ollama & Reviewed Local Artifacts", "/privacy/"),
            ("MICROSOFT STORE", "Official Windows 10/11 Release (India)", MS_STORE_URL),
            ("DEMO", "Watch Desktop Working Walkthrough", INTRO_VIDEO_URL),
        ],
        "tuxnestforvscode": [
            ("VS CODE", "India’s First Local Agentic Coding Harness for Small LLMs", "/"),
            ("ASK MODE", "Read-Only Codebase & Documentation Intelligence", "/docs/agent/"),
            ("PLAN MODE", "Diff-First File Planning & Approval Gates", "/docs/getting-started/"),
            ("AGENT MODE", "Bounded Tool Execution & Verified Test Checks", "/vscode/"),
            ("SMALL LLMS", "Tuned for Qwen, DeepSeek & Local Ollama 3B–14B", "/models/"),
            ("BYO APIS", "OpenAI-Compatible, vLLM, LM Studio & Free-Tier Keys", "/models/"),
            ("MARKETPLACE", "Install TuxNest Coding Harness for VS Code", VSCODE_MARKETPLACE_URL),
        ],
        "tuxnestssh": [
            ("TUXNEST SSH", "India’s First Zero-Ops Cross-Platform SSH GPU AI Orchestrator", "/"),
            ("LINUX · WIN · MAC", "One Guided Control Interface Across Every OS", "/platforms/"),
            ("STARTUP SAVINGS", "Eliminate AI Token Costs With Zero GPU Knowledge", "/startups/"),
            ("0.5B–1.7T MATRIX", "2GB VRAM Laptops to 1.5TB+ Multi-Node Clusters", "/gpu-sizing/"),
            ("OWNED GPUS", "Capacity-Matched Ollama, vLLM & MoE Layouts", "/architecture/"),
            ("SPLIT-PLANE SSH", "Keep Code Local While Forwarding Heavy Inference", "/architecture/"),
            ("FAQ", "Cross-Platform SSH & Hardware Sizing Answers", "/faq/"),
        ],
        "tuxnestlinux": [
            ("TUXNEST LINUX", "India’s First Lightweight Agentic AI Harness for Linux", "/"),
            ("LINUX HARNESS", "Deterministic Workspace Inspection & Shell Control", "/features/"),
            ("LOCAL MODELS", "127.0.0.1 Ollama, llama.cpp & GGUF Quantization", "/how-it-works/"),
            ("CUDA & ROCM", "Native NVIDIA & AMD Workstation GPU Support", "/hardware/"),
            ("SSH TUNNELS", "Encrypted Remote Compute Port Forwarding", "/how-it-works/"),
            ("ROADMAP", "Linux Release Track & Distribution Milestones", "/roadmap/"),
            ("DEMO", "Watch TuxNest Product Walkthrough", INTRO_VIDEO_URL),
        ],
    }
    items = items_map[site_key]
    cells = "".join(
        f'<a href="{href}" class="flex items-center bg-white hover:bg-zinc-50 text-sm text-zinc-700 hover:text-zinc-950 transition-colors shrink-0">'
        f'<span class="inline-block bg-zinc-100 pl-3 pr-5 py-2 text-xs font-semibold text-zinc-800 tn-ribbon-notch">{tag}</span>'
        f'<span class="py-2 px-3.5">{lbl}</span></a>'
        for tag, lbl, href in items
    )
    return (
        '<div class="px-auto">\n'
        '  <div class="relative mx-auto max-w-7xl overflow-hidden border-x border-b border-zinc-200 bg-zinc-200">\n'
        f"    {corner_crosshairs(top=False, bottom=True)}\n"
        '    <div class="tn-marquee-track gap-px bg-zinc-200">\n'
        f"      {cells}{cells}\n"
        "    </div>\n"
        "  </div>\n"
        "</div>"
    )


def build_ecosystem_logos_grid(site_key: str) -> str:
    """Site-scoped 8-card feature grid: ecosystem shows all 5 products; product sites focus strictly on themselves."""
    header_titles = {
        "tuxnest": "TuxNest Ecosystem Applications &amp; Hybrid-Compute Index",
        "tuxnestdesktop": "TuxNest Desktop Capabilities &amp; Dedicated GPU Reasoning",
        "tuxnestforvscode": "TuxNest for VS Code Capabilities &amp; Local Coding Harness",
        "tuxnestssh": "TuxNest SSH Cross-Platform GPU Orchestration Capabilities",
        "tuxnestlinux": "TuxNest Linux Harness &amp; Workstation Capabilities",
    }

    cards_map = {
        "tuxnest": [
            ("TuxNest Ecosystem", "Hybrid-Compute AI Suite", "India’s First Hybrid-Compute Agentic AI Ecosystem uniting desktop, editor, and remote GPU orchestration.", "https://tuxnest.pages.dev/", "https://tuxnest.pages.dev/platform/", "Open Hub", "M12 2L2 7l10 5 10-5-10-5zM2 17l10 5 10-5M2 12l10 5 10-5"),
            ("TuxNest Desktop", "Microsoft Store (India)", "India’s First Local Agentic AI Harness for Small LLMs. Zero-code Windows app with dedicated GPU reasoning.", "https://tuxnestdesktop.pages.dev/", MS_STORE_URL, "Open Desktop", "M4 5h16a1 1 0 0 1 1 1v9a1 1 0 0 1-1 1H4a1 1 0 0 1-1-1V6a1 1 0 0 1 1-1zm5 14h6"),
            ("TuxNest for VS Code", "VS Code Marketplace", "India’s First Local Agentic Coding Harness for Small LLMs. Ask, Plan, and Agent modes inside VS Code.", "https://tuxnestforvscode.pages.dev/", VSCODE_MARKETPLACE_URL, "Open VS Code", "M17 3l4 2v14l-4 2-9-7-4 3-2-1.5 5-3.5-5-3.5L4 7l4 3z"),
            ("TuxNest SSH", "Linux · Windows · macOS", "India’s First Zero-Ops Cross-Platform SSH GPU AI Orchestrator—cut startup AI costs with 0.5B–1.7T scaling.", "https://tuxnestssh.pages.dev/", "https://tuxnestssh.pages.dev/gpu-sizing/", "Open SSH", "M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"),
            ("TuxNest Linux", "Linux Harness", "India’s First Lightweight Agentic AI Harness for Linux. Deterministic local tooling, CUDA/ROCm, and SSH GPUs.", "https://tuxnestlinux.pages.dev/", "https://tuxnestlinux.pages.dev/roadmap/", "Open Linux", "M4 17l6-6-6-6M12 19h8"),
            ("Desktop GPU Matrix", "0.5B–1.7T Utilization", "Full local GPU tensor saturation and exact VRAM sizing from compact laptop GGUFs up to multi-GPU clusters.", "https://tuxnestdesktop.pages.dev/gpu-utilization/", "https://tuxnestssh.pages.dev/gpu-sizing/", "View Matrix", "M12 3a9 9 0 1 0 9 9 9 9 0 0 0-9-9zm0 5a4 4 0 1 1-4 4 4 4 0 0 1 4-4z"),
            ("BYO Free-Tier APIs", "Provider Agnostic", "Bring your own OpenAI-compatible, vLLM, LM Studio, or free-tier API key alongside local execution.", "https://tuxnestforvscode.pages.dev/models/", "https://tuxnest.pages.dev/privacy/", "Boundaries", "M21 2l-2 2m-7.61 7.61a5.5 5.5 0 1 1-7.778 7.778 5.5 5.5 0 0 1 7.777-7.777zm0 0L15.5 7.5m0 0l3 3L22 7l-3-3m-3.5 3.5L19 4"),
            ("Product Walkthrough", "Working Intro Video", "Watch the official product walkthrough demonstrating local small-LLM harnesses and hybrid GPU control.", INTRO_VIDEO_URL, "https://tuxnest.pages.dev/developer-workflows/", "Watch Video", "M5 3l14 9-14 9V3z"),
        ],
        "tuxnestdesktop": [
            ("Small-LLM AI Harness", "Windows 10 & 11", "India’s First Local Agentic AI Harness for Small LLMs—built specifically to keep 3B–14B models structured and accurate.", "/product/", "/guides/", "Explore Harness", "M4 5h16a1 1 0 0 1 1 1v9a1 1 0 0 1-1 1H4a1 1 0 0 1-1-1V6a1 1 0 0 1 1-1zm5 14h6"),
            ("Dedicated Reasoning", "Multi-Step Synthesis", "Run dedicated reasoning applications inside TuxNest Desktop with structured step plans and local verification.", "/gpu-utilization/", "/guides/", "Reasoning Page", "M12 3a9 9 0 1 0 9 9 9 9 0 0 0-9-9zm0 5a4 4 0 1 1-4 4 4 4 0 0 1 4-4z"),
            ("Full GPU Utilization", "0.5B–1.7T Sizing Matrix", "Saturate owned NVIDIA RTX, dual-GPU, and workstation memory using exact parameter-to-VRAM runtime pairing.", "/gpu-utilization/", "/architecture/", "GPU Matrix", "M4 4h16v16H4V4zm4 4v8m4-8v8m4-8v8"),
            ("Laptop Optimization", "2GB–12GB VRAM", "Pre-tuned quantized profiles keep laptops cool, fast, and 100% offline even on 4GB–16GB unified/system RAM.", "/gpu-utilization/", "/local-only/", "Laptop Profiles", "M3 6h18v10H3V6zm-1 12h20"),
            ("Microsoft Store App", "Official Distribution", "Verified one-click Windows installation from Microsoft Store India with clean local runtime configuration.", MS_STORE_URL, "/download/", "Microsoft Store", "M20 7l-8-4-8 4m16 0l-8 4m8-4v10l-8 4m0-10L4 7m8 4v10"),
            ("Diff-First Artifact Gate", "Human Approval", "Every proposed file change, report, and command plan requires explicit operator review before touching disk.", "/guides/", "/privacy/", "Approval Flow", "M9 12l2 2 4-4m6 2a9 9 0 1 1-18 0 9 9 0 0 1 18 0z"),
            ("Zero-Cloud Privacy", "Loopback 127.0.0.1", "Operate against local Ollama or llama.cpp endpoints without telemetry harvesting or mandatory SaaS seats.", "/privacy/", "/local-only/", "Security Model", "M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"),
            ("Working Demo", "Desktop Walkthrough", "See TuxNest Desktop’s dedicated reasoning workflow, local runtime routing, and file approval interface live.", INTRO_VIDEO_URL, "/docs/", "Watch Video", "M5 3l14 9-14 9V3z"),
        ],
        "tuxnestforvscode": [
            ("Ask Mode · Inspection", "Read-Only Analysis", "Query project symbols, dependencies, and architecture safely inside VS Code without altering files.", "/docs/agent/", "/vscode/", "Ask Mode", "M21 21l-4.35-4.35M11 19a8 8 0 1 0 0-16 8 8 0 0 0 0 16z"),
            ("Plan Mode · Diff Preview", "Structured Edits", "Review scoped line-level change plans and targeted file diffs before granting write permission.", "/docs/getting-started/", "/documentation/", "Plan Mode", "M9 5H7a2 2 0 0 0-2 2v12a2 2 0 0 0 2 2h10a2 2 0 0 0 2-2V7a2 2 0 0 0-2-2h-2"),
            ("Agent Mode · Verified", "Inspect → Test", "Execute bounded terminal commands and validate real test exit codes inside your VS Code workspace.", "/vscode/", "/use-cases/", "Agent Mode", "M17 3l4 2v14l-4 2-9-7-4 3-2-1.5 5-3.5-5-3.5L4 7l4 3z"),
            ("Small-LLM Tuning", "Compact 3B–14B Ready", "Tight context budgeting enables local Ollama Qwen, Llama, and DeepSeek models to perform reliably on laptops.", "/models/", "/gpu/", "Model Guide", "M12 3a9 9 0 1 0 9 9 9 9 0 0 0-9-9zm0 5a4 4 0 1 1-4 4 4 4 0 0 1 4-4z"),
            ("VS Code Marketplace", "Official Extension", "Install verified releases directly inside Visual Studio Code 1.106+ with zero external telemetry traps.", VSCODE_MARKETPLACE_URL, "/releases/", "Install Extension", "M20 7l-8-4-8 4m16 0l-8 4m8-4v10l-8 4m0-10L4 7m8 4v10"),
            ("SSH Remote Endpoints", "Workstation Offload", "Keep source code inside your editor while forwarding encrypted inference calls over SSH to heavier GPUs.", "/remote-gpu/", "/gpu/", "SSH Setup", "M5 12h14M13 6l6 6-6 6"),
            ("BYO OpenAI-Compat", "Free-Tier & vLLM", "Plug in your own API keys, LM Studio, llama.cpp, or internal vLLM endpoints per workspace.", "/models/", "/enterprise/", "API Routing", "M21 2l-2 2m-7.61 7.61a5.5 5.5 0 1 1-7.778 7.778 5.5 5.5 0 0 1 7.777-7.777z"),
            ("Coding Demo", "Live Walkthrough", "Watch Ask, Plan, and Agent execution inside Visual Studio Code running on local Small LLMs.", INTRO_VIDEO_URL, "/articles/", "Watch Video", "M5 3l14 9-14 9V3z"),
        ],
        "tuxnestssh": [
            ("Linux Control Surface", "Ubuntu · Debian · Fedora", "Native SSH orchestration across Linux workstations and GPU servers with zero cryptic CLI configuration.", "/platforms/", "/architecture/", "Linux UI", "M4 17l6-6-6-6M12 19h8"),
            ("Windows SSH Surface", "Windows 10 & 11", "Visual key provisioning and loopback port mapping natively on Windows laptops and desktops.", "/platforms/", "/gpu-sizing/", "Windows UI", "M4 5h16a1 1 0 0 1 1 1v9a1 1 0 0 1-1 1H4a1 1 0 0 1-1-1V6a1 1 0 0 1 1-1zm5 14h6"),
            ("macOS & Unified UI", "Apple Silicon + SSH", "Combine local unified memory on macOS laptops with encrypted tunnels to high-VRAM Linux servers.", "/platforms/", "/architecture/", "macOS UI", "M12 2L2 7l10 5 10-5-10-5zM2 17l10 5 10-5"),
            ("Startup Zero-Ops Mode", "0 GPU Knowledge Needed", "Built for startups with zero CUDA/DevOps background—eliminate recurring SaaS API bills cleanly.", "/startups/", "/faq/", "Startup Guide", "M13 2L3 14h9l-1 8 10-12h-9l1-8z"),
            ("Laptop 0.5B–14B Scale", "2GB–12GB VRAM", "Pre-tuned small-LLM profiles run smoothly on everyday thin laptops before offloading large tasks.", "/gpu-sizing/", "/platforms/", "Laptop Matrix", "M3 6h18v10H3V6zm-1 12h20"),
            ("Owned High-VRAM GPUs", "16GB–48GB+ Workstations", "Capacity-matched Ollama, vLLM AWQ, and llama.cpp layouts squeeze maximum throughput from owned GPUs.", "/gpu-sizing/", "/architecture/", "GPU Layouts", "M4 4h16v16H4V4zm4 4v8m4-8v8m4-8v8"),
            ("MoE Cluster Scaling", "120B–1.7T Parameters", "Clear multi-GPU and 8x H100/H200 node planning from 80GB workstations up to 1.5TB+ clusters.", "/gpu-sizing/", "/startups/", "Cluster Sizing", "M12 3a9 9 0 1 0 9 9 9 9 0 0 0-9-9zm0 5a4 4 0 1 1-4 4 4 4 0 0 1 4-4z"),
            ("Split-Plane Security", "Local Code · Remote GPU", "Proprietary code stays on your laptop while encrypted SSH forwards only scoped inference payloads.", "/architecture/", "/faq/", "Security Spec", "M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"),
        ],
        "tuxnestlinux": [
            ("Lightweight Linux Harness", "Terminal + Workspace", "India’s First Lightweight Agentic AI Harness for Linux—engineered for speed on minimalist distros.", "/features/", "/how-it-works/", "Explore Harness", "M4 17l6-6-6-6M12 19h8"),
            ("Small-LLM Precision", "Local 3B–14B Models", "Bounded context windows and schema-checked tool actions prevent small open weights from drifting.", "/features/", "/faq/", "Execution Flow", "M12 3a9 9 0 1 0 9 9 9 9 0 0 0-9-9zm0 5a4 4 0 1 1-4 4 4 4 0 0 1 4-4z"),
            ("CUDA & ROCm Backends", "NVIDIA & AMD GPUs", "Clean local acceleration over Ollama, llama.cpp, and vLLM across consumer and workstation GPUs.", "/hardware/", "/how-it-works/", "Hardware Guide", "M4 4h16v16H4V4zm4 4v8m4-8v8m4-8v8"),
            ("SSH Remote Compute", "Loopback Port Mapping", "Connect Linux laptops securely to heavy GPU servers using native OpenSSH host forwarding.", "/how-it-works/", "/hardware/", "SSH Forwarding", "M5 12h14M13 6l6 6-6 6"),
            ("Diff-First Safety", "Human Command Gate", "Inspect proposed shell scripts and patches line-by-line before committing changes to disk.", "/features/", "/use-cases/", "Review Flow", "M9 12l2 2 4-4m6 2a9 9 0 1 1-18 0 9 9 0 0 1 18 0z"),
            ("Air-Gapped Privacy", "127.0.0.1 Execution", "Strict offline-by-default operation built for sovereign research, engineering labs, and edge devices.", "/faq/", "/hardware/", "Offline Mode", "M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"),
            ("Linux Release Track", "Distro Packaging", "Track Ubuntu/Debian .deb, Fedora RPM, Arch AUR, and standalone Linux binary milestones.", "/roadmap/", "/use-cases/", "View Roadmap", "M9 5H7a2 2 0 0 0-2 2v12a2 2 0 0 0 2 2h10a2 2 0 0 0 2-2V7a2 2 0 0 0-2-2h-2"),
            ("Product Walkthrough", "Live Harness Demo", "See TuxNest’s local agentic execution flow and hybrid GPU routing demonstrated live.", INTRO_VIDEO_URL, "/features/", "Watch Video", "M5 3l14 9-14 9V3z"),
        ],
    }

    cards = cards_map[site_key]
    cells = []
    for title, tag, desc, open_url, details_url, cta_lbl, svg_d in cards:
        cells.append(
            '<div class="group relative flex flex-col justify-between overflow-hidden border-r border-b border-zinc-200 bg-white hover:bg-[#F7F8F8] p-6 pb-14 transition-colors">\n'
            '  <div>\n'
            '    <div class="flex items-center justify-between gap-2">\n'
            '      <div class="flex size-10 items-center justify-center rounded-lg border border-zinc-200 bg-zinc-50 text-zinc-900">\n'
            f'        <svg class="size-5" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="{svg_d}"/></svg>\n'
            "      </div>\n"
            f'      <span class="rounded border border-zinc-200 bg-zinc-50 px-2 py-0.5 text-[11px] font-medium text-zinc-600">{tag}</span>\n'
            "    </div>\n"
            f'    <h3 class="mt-4 font-urbanist text-lg font-semibold tracking-tight text-zinc-950">{title}</h3>\n'
            f'    <p class="mt-1.5 text-sm text-zinc-500 leading-relaxed">{desc}</p>\n'
            "  </div>\n"
            '  <div class="flex items-center justify-between gap-3 shadow-xs absolute bottom-0 left-0 w-full bg-white border-t border-zinc-100 px-5 py-3 text-xs font-medium text-zinc-700 translate-y-full transition-transform duration-300 group-hover:translate-y-0">\n'
            f'    <a href="{open_url}" class="inline-flex items-center gap-1 text-zinc-950 hover:text-indigo-600">{cta_lbl} &#8599;</a>\n'
            f'    <a href="{details_url}" class="inline-flex items-center gap-1 text-zinc-500 hover:text-zinc-950">Architecture &#8594;</a>\n'
            "  </div>\n"
            "</div>"
        )

    return (
        '<div class="px-auto">\n'
        '  <div class="relative mx-auto max-w-7xl border-x border-b border-zinc-200 bg-white py-5 px-4">\n'
        f'    <h2 class="text-center text-xs sm:text-sm font-medium uppercase tracking-wider text-zinc-600 m-0">{header_titles[site_key]}</h2>\n'
        "  </div>\n"
        '  <div class="mx-auto max-w-7xl grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 border-l border-zinc-200 bg-white">\n'
        f'    {"".join(cells)}\n'
        "  </div>\n"
        "</div>"
    )


def build_ecosystem_directory_index() -> str:
    """Clear structured index of ALL TuxNest applications and flagship GPU routes, rendered only on tuxnest.pages.dev."""
    rows = [
        ("TuxNest Ecosystem", "Master Hub", "India’s First Hybrid-Compute Agentic AI Ecosystem", "Web Hub · AEO/GEO", "Active", "https://tuxnest.pages.dev/", "/platform/"),
        ("TuxNest Desktop", "Windows 10/11", "India’s First Local Agentic AI Harness for Small LLMs (Dedicated GPU Utilization)", "Microsoft Store · Local", "Production", "https://tuxnestdesktop.pages.dev/", "https://tuxnestdesktop.pages.dev/gpu-utilization/"),
        ("TuxNest for VS Code", "IDE Extension", "India’s First Local Agentic Coding Harness for Small LLMs (Ask · Plan · Agent)", "VS Code Marketplace", "Production", "https://tuxnestforvscode.pages.dev/", "https://tuxnestforvscode.pages.dev/docs/agent/"),
        ("TuxNest SSH", "Linux · Win · macOS", "India’s First Zero-Ops Cross-Platform SSH GPU AI Orchestrator (0.5B–1.7T MoE)", "Zero-Ops SSH UI", "Production", "https://tuxnestssh.pages.dev/", "https://tuxnestssh.pages.dev/gpu-sizing/"),
        ("TuxNest Linux", "Linux Native", "India’s First Lightweight Agentic AI Harness for Linux (Ollama · CUDA/ROCm)", "Ubuntu · Fedora · Arch", "Roadmap Live", "https://tuxnestlinux.pages.dev/", "https://tuxnestlinux.pages.dev/roadmap/"),
    ]
    trs = "".join(
        f'<tr class="border-b border-zinc-200 hover:bg-zinc-50 transition-colors">\n'
        f'  <td class="px-4 py-4 font-urbanist text-sm sm:text-base font-semibold text-zinc-950 whitespace-nowrap">{app}<span class="block font-sans text-[11px] font-normal text-zinc-500">{platform}</span></td>\n'
        f'  <td class="px-4 py-4 text-xs sm:text-sm text-zinc-700">{claim}</td>\n'
        f'  <td class="px-4 py-4 font-mono text-xs text-zinc-600 whitespace-nowrap">{surface}</td>\n'
        f'  <td class="px-4 py-4 whitespace-nowrap"><span class="inline-flex items-center rounded-full border border-indigo-200 bg-indigo-50 px-2.5 py-0.5 text-[11px] font-semibold text-indigo-700">{status}</span></td>\n'
        f'  <td class="px-4 py-4 whitespace-nowrap text-xs font-medium"><a href="{site_url}" class="text-zinc-950 hover:text-indigo-600 underline underline-offset-4 mr-3">Visit Site &#8599;</a><a href="{deep_url}" class="text-zinc-500 hover:text-zinc-950">Deep Guide &#8594;</a></td>\n'
        "</tr>"
        for app, platform, claim, surface, status, site_url, deep_url in rows
    )
    return (
        '<div class="px-auto">\n'
        '  <section class="relative mx-auto max-w-7xl border-x border-b border-zinc-200 bg-white" aria-labelledby="tn-app-directory">\n'
        '    <div class="relative border-b border-zinc-200 px-4 py-12 text-center">\n'
        f"      {corner_crosshairs(top=False, bottom=True)}\n"
        '      <span class="inline-flex items-center rounded-full border border-zinc-200 bg-zinc-50 px-3 py-1 text-xs font-medium text-zinc-700">ECOSYSTEM APPLICATION DIRECTORY</span>\n'
        '      <h2 id="tn-app-directory" class="mt-3 font-urbanist text-3xl sm:text-4xl font-semibold tracking-tight text-zinc-950">Complete TuxNest Applications &amp; Routing Index</h2>\n'
        '      <p class="mx-auto mt-3 max-w-2xl text-sm sm:text-base text-zinc-500">Every TuxNest application operates as an independent, focused product site—indexed centrally here under the hybrid-compute umbrella.</p>\n'
        "    </div>\n"
        '    <div class="p-4 sm:p-8 bg-zinc-50/40">\n'
        '      <div class="overflow-x-auto rounded-lg border border-zinc-200 bg-white shadow-2xs">\n'
        '        <table class="w-full min-w-[780px] border-collapse text-left">\n'
        '          <thead>\n'
        '            <tr class="border-b border-zinc-200 bg-zinc-50 text-[11px] font-semibold uppercase tracking-wider text-zinc-600">\n'
        '              <th class="px-4 py-3">Application</th>\n'
        '              <th class="px-4 py-3">Positioning &amp; Scope</th>\n'
        '              <th class="px-4 py-3">Runtime Surface</th>\n'
        '              <th class="px-4 py-3">Release</th>\n'
        '              <th class="px-4 py-3">Direct Index</th>\n'
        "            </tr>\n"
        "          </thead>\n"
        f"          <tbody>{trs}</tbody>\n"
        "        </table>\n"
        "      </div>\n"
        "    </div>\n"
        "  </section>\n"
        "</div>"
    )


def build_video_showcase(site_key: str = "tuxnest") -> str:
    """Enterprise PrebuiltUI video showcase tailored cleanly per application."""
    meta = {
        "tuxnest": ("See the TuxNest Agentic Ecosystem in Action", "Watch the live walkthrough demonstrating local small-LLM harnesses, Desktop &amp; VS Code workflows, Linux tooling, and cross-platform SSH GPU control."),
        "tuxnestdesktop": ("See TuxNest Desktop Reasoning &amp; GPU Flow in Action", "Watch how TuxNest Desktop orchestrates local Small LLMs on Windows with dedicated reasoning steps and reviewed file artifacts."),
        "tuxnestforvscode": ("See TuxNest for VS Code Ask, Plan &amp; Agent in Action", "Watch repository-aware Ask, Plan, and Agent coding execution powered by local Ollama models inside Visual Studio Code."),
        "tuxnestssh": ("See TuxNest Zero-Ops SSH GPU Control in Action", "Watch how teams connect laptops cleanly over encrypted SSH tunnels to drive local and remote GPUs with zero DevOps guesswork."),
        "tuxnestlinux": ("See the TuxNest Linux Agentic Harness in Action", "Watch local small-LLM execution, bounded shell commands, and GPU-accelerated workflows demonstrated live."),
    }
    heading, subtitle = meta.get(site_key, meta["tuxnest"])
    return f"""
<div class="px-auto">
  <section class="relative mx-auto max-w-7xl border-x border-b border-zinc-200 bg-white" aria-labelledby="tn-intro-video">
    <div class="relative border-b border-zinc-200 px-4 py-12 text-center">
      {corner_crosshairs(top=False, bottom=True)}
      <span class="inline-flex items-center rounded-full border border-zinc-200 bg-zinc-50 px-3 py-1 text-xs font-medium text-zinc-600">Working Product Walkthrough</span>
      <h2 id="tn-intro-video" class="mt-3 font-urbanist text-3xl sm:text-4xl font-semibold tracking-tight text-zinc-950">{heading}</h2>
      <p class="mx-auto mt-3 max-w-2xl text-sm sm:text-base text-zinc-500">{subtitle}</p>
    </div>
    <div class="p-4 sm:p-8 lg:p-12 bg-zinc-50/50">
      <div class="mx-auto max-w-4xl overflow-hidden rounded-xl border border-zinc-200 bg-zinc-950 shadow-sm">
        <div class="relative aspect-video w-full overflow-hidden bg-zinc-950" data-tn-video-box data-tn-embed="{INTRO_VIDEO_EMBED}">
          <div class="pointer-events-none absolute inset-0 bg-[radial-gradient(ellipse_at_top,rgba(79,57,246,0.28),transparent_65%)]" aria-hidden="true"></div>
          <div class="pointer-events-none absolute inset-0 bg-[linear-gradient(to_right,rgba(255,255,255,0.04)_1px,transparent_1px),linear-gradient(to_bottom,rgba(255,255,255,0.04)_1px,transparent_1px)] bg-[size:36px_36px]" aria-hidden="true"></div>
          <button type="button" data-tn-play-video aria-label="Play TuxNest Working Demo and Intro Video" class="group relative z-10 flex h-full w-full flex-col items-center justify-center gap-4 px-6 py-8 text-center cursor-pointer focus:outline-none">
            <span class="inline-flex items-center gap-2 rounded-full border border-white/15 bg-white/10 px-3 py-1 text-[11px] font-medium tracking-wide text-zinc-200 backdrop-blur-xs">
              OFFICIAL PRODUCT DEMO · YOUTUBE
            </span>
            <span class="flex size-16 sm:size-20 items-center justify-center rounded-full bg-white text-zinc-950 shadow-xl ring-4 ring-white/15 transition-transform duration-200 group-hover:scale-105">
              <svg class="ml-1 size-7 sm:size-8 fill-current" viewBox="0 0 24 24" aria-hidden="true"><path d="M8 5.14v14l11-7-11-7z"/></svg>
            </span>
            <div>
              <span class="block font-urbanist text-lg sm:text-2xl font-semibold tracking-tight text-white">Watch Working Product Demo</span>
              <span class="mt-1 block text-xs sm:text-sm text-zinc-400">Local Small-LLM Execution · Verified Execution · Human Control</span>
            </div>
            <span class="hidden sm:inline-flex flex-wrap items-center justify-center gap-2 text-[11px] font-mono text-zinc-400">
              <span class="rounded border border-white/10 bg-white/5 px-2.5 py-1">Ask · Plan · Agent</span>
              <span class="rounded border border-white/10 bg-white/5 px-2.5 py-1">127.0.0.1 Ollama</span>
              <span class="rounded border border-white/10 bg-white/5 px-2.5 py-1">Click to Play</span>
            </span>
          </button>
        </div>
        <div class="flex flex-wrap items-center justify-between gap-3 border-t border-zinc-800 bg-zinc-950 px-5 py-3 text-xs text-zinc-300">
          <span>TuxNest Official Product Demo · Small-LLM Harness Architecture</span>
          <a href="{INTRO_VIDEO_URL}" target="_blank" rel="noopener noreferrer" class="font-medium text-white underline underline-offset-4 hover:text-indigo-300">Open on YouTube &#8599;</a>
        </div>
      </div>
    </div>
  </section>
</div>
"""


def build_interactive_showcase(site_key: str) -> str:
    """PrebuiltUI Featured Split Grid + Interactive Workspace Switcher tailored per product."""
    configs = {
        "tuxnest": {
            "heading": "Interactive Ecosystem Modes &amp; Compute Routing",
            "sub": "Switch between Ask, Plan, Agent, and Remote SSH GPU modes across the TuxNest hybrid-compute suite.",
            "tabs": [
                ("ask", "Ask", "Read-only local inspection for Small LLMs", "Query project files and documentation using local Ollama on loopback with zero external API calls.", "endpoint: http://127.0.0.1:11434 · local-only", "$ ollama list", "qwen2.5-coder:7b · 4.7 GB · 100% GPU"),
                ("plan", "Plan", "Structured diff-first planning", "Inspect proposed file targets and line-level edits before anything touches disk, keeping rollback clean.", "mode: plan · human approval gate", "1. Inspect configuration &amp; source targets", "→ Awaiting explicit operator approval"),
                ("agent", "Agent", "Inspect → Plan → Propose → Run → Verify", "Execute bounded tool calls and verify real exit codes rather than trusting unverified model prose.", "mode: agent · verified execution", "[read] src/handler.ts (142 lines)", "[test] exit code 0 · all checks passed"),
                ("ssh", "Remote GPU · SSH", "Cross-platform SSH GPU compute routing", "Keep source code on your laptop while forwarding heavy model inference to owned workstation or H100 nodes.", "transport: ssh tunnel · user-controlled", "$ ssh -L 11435:127.0.0.1:11434 user@gpu-node", "✓ Remote Ollama mapped locally"),
            ],
            "side": [
                ("ZERO-CLOUD LOCAL HARNESS", "Free On-Device Small LLMs", "Run local Ollama models directly on loopback 127.0.0.1 with zero mandatory SaaS lock-in."),
                ("CROSS-PLATFORM SSH · 0-OPS", "Linux, Windows &amp; macOS Control", "Connect laptops or enterprise teams to owned GPUs using TuxNest SSH without DevOps expertise."),
                ("BYO FREE-TIER &amp; PRO APIS", "OpenAI-Compat &amp; vLLM Ready", "Plug in OpenAI-compatible, vLLM, or LM Studio endpoints with explicit operator approval."),
            ],
        },
        "tuxnestdesktop": {
            "heading": "Desktop Harness Modes &amp; Dedicated GPU Pipelines",
            "sub": "Inspect how TuxNest Desktop structures compact local Small LLMs, dedicated reasoning steps, and full Windows GPU utilization.",
            "tabs": [
                ("chat", "Local Workspace", "Zero-code Windows desktop agent session", "Chat over project folders and documents using compact 3B–14B local models on loopback.", "runtime: 127.0.0.1:11434 · windows desktop", "$ ollama run qwen2.5:7b-instruct-q4_K_M", "100% GPU VRAM allocated · offline ready"),
                ("reason", "Dedicated Reasoning", "Multi-step local reasoning without cloud limits", "Dedicate laptop or 24GB–48GB RTX VRAM to structured planning, synthesis, and multi-pass checks.", "profile: dedicated reasoning · full gpu", "Pass 1: Scope constraints → Pass 2: Synthesis", "✓ Zero API rate throttling or token caps"),
                ("gpu", "Full GPU Utilization", "Automatic VRAM matching (0.5B to 72B+)", "Saturate owned NVIDIA/workstation GPUs cleanly from 2GB entry laptops up to dual-GPU 48GB systems.", "scheduler: vram-aware · gguf / vllm", "[gpu0] 23.4 GB / 24.0 GB VRAM utilized", "Throughput: 68 tok/s sustained local"),
                ("review", "Reviewed Artifacts", "Diff-first human approval before saving", "Every generated report, script, or edit is previewed clearly in Desktop before touching your drive.", "gate: explicit desktop review", "[staged] analysis-report.md (+94 lines)", "→ Operator approved &amp; saved locally"),
            ],
            "side": [
                ("DEDICATED DESKTOP APP", "Verified Microsoft Store Release", "One-click Windows 10/11 distribution engineered to keep Small LLMs focused and repeatable."),
                ("LAPTOP + HIGH-VRAM READY", "0.5B Edge to 48GB+ Workstations", "Run 0.5B–14B offline on laptops or saturate high-VRAM RTX cards for dedicated local reasoning."),
                ("ZERO CLOUD TELEMETRY", "100% Local Data Custody", "Keep company files, documents, and model state completely inside your own Windows machine."),
            ],
        },
        "tuxnestforvscode": {
            "heading": "VS Code Coding Modes &amp; Verification Loop",
            "sub": "Switch between Ask, Plan, Agent, and Test Verify inside Visual Studio Code to inspect Small-LLM guardrails.",
            "tabs": [
                ("ask", "Ask", "Read-only VS Code repository Q&amp;A", "Trace symbols, explain files, and inspect architecture cleanly inside VS Code without disk mutations.", "mode: ask · read-only · 127.0.0.1", "@workspace explain auth token flow", "qwen2.5-coder:7b · 0 files modified"),
                ("plan", "Plan", "Line-level diff planning before edits", "Small LLMs generate bounded patch proposals so you approve exact diff hunks right inside VS Code.", "mode: plan · diff preview", "[plan] src/api/routes.ts (+14 / -4)", "→ Waiting for editor approval"),
                ("agent", "Agent", "Bounded edits inside your workspace", "Apply approved patches systematically and iterate only over explicit workspace files.", "mode: agent · scoped file tools", "[edit] src/api/routes.ts applied cleanly", "✓ Lint &amp; TypeScript clean"),
                ("verify", "Test Verify", "Verified terminal test execution", "Run build scripts and unit tests inside VS Code so claims rest on real exit codes.", "gate: real exit code check", "$ npm test -- --run", "✓ Exit code 0 · 18/18 tests passing"),
            ],
            "side": [
                ("ENGINEERED FOR SMALL LLMS", "Compact 3B–14B Accuracy", "Strict context budgeting keeps local Ollama models crisp without drowning small context windows."),
                ("FLEXIBLE COMPUTE ENDPOINTS", "Local Ollama, vLLM &amp; BYO API", "Connect to 127.0.0.1 Ollama, LM Studio, or OpenAI-compatible endpoints cleanly."),
                ("MIT EXTENSION TRUST", "VS Code Marketplace 1.106+", "Transparent permissions, human diff gates, and verifiable test outputs built for production teams."),
            ],
        },
        "tuxnestssh": {
            "heading": "Zero-Ops SSH GPU Workflow Across Every OS",
            "sub": "See how TuxNest SSH eliminates DevOps guesswork across Linux, Windows, and macOS from capacity detection to startup cost savings.",
            "tabs": [
                ("detect", "1. Capacity Detect", "Match any laptop or owned GPU automatically", "Identify 2GB–12GB laptops or 24GB–1.5TB GPU nodes and select exact compatible model layouts.", "os: linux · windows · macos", "[scan] Detected 2x 24GB GPUs (48GB VRAM)", "Recommended: 70B Q4_K_M / 34B FP8"),
                ("keygen", "2. Zero-Ops Keys", "Guided SSH setup with zero terminal stress", "Generate verified ED25519 keys and configure host profiles through a clean cross-platform interface.", "ui: zero GPU/CLI knowledge required", "[ssh] ED25519 profile verified cleanly", "✓ Host gpu-node-01 ready (no manual bash)"),
                ("tunnel", "3. Encrypted Tunnel", "Loopback forwarding over strict SSH", "Map remote Ollama, vLLM, or llama.cpp endpoints directly to 127.0.0.1 without exposing public ports.", "transport: ssh encrypted loopback", "tunnel 127.0.0.1:11435 → gpu-node:11434", "✓ TLS-free localhost speed · zero egress leak"),
                ("scale", "4. Startup Savings", "Cut recurring AI token bills completely", "Run owned hardware or startup GPU credits cleanly from 0.5B laptops up to 1.7T MoE clusters.", "economics: fixed hardware · $0 token fees", "Monthly SaaS Token Spend → $0 recurring API", "✓ Team connected across Win, Mac &amp; Linux"),
            ],
            "side": [
                ("ZERO DEVOPS BARRIER", "Built for Founders &amp; Product Teams", "No CUDA debugging or SSH config syntax needed—connect teams in minutes across all 3 desktop OSes."),
                ("0.5B TO 1.7T MOE RANGE", "Matches Laptops to H200 Nodes", "Optimize 0.5B–14B laptops offline or drive 70B–1.7T MoE multi-node hardware cleanly."),
                ("SPLIT-PLANE PRIVACY", "Repositories Stay Local", "Only scoped inference requests traverse your encrypted SSH tunnel; source trees remain on local machines."),
            ],
        },
        "tuxnestlinux": {
            "heading": "Linux Harness Modes &amp; Hardware Execution",
            "sub": "Inspect how TuxNest Linux executes bounded local workflows natively with CUDA, ROCm, and SSH compute control.",
            "tabs": [
                ("inspect", "Inspect", "Fast Linux repository &amp; config analysis", "Traverse source trees and system configs locally using lightweight GGUF models on Ollama.", "host: linux · local loopback", "$ tuxnest-linux inspect ./service", "0 network calls · context scoped"),
                ("plan", "Plan Diffs", "Deterministic patch proposals on Linux", "Preview exact unified diffs before touching tracked files or systemd/container configs.", "gate: diff review before write", "[diff] cmd/worker.go (+11 / -3)", "→ Awaiting confirmation"),
                ("shell", "Bounded Shell", "Supervised command execution &amp; logs", "Run targeted Linux test suites and build commands with verified stdout/exit-code feedback.", "runner: bounded shell check", "$ pytest -q && cargo check", "✓ Exit code 0 · verified"),
                ("gpu", "CUDA · ROCm", "Native NVIDIA &amp; AMD GPU acceleration", "Pair local Linux workstations with CUDA/ROCm acceleration or forward over OpenSSH tunnels.", "runtime: cuda / rocm / ssh loopback", "[gpu] ROCm 6.x / CUDA device online", "✓ 127.0.0.1:11434 ready"),
            ],
            "side": [
                ("LIGHTWEIGHT FOOTPRINT", "Built for Minimalist Linux Setups", "Low overhead harness tuned for Ubuntu, Debian, Fedora, Arch, and headless dev environments."),
                ("CUDA &amp; ROCM READY", "Workstation &amp; Laptop Flexibility", "Scale smoothly from CPU/4GB laptop GGUFs to multi-GPU Linux engineering boxes."),
                ("SOVEREIGN CONTROL", "100% Air-Gap Compatible", "Run strictly offline on loopback or pair with private remote GPU nodes over standard OpenSSH."),
            ],
        },
    }

    cfg = configs[site_key]
    tab_btns = []
    tab_panels = []
    for idx, (tid, tlabel, h3_text, p_text, banner, cmd_line, status_line) in enumerate(cfg["tabs"]):
        is_first = idx == 0
        btn_cls = "bg-zinc-900 text-white shadow-xs" if is_first else "bg-white text-zinc-600 hover:text-zinc-950"
        panel_cls = "" if is_first else "hidden "
        tab_btns.append(
            f'<button type="button" role="tab" aria-selected="{"true" if is_first else "false"}" data-tn-tab="{tid}" '
            f'class="rounded-md {btn_cls} px-3.5 py-1.5 text-xs font-medium transition-colors">{tlabel}</button>'
        )
        tab_panels.append(
            f'<div data-tn-panel="{tid}" class="{panel_cls}mt-6 space-y-4">\n'
            f'  <h3 class="text-xl font-medium text-zinc-950">{h3_text}</h3>\n'
            f'  <p class="text-sm text-zinc-500 leading-relaxed">{p_text}</p>\n'
            '  <div class="rounded-lg border border-zinc-800 bg-zinc-950 p-4 font-mono text-xs leading-6 text-zinc-200">\n'
            f'    <div class="mb-2 text-[11px] text-zinc-400">{banner}</div>\n'
            f'    <div>{cmd_line}</div>\n'
            f'    <div class="text-emerald-400">{status_line}</div>\n'
            "  </div>\n"
            "</div>"
        )

    side_blocks = "".join(
        '<div class="p-6 hover:bg-[#F7F8F8] transition-colors">\n'
        f'  <span class="text-xs font-medium {"text-indigo-700" if idx == 0 else "text-zinc-500"}">{ey}</span>\n'
        f'  <h3 class="mt-1 text-base font-medium text-zinc-950">{hd}</h3>\n'
        f'  <p class="mt-1 text-sm text-zinc-500">{bd}</p>\n'
        "</div>"
        for idx, (ey, hd, bd) in enumerate(cfg["side"])
    )

    return f"""
<div class="px-auto">
  <section class="relative mx-auto max-w-7xl border-x border-b border-zinc-200 bg-white" aria-labelledby="tn-interactive-workflow">
    <div class="border-b border-zinc-200 px-4 py-12 text-center relative">
      <span class="pointer-events-none absolute -bottom-1.5 -left-1.5 z-20 size-2.5 rotate-45 border border-zinc-200 bg-white" aria-hidden="true"></span>
      <span class="pointer-events-none absolute -bottom-1.5 -right-1.5 z-20 size-2.5 rotate-45 border border-zinc-200 bg-white" aria-hidden="true"></span>
      <h2 id="tn-interactive-workflow" class="font-urbanist text-3xl sm:text-4xl font-semibold tracking-tight text-zinc-950">{cfg["heading"]}</h2>
      <p class="mx-auto mt-3 max-w-xl text-sm sm:text-base text-zinc-500">{cfg["sub"]}</p>
    </div>

    <div class="grid grid-cols-1 lg:grid-cols-12 border-b border-zinc-200 bg-white" data-tn-tabs>
      <div class="lg:col-span-7 border-b lg:border-b-0 lg:border-r border-zinc-200 bg-white p-6 sm:p-8 flex flex-col justify-between">
        <div>
          <div class="inline-flex flex-wrap gap-1.5 rounded-lg border border-zinc-200 bg-zinc-50 p-1" role="tablist" aria-label="Workspace modes">
            {"".join(tab_btns)}
          </div>
          {"".join(tab_panels)}
        </div>
      </div>

      <div class="lg:col-span-5 divide-y divide-zinc-200 bg-white">
        {side_blocks}
      </div>
    </div>
  </section>
</div>
"""


LLM_VRAM_TIERS = [
    ("0.5B – 1.5B", "2GB VRAM (or 4GB–8GB System RAM)", "Entry Laptop / Edge", "GGUF Q4/Q8 · Ollama / llama.cpp", "Instant local completions, lightweight CLI & quick Ask queries"),
    ("2B – 3B", "4GB VRAM (or 8GB System RAM)", "Standard Thin Laptop", "GGUF Q4_K_M · Local Small-LLM Harness", "Offline daily laptop assistant & bounded Plan workflows"),
    ("4B", "4GB–6GB VRAM (or 8GB–16GB System RAM)", "Modern Ultrabook", "GGUF Q4/Q6 · Local Small-LLM Harness", "Balanced compact reasoning & structured diff-first tool calls"),
    ("7B – 8B", "6GB–8GB VRAM (or 16GB System RAM)", "Creator Laptop / Single GPU", "Ollama / vLLM INT4 · Verified Agent Harness", "Full local VS Code & Desktop agentic coding workflows"),
    ("12B – 14B", "10GB–12GB VRAM (or 16GB–24GB System RAM)", "Desktop RTX / High-RAM Laptop", "GGUF Q4_K_M · vLLM AWQ / Ollama", "High-accuracy local Small-LLM reasoning & multi-file edits"),
    ("22B – 27B", "16GB–20GB VRAM (or 32GB System RAM)", "Pro Workstation GPU", "vLLM / llama.cpp · Dedicated Reasoning", "Dedicated desktop deep reasoning & sustained multi-step synthesis"),
    ("30B – 34B", "24GB VRAM (or 32GB–64GB System RAM)", "Single 24GB Flagship GPU", "vLLM FP8/AWQ · Ollama Full Offload", "Complete single-GPU saturation for heavy architecture & codegen"),
    ("70B – 72B", "48GB VRAM (e.g., 2x 24GB GPUs or 64GB+ Unified/System RAM)", "Dual-GPU / High-Unified Workstation", "Tensor Parallel 2x GPU · vLLM / EXL2", "Enterprise-grade private reasoning & large-context repo analysis"),
    ("120B – 235B (MoE)", "80GB–160GB VRAM (Multi-GPU / High-RAM Workstation)", "Multi-GPU Lab Node", "Sparse MoE Tensor Parallel · vLLM", "Dedicated enterprise research & high-efficiency expert routing"),
    ("300B – 405B", "240GB–320GB VRAM (4x–8x 80GB GPUs)", "4x–8x 80GB Server Node", "4–8x Tensor Parallel · vLLM / TRT-LLM", "Frontier private foundation model execution with zero cloud leakage"),
    ("670B – 760B (MoE)", "400GB–700GB+ VRAM (8x 80GB H100/H200 Node)", "8x H100 / H200 Single Node", "8-Way MoE + NVLink · vLLM / SGLang", "Maximum single-node AI lab throughput & multi-team serving"),
    ("1T – 1.7T (MoE)", "1TB–1.5TB+ VRAM (Multi-Node Enterprise Cluster)", "Multi-Node Sovereign Cluster", "Pipeline + Tensor Parallel Cluster", "Sovereign frontier cluster orchestration via TuxNest SSH control"),
]


def build_gpu_utilization_and_matrix_section(is_desktop_page: bool = False) -> str:
    """Site-scoped GPU capacity matrix: strictly Desktop reasoning/utilization when is_desktop_page=True, strictly SSH when False."""
    if is_desktop_page:
        badge = "TUXNEST DESKTOP · DEDICATED REASONING & FULL GPU UTILIZATION"
        heading = "Complete GPU Utilization &amp; LLM Sizing Architecture"
        sub = "Applications in TuxNest Desktop run dedicated multi-step reasoning pipelines with full Windows GPU and RAM utilization—matched cleanly to everyday laptops or high-VRAM workstations."
        tracks = [
            (
                "01 · DEDICATED DESKTOP REASONING",
                "Complete GPU &amp; LLM Utilization",
                "Purpose-built desktop pipelines keep local tensor cores saturated on dedicated reasoning, repository analysis, and reviewed artifact synthesis without cloud throttling.",
            ),
            (
                "02 · LAPTOP-FIRST OPTIMIZATION",
                "Optimized for Windows Laptops (0.5B–14B)",
                "Working on a standard laptop? TuxNest Desktop ships bounded context loops and quantized Small-LLM profiles (2GB–12GB VRAM or 4GB–24GB system RAM) for cool offline speed.",
            ),
            (
                "03 · OWNED HIGH-PERFORMANCE HARDWARE",
                "Full VRAM &amp; Workstation Scaling",
                "Already own an RTX 24GB GPU, dual 48GB workstation, or multi-GPU server? Match Ollama, vLLM, llama.cpp, or MoE layouts directly to your hardware capacity.",
            ),
            (
                "04 · VERIFIED WINDOWS DISTRIBUTION",
                "Zero Cloud Fees · Microsoft Store India",
                "Eliminate recurring SaaS token caps completely inside a zero-code desktop harness with local 127.0.0.1 execution and human diff approval before saving files.",
            ),
        ]
        cta_url = MS_STORE_URL
        cta_lbl = "Get TuxNest Desktop on Microsoft Store &#8599;"
        bottom_cards = [
            ("Dedicated Reasoning Engine", "Multi-pass synthesis and structured file generation tuned for maximum local accuracy."),
            ("Windows Laptop Efficiency", "Smooth GGUF Q4/Q6 profiles on 2GB–12GB VRAM and 4GB–16GB shared system memory."),
            ("Zero Cloud Dependency", "Complete offline privacy on 127.0.0.1 Ollama with operator-reviewed disk outputs."),
        ]
    else:
        badge = "TUXNEST SSH · ZERO-OPS CROSS-PLATFORM GPU ORCHESTRATION"
        heading = "From Thin Laptops to Multi-Node Clusters — Matched by Capacity"
        sub = "Whether optimizing an everyday laptop, saturating dedicated high-VRAM GPU hardware, or launching at startup stage with zero GPU knowledge—TuxNest SSH matches the right architecture across Linux, Windows, and macOS."
        tracks = [
            (
                "01 · ZERO-OPS CROSS-PLATFORM UI",
                "Linux · Windows · macOS Unified Control",
                "One consistent guided interface across Linux workstations, Windows laptops, and macOS systems—orchestrating local and remote GPUs with zero DevOps guesswork.",
            ),
            (
                "02 · LAPTOP-FIRST OPTIMIZATION",
                "Optimized for Laptops (0.5B–14B)",
                "Working on a standard laptop? Use compact quantized Small-LLM profiles (2GB–12GB VRAM or 4GB–24GB system RAM) locally before tunneling heavy jobs.",
            ),
            (
                "03 · OWNED HIGH-PERFORMANCE HARDWARE",
                "Capacity-Matched Architectures (22B–1.7T)",
                "Own a 24GB RTX card, dual 48GB GPUs, or an 8x 80GB node? TuxNest SSH aligns Ollama, vLLM, llama.cpp, and MoE multi-GPU layouts to your exact VRAM tier.",
            ),
            (
                "04 · STARTUP ZERO-KNOWLEDGE INTERFACE",
                "Cut Startup AI Costs Completely",
                "At startup stage with zero knowledge of GPUs, CUDA drivers, or SSH CLI flags? TuxNest SSH automates key setup and loopback forwarding to eliminate recurring API bills.",
            ),
        ]
        cta_url = "/startups/"
        cta_lbl = "Explore Startup AI Cost Reduction &#8594;"
        bottom_cards = [
            ("Linux Native UI", "Zero manual terminal flags on Ubuntu, Debian, Fedora &amp; Arch workstations."),
            ("Windows Native UI", "Zero-code graphical SSH key setup and loopback port mapping on Windows 10 &amp; 11."),
            ("macOS Unified &amp; SSH UI", "Drive Apple Silicon local memory or tunnel cleanly to remote GPU nodes."),
        ]

    track_cards = "".join(
        '<article class="border-r border-b border-zinc-200 bg-white hover:bg-[#F7F8F8] p-6 sm:p-8 transition-colors">\n'
        f'  <span class="text-xs font-semibold tracking-wider text-indigo-700">{eyebrow}</span>\n'
        f'  <h3 class="mt-2 font-urbanist text-xl font-semibold tracking-tight text-zinc-950">{title}</h3>\n'
        f'  <p class="mt-2 text-sm text-zinc-600 leading-relaxed">{body}</p>\n'
        "</article>"
        for eyebrow, title, body in tracks
    )

    rows_html = []
    for idx, (params, mem, hw_tier, runtime, workload) in enumerate(LLM_VRAM_TIERS):
        bg = "bg-white" if idx % 2 == 0 else "bg-zinc-50/60"
        rows_html.append(
            f'<tr class="border-b border-zinc-200 {bg} hover:bg-indigo-50/30 transition-colors">\n'
            f'  <td class="px-4 py-3.5 font-mono text-xs sm:text-sm font-semibold text-zinc-950 whitespace-nowrap">{params}</td>\n'
            f'  <td class="px-4 py-3.5 text-xs sm:text-sm font-medium text-indigo-700">{mem}</td>\n'
            f'  <td class="px-4 py-3.5 text-xs sm:text-sm text-zinc-700">{hw_tier}</td>\n'
            f'  <td class="px-4 py-3.5 font-mono text-xs text-zinc-600">{runtime}</td>\n'
            f'  <td class="px-4 py-3.5 text-xs sm:text-sm text-zinc-600">{workload}</td>\n'
            "</tr>"
        )

    bottom_html = "".join(
        f'<div class="rounded-lg border border-zinc-200 bg-white p-4"><strong class="block text-zinc-950">{bt}</strong><span class="text-zinc-500">{bd}</span></div>'
        for bt, bd in bottom_cards
    )

    return (
        '<div class="px-auto">\n'
        '  <section class="relative mx-auto max-w-7xl border-x border-b border-zinc-200 bg-white" aria-labelledby="tn-gpu-matrix-heading">\n'
        '    <div class="relative border-b border-zinc-200 px-4 py-12 text-center">\n'
        f"      {corner_crosshairs(top=False, bottom=True)}\n"
        f'      <span class="inline-flex items-center rounded-full border border-zinc-200 bg-zinc-50 px-3 py-1 text-xs font-medium text-zinc-700">{badge}</span>\n'
        f'      <h2 id="tn-gpu-matrix-heading" class="mt-3 font-urbanist text-3xl sm:text-4xl font-semibold tracking-tight text-zinc-950">{heading}</h2>\n'
        f'      <p class="mx-auto mt-3 max-w-2xl text-sm sm:text-base text-zinc-500">{sub}</p>\n'
        "    </div>\n"
        '    <div class="grid grid-cols-1 md:grid-cols-2 border-l border-zinc-200 bg-white">\n'
        f"      {track_cards}\n"
        "    </div>\n"
        '    <div class="p-4 sm:p-8 lg:p-10 bg-zinc-50/40">\n'
        '      <div class="mb-5 flex flex-wrap items-end justify-between gap-4">\n'
        '        <div>\n'
        '          <span class="text-xs font-semibold uppercase tracking-wider text-zinc-500">Official Hardware &amp; Memory Planning Table</span>\n'
        '          <h3 class="mt-1 font-urbanist text-2xl font-semibold tracking-tight text-zinc-950">LLM Parameter Scale vs. GPU VRAM &amp; System RAM</h3>\n'
        "        </div>\n"
        f'        <a href="{cta_url}" class="inline-flex items-center rounded-full border border-zinc-200 bg-white px-4 py-2 text-xs font-medium text-zinc-800 hover:border-zinc-400 hover:text-zinc-950 transition-colors">{cta_lbl}</a>\n'
        "      </div>\n"
        '      <div class="overflow-x-auto rounded-lg border border-zinc-200 bg-white shadow-2xs">\n'
        '        <table class="w-full min-w-[720px] border-collapse text-left">\n'
        '          <thead>\n'
        '            <tr class="border-b border-zinc-200 bg-zinc-50 text-[11px] font-semibold uppercase tracking-wider text-zinc-600">\n'
        '              <th class="px-4 py-3">Model Size</th>\n'
        '              <th class="px-4 py-3">VRAM / System RAM Required</th>\n'
        '              <th class="px-4 py-3">Hardware Class</th>\n'
        '              <th class="px-4 py-3">Architecture / Runtime</th>\n'
        '              <th class="px-4 py-3">Recommended Workload</th>\n'
        "            </tr>\n"
        "          </thead>\n"
        f'          <tbody>{"".join(rows_html)}</tbody>\n'
        "        </table>\n"
        "      </div>\n"
        '      <div class="mt-6 grid grid-cols-1 sm:grid-cols-3 gap-4 text-xs sm:text-sm">\n'
        f"        {bottom_html}\n"
        "      </div>\n"
        "    </div>\n"
        "  </section>\n"
        "</div>"
    )


def build_prebuilt_faq_section(heading: str, items: list[tuple[str, str]]) -> str:
    """Exact PrebuiltUI FAQ section (centered header + bg-gray-50 rounded-md chevron cards)."""
    chevron = (
        '<svg class="tn-faq-chevron size-4 shrink-0 text-zinc-500 transition-transform duration-200" '
        'viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">'
        '<path d="m6 9 6 6 6-6"/></svg>'
    )
    cards = "".join(
        f'<details class="tn-faq-item rounded-md border border-zinc-200 bg-gray-50 overflow-hidden">\n'
        f'  <summary class="flex cursor-pointer items-center justify-between gap-4 p-4 text-sm sm:text-base font-medium text-zinc-900 hover:bg-zinc-100 transition-colors">{q}{chevron}</summary>\n'
        f'  <div class="px-4 pb-4 text-sm text-zinc-600 leading-relaxed">{a}</div>\n'
        "</details>"
        for q, a in items
    )
    return (
        '<div class="px-auto">\n'
        '  <section class="relative mx-auto max-w-7xl border-x border-b border-zinc-200 bg-white">\n'
        '    <div class="relative border-b border-zinc-200 px-4 py-14 text-center">\n'
        f"      {corner_crosshairs(top=False, bottom=True)}\n"
        f'      <h2 class="font-urbanist text-3xl sm:text-4xl font-semibold tracking-tight text-zinc-950">{heading}</h2>\n'
        '      <p class="mx-auto mt-3 max-w-xl text-sm sm:text-base text-zinc-500">Enterprise architecture, Small-LLM harness design, GPU compute routing, and security boundaries.</p>\n'
        "    </div>\n"
        f'    <div class="mx-auto max-w-3xl space-y-3 px-4 py-12">{cards}</div>\n'
        "  </section>\n"
        "</div>"
    )


def build_dashed_cta(site_key: str) -> str:
    """Exact PrebuiltUI pre-footer dashed CTA box with circular corner dots."""
    ctas = {
        "tuxnest": ("India’s First Hybrid-Compute", "Agentic AI Ecosystem.", "Explore Product Suite", "/platform/"),
        "tuxnestdesktop": ("India’s First Local Agentic AI", "Harness for Small LLMs.", "Get on Microsoft Store", MS_STORE_URL),
        "tuxnestforvscode": ("India’s First Local Agentic", "Coding Harness for Small LLMs.", "Install from Marketplace", VSCODE_MARKETPLACE_URL),
        "tuxnestlinux": ("India’s First Lightweight", "Agentic AI Harness for Linux.", "Explore Ecosystem", "https://tuxnest.pages.dev/"),
        "tuxnestssh": ("India’s First Zero-Ops Cross-Platform", "SSH GPU AI Orchestrator.", "Explore 0.5B–1.7T Matrix", "/gpu-sizing/"),
    }
    l1, l2, btn, href = ctas[site_key]
    dot = '<span class="hidden md:block size-2 rounded-full bg-zinc-200 absolute {pos}" aria-hidden="true"></span>'
    dots = (
        dot.format(pos="-top-1 -left-1")
        + dot.format(pos="-top-1 -right-1")
        + dot.format(pos="-bottom-1 -left-1")
        + dot.format(pos="-bottom-1 -right-1")
    )
    return (
        '<div class="px-auto">\n'
        '  <section class="relative mx-auto max-w-7xl border-x border-b border-zinc-200 bg-white px-4 py-12 sm:px-10 sm:py-16">\n'
        f"    {corner_crosshairs(top=False, bottom=True)}\n"
        '    <div class="relative mx-auto flex max-w-5xl flex-col items-start justify-between gap-6 border-y md:border border-dashed border-zinc-200 px-6 py-10 sm:px-12 md:flex-row md:items-center">\n'
        f"      {dots}\n"
        '      <h2 class="font-urbanist text-2xl sm:text-4xl font-semibold tracking-tight text-zinc-950 leading-tight">\n'
        f"        {l1}<br>{l2}\n"
        "      </h2>\n"
        f'      <a href="{href}" class="inline-flex items-center gap-2 rounded-md bg-zinc-900 px-6 py-3 text-sm font-medium text-white hover:bg-zinc-800 transition-colors shrink-0">{btn} &#8594;</a>\n'
        "    </div>\n"
        "  </section>\n"
        "</div>"
    )


def build_footer(site_key: str) -> str:
    """Site-scoped PrebuiltUI light footer: Ecosystem indexes all 5 apps; standalone sites list only themselves."""
    logo_src = get_logo_src(site_key)
    names = {
        "tuxnest": ("tuxnest", "India’s First Hybrid-Compute Agentic AI Ecosystem. Uniting local workspaces, editor harnesses, and zero-ops GPU control."),
        "tuxnestdesktop": ("tuxnest desktop", "India’s First Local Agentic AI Harness for Small LLMs. Dedicated reasoning and full Windows GPU utilization."),
        "tuxnestforvscode": ("tuxnest vscode", "India’s First Local Agentic Coding Harness for Small LLMs inside Visual Studio Code."),
        "tuxnestlinux": ("tuxnest linux", "India’s First Lightweight Agentic AI Harness for Linux. Deterministic tooling and native acceleration."),
        "tuxnestssh": ("tuxnest ssh", "India’s First Zero-Ops Cross-Platform SSH GPU AI Orchestrator across Linux, Windows, and macOS."),
    }
    wordmark, desc = names[site_key]

    meta_by_site = {
        "tuxnest": {
            "pill": '<span>Local + Hybrid AI</span><span class="text-zinc-300">·</span><span>Desktop · VS Code · SSH · Linux</span>',
            "dist": [
                (MS_STORE_URL, "Microsoft Store"),
                (VSCODE_MARKETPLACE_URL, "VS Code Marketplace"),
                ("https://tuxnestssh.pages.dev/", "TuxNest SSH"),
                (INTRO_VIDEO_URL, "Product Demo"),
            ],
            "cols": [
                ("Product Suite", [
                    ("https://tuxnest.pages.dev/", "TuxNest Ecosystem", ""),
                    ("https://tuxnestdesktop.pages.dev/", "TuxNest Desktop", ""),
                    ("https://tuxnestforvscode.pages.dev/", "TuxNest for VS Code", ""),
                    ("https://tuxnestssh.pages.dev/", "TuxNest SSH", new_badge_with_ticks("NEW")),
                    ("https://tuxnestlinux.pages.dev/", "TuxNest Linux", new_badge_with_ticks("NEXT")),
                ]),
                ("Architecture &amp; GPU", [
                    ("/local-first-ai/", "Local-First AI", ""),
                    ("https://tuxnestdesktop.pages.dev/gpu-utilization/", "Desktop GPU Matrix", ""),
                    ("https://tuxnestssh.pages.dev/gpu-sizing/", "0.5B–1.7T SSH Sizing", ""),
                    ("/remote-gpu/", "Hybrid Compute", ""),
                ]),
                ("Documentation", [
                    ("/platform/", "Platform Directory", ""),
                    ("/developer-workflows/", "Workflows Overview", ""),
                    ("/enterprise/", "Enterprise Readiness", ""),
                    ("/roadmap/", "Product Roadmap", ""),
                ]),
                ("Trust &amp; Governance", [
                    ("/privacy/", "Privacy &amp; Data Control", ""),
                    ("/legal/", "Licensing &amp; Legal", ""),
                    ("/llms.txt", "AI Reference (llms.txt)", ""),
                    ("/sitemap.xml", "XML Sitemap", ""),
                ]),
            ],
        },
        "tuxnestdesktop": {
            "pill": '<span>Windows 10/11 App</span><span class="text-zinc-300">·</span><span>0.5B–1.7T GPU Matrix</span><span class="text-zinc-300">·</span><span>100% Local</span>',
            "dist": [
                (MS_STORE_URL, "Microsoft Store"),
                ("/gpu-utilization/", "GPU Matrix"),
                ("/download/", "Download Options"),
                (INTRO_VIDEO_URL, "Working Demo"),
            ],
            "cols": [
                ("TuxNest Desktop", [
                    ("/", "Overview", ""),
                    ("/product/", "Desktop Harness", ""),
                    ("/download/", "Download &amp; Setup", ""),
                    ("/release/", "Release Notes", ""),
                ]),
                ("GPU &amp; Reasoning", [
                    ("/gpu-utilization/", "Dedicated Reasoning", new_badge_with_ticks("NEW")),
                    ("/gpu-utilization/", "Laptop 0.5B–14B", ""),
                    ("/remote-gpu/", "Workstation Offload", ""),
                    ("/local-only/", "Local 127.0.0.1 Mode", ""),
                ]),
                ("Documentation", [
                    ("/guides/", "Desktop Workflows", ""),
                    ("/architecture/", "Architecture", ""),
                    ("/docs/", "Documentation", ""),
                    ("/faq/", "Desktop FAQ", ""),
                ]),
                ("Ecosystem &amp; Trust", [
                    ("https://tuxnest.pages.dev/", "TuxNest Ecosystem Hub &#8599;", ""),
                    ("/privacy/", "Privacy &amp; Custody", ""),
                    ("/llms.txt", "AI Reference (llms.txt)", ""),
                    ("/sitemap.xml", "XML Sitemap", ""),
                ]),
            ],
        },
        "tuxnestforvscode": {
            "pill": '<span>VS Code 1.106+</span><span class="text-zinc-300">·</span><span>Ask · Plan · Agent</span><span class="text-zinc-300">·</span><span>Local Ollama</span>',
            "dist": [
                (VSCODE_MARKETPLACE_URL, "VS Code Marketplace"),
                ("/documentation/", "Documentation"),
                ("/download/", "Install Guide"),
                (INTRO_VIDEO_URL, "Working Demo"),
            ],
            "cols": [
                ("TuxNest for VS Code", [
                    ("/", "Overview", ""),
                    ("/vscode/", "Coding Harness", ""),
                    ("/download/", "Extension Install", ""),
                    ("/releases/", "Releases", ""),
                ]),
                ("Modes &amp; Models", [
                    ("/docs/agent/", "Ask · Plan · Agent", new_badge_with_ticks("NEW")),
                    ("/models/", "Small LLMs (3B–14B)", ""),
                    ("/remote-gpu/", "Remote GPU Offload", ""),
                    ("/use-cases/", "Engineering Use Cases", ""),
                ]),
                ("Documentation", [
                    ("/documentation/", "Docs Hub", ""),
                    ("/docs/getting-started/", "Getting Started", ""),
                    ("/articles/", "Engineering Guides", ""),
                    ("/enterprise/", "Enterprise Teams", ""),
                ]),
                ("Ecosystem &amp; Trust", [
                    ("https://tuxnest.pages.dev/", "TuxNest Ecosystem Hub &#8599;", ""),
                    ("/faq/", "VS Code FAQ", ""),
                    ("/llms.txt", "AI Reference (llms.txt)", ""),
                    ("/sitemap.xml", "XML Sitemap", ""),
                ]),
            ],
        },
        "tuxnestssh": {
            "pill": '<span>0.5B–1.7T Models</span><span class="text-zinc-300">·</span><span>Linux · Win · Mac</span><span class="text-zinc-300">·</span><span>Zero-Ops SSH</span>',
            "dist": [
                ("/gpu-sizing/", "0.5B–1.7T GPU Matrix"),
                ("/startups/", "Startup Cost Guide"),
                ("/platforms/", "Linux · Win · Mac"),
                (INTRO_VIDEO_URL, "Working Demo"),
            ],
            "cols": [
                ("TuxNest SSH", [
                    ("/", "Overview", ""),
                    ("/gpu-sizing/", "0.5B–1.7T Sizing Matrix", new_badge_with_ticks("NEW")),
                    ("/startups/", "Startup Cost Elimination", ""),
                    ("/platforms/", "Linux · Win · macOS UI", ""),
                ]),
                ("Hardware Scale", [
                    ("/gpu-sizing/", "Laptop 0.5B–14B Profiles", ""),
                    ("/gpu-sizing/", "24GB–48GB Owned GPUs", ""),
                    ("/gpu-sizing/", "120B–1.7T MoE Clusters", ""),
                    ("/startups/", "Zero GPU Knowledge Flow", ""),
                ]),
                ("Architecture", [
                    ("/architecture/", "Split-Plane SSH Design", ""),
                    ("/architecture/", "Ollama &amp; vLLM Alignment", ""),
                    ("/platforms/", "Cross-Platform Keys", ""),
                    ("/faq/", "SSH &amp; Sizing FAQ", ""),
                ]),
                ("Ecosystem &amp; Trust", [
                    ("https://tuxnest.pages.dev/", "TuxNest Ecosystem Hub &#8599;", ""),
                    ("https://tuxnest.pages.dev/privacy/", "Security &amp; Data Custody", ""),
                    ("/llms.txt", "AI Reference (llms.txt)", ""),
                    ("/sitemap.xml", "XML Sitemap", ""),
                ]),
            ],
        },
        "tuxnestlinux": {
            "pill": '<span>Linux Harness</span><span class="text-zinc-300">·</span><span>Local Ollama · GGUF</span><span class="text-zinc-300">·</span><span>CUDA &amp; ROCm</span>',
            "dist": [
                ("/features/", "Linux Harness"),
                ("/hardware/", "CUDA &amp; ROCm"),
                ("/roadmap/", "Linux Roadmap"),
                (INTRO_VIDEO_URL, "Working Demo"),
            ],
            "cols": [
                ("TuxNest Linux", [
                    ("/", "Overview", ""),
                    ("/features/", "Harness Capabilities", ""),
                    ("/how-it-works/", "Architecture", ""),
                    ("/hardware/", "Hardware Support", ""),
                ]),
                ("Workflows &amp; Runtime", [
                    ("/use-cases/", "Linux Use Cases", ""),
                    ("/roadmap/", "Release Roadmap", new_badge_with_ticks("PLAN")),
                    ("/faq/", "Linux FAQ", ""),
                    ("/hardware/", "Ollama &amp; llama.cpp", ""),
                ]),
                ("Deployment", [
                    ("/features/", "Workspace Inspection", ""),
                    ("/how-it-works/", "Encrypted SSH GPUs", ""),
                    ("/use-cases/", "Air-Gapped Execution", ""),
                    ("/roadmap/", "Packaging Track", ""),
                ]),
                ("Ecosystem &amp; Trust", [
                    ("https://tuxnest.pages.dev/", "TuxNest Ecosystem Hub &#8599;", ""),
                    ("https://tuxnest.pages.dev/privacy/", "Privacy &amp; Custody", ""),
                    ("/llms.txt", "AI Reference (llms.txt)", ""),
                    ("/sitemap.xml", "XML Sitemap", ""),
                ]),
            ],
        },
    }

    m = meta_by_site[site_key]
    dist_links = []
    for idx, (href, lbl) in enumerate(m["dist"]):
        pad = "pr-3" if idx == 0 else ("pl-3" if idx == len(m["dist"]) - 1 else "px-3")
        dist_links.append(f'<a href="{href}" class="{pad} hover:text-zinc-950">{lbl}</a>')

    cols_html = []
    for col_title, links in m["cols"]:
        items_html = "".join(
            f'<a href="{href}" class="block text-zinc-500 hover:text-zinc-950">{lbl}{badge}</a>'
            for href, lbl, badge in links
        )
        cols_html.append(
            '<div class="space-y-2.5">\n'
            f'  <h3 class="text-sm font-medium text-zinc-950 mb-3">{col_title}</h3>\n'
            f"  {items_html}\n"
            "</div>"
        )

    return f"""
<div class="px-auto">
  <footer class="relative overflow-hidden mx-auto max-w-7xl border-x border-b border-zinc-200 bg-white pt-16 text-zinc-600">
    <div class="px-4 sm:px-8">
      <div class="flex flex-col justify-between gap-8 md:flex-row md:items-start">
        <div>
          <a href="/" class="inline-flex items-center gap-2.5">
            <img src="{logo_src}" width="32" height="32" alt="TuxNest" class="h-8 w-8 object-contain">
            <span class="font-urbanist text-xl font-bold tracking-tight text-zinc-950">{wordmark}</span>
          </a>
          <p class="mt-3 max-w-sm text-sm text-zinc-500 leading-relaxed">{desc}</p>
          <div class="mt-4 inline-flex items-center gap-1 rounded-full border border-zinc-200 bg-slate-50 px-3 py-1 text-xs text-zinc-600">
            {m["pill"]}
          </div>
        </div>
        <div class="text-left md:text-right">
          <span class="block text-xs font-semibold uppercase tracking-wider text-zinc-900">Official Distribution</span>
          <div class="mt-3 inline-flex flex-wrap items-center divide-x divide-zinc-200 text-sm text-zinc-600">
            {"".join(dist_links)}
          </div>
        </div>
      </div>

      <div class="mt-12 grid grid-cols-2 gap-8 border-t border-zinc-200 pt-12 pb-12 sm:grid-cols-4 text-sm">
        {"".join(cols_html)}
      </div>
    </div>

    <div class="pointer-events-none select-none overflow-hidden text-center font-urbanist text-[15vw] sm:text-[135px] font-bold leading-none tracking-tighter text-zinc-100 -mb-5" aria-hidden="true">
      {wordmark}
    </div>

    <div class="relative z-10 border-t border-zinc-200 bg-white/80 backdrop-blur-xs py-4 px-4 text-center text-sm text-zinc-500">
      Copyright 2026 &copy; TuxNest. Built in India. All rights reserved.
    </div>
  </footer>
</div>"""


def build_404_page(site_key: str) -> str:
    site_names = {
        "tuxnest": "TuxNest",
        "tuxnestdesktop": "TuxNest Desktop",
        "tuxnestforvscode": "TuxNest for VS Code",
        "tuxnestssh": "TuxNest SSH",
        "tuxnestlinux": "TuxNest Linux",
    }
    name = site_names.get(site_key, "TuxNest")
    return f"""<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width,initial-scale=1">
  <meta name="robots" content="noindex,follow">
  <title>Page not found | {name}</title>
  <link rel="stylesheet" href="/assets/css/tailwind-ui.css">
</head>
<body class="bg-white text-zinc-900 antialiased">
{build_suite_bar(site_key)}
{build_header(site_key, "/404")}
<div class="px-auto">
  <main class="relative mx-auto flex min-h-[60vh] max-w-7xl flex-col items-center justify-center border-x border-b border-zinc-200 px-4 py-20 text-center">
    <div class="bg-grid pointer-events-none absolute inset-0 -z-10" aria-hidden="true"></div>
    {corner_crosshairs(top=True, bottom=True)}
    <span class="rounded-full border border-zinc-200 bg-white px-3 py-1 text-xs font-medium text-zinc-600">404 · Not found</span>
    <h1 class="mt-4 font-urbanist text-4xl sm:text-5xl font-bold tracking-tight text-zinc-950">Page not found</h1>
    <p class="mt-3 max-w-md text-sm sm:text-base text-zinc-500">Explore the current {name} products, guides, and documentation.</p>
    <div class="mt-7 flex flex-wrap justify-center gap-3">
      <a href="/" class="rounded-full bg-zinc-800 px-6 py-2.5 text-sm font-medium text-white hover:opacity-90">Return to {name}</a>
      <a href="https://tuxnest.pages.dev/" class="rounded-full border border-zinc-200 bg-white px-6 py-2.5 text-sm font-medium text-zinc-800 hover:bg-zinc-50">TuxNest Ecosystem &#8599;</a>
    </div>
  </main>
</div>
{build_footer(site_key)}
<script src="/assets/js/tuxnest-ui.js" defer></script>
</body>
</html>
"""
