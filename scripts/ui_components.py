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

    sites = [
        ("Ecosystem", "https://tuxnest.pages.dev/", site_key == "tuxnest"),
        ("Desktop", "https://tuxnestdesktop.pages.dev/", site_key == "tuxnestdesktop"),
        ("VS Code", "https://tuxnestforvscode.pages.dev/", site_key == "tuxnestforvscode"),
        ("SSH", "https://tuxnestssh.pages.dev/", site_key == "tuxnestssh"),
        ("Linux", "https://tuxnestlinux.pages.dev/", site_key == "tuxnestlinux"),
    ]
    switcher = "".join(
        f'<a href="{u}" class="{"font-semibold text-white underline underline-offset-4" if act else "text-indigo-100 hover:text-white"} text-xs transition-colors">{lbl}</a>'
        for lbl, u, act in sites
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
            ("/remote-gpu/", "TuxNest SSH", False),
            ("/guides/", "Workflows", False),
            ("/privacy/", "Security", False),
        ]
        cta_href = MS_STORE_URL
        cta_text = "Microsoft Store"
        cta_icon = ""
        util_link = f'<a href="{INTRO_VIDEO_URL}" class="hidden lg:inline-flex items-center gap-1.5 text-sm text-zinc-600 hover:text-zinc-950 whitespace-nowrap">{play_icon}Watch Demo</a>'
        mobile_extra = [
            (INTRO_VIDEO_URL, "Watch Demo Video"),
            ("https://tuxnestssh.pages.dev/", "TuxNest SSH Site"),
            ("/download/", "Download Options"),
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
        util_link = f'<a href="https://tuxnestdesktop.pages.dev/gpu-utilization/" class="hidden lg:inline-flex items-center gap-1.5 text-sm text-zinc-600 hover:text-zinc-950 whitespace-nowrap">Desktop GPU</a>'
        mobile_extra = [
            (INTRO_VIDEO_URL, "Watch Demo Video"),
            ("https://tuxnest.pages.dev/", "TuxNest Ecosystem"),
            ("https://tuxnestdesktop.pages.dev/gpu-utilization/", "Desktop GPU Utilization"),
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
            ("/product/", "Ecosystem Overview"),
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
        cta_href = "https://tuxnest.pages.dev/"
        cta_text = "Explore Ecosystem"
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
            "sub": "Zero-code Windows desktop workspace engineered to run compact 3B–14B local models, manage multi-step agent tasks, review changes, and tunnel seamlessly to your own GPU.",
            "pill_cmd": "Local-Private · Zero cloud lock-in · Microsoft Store India",
            "primary_text": "Get on Microsoft Store",
            "primary_href": MS_STORE_URL,
            "secondary_text": "Watch Working Demo",
            "secondary_href": INTRO_VIDEO_URL,
        },
        "tuxnestforvscode": {
            "badge": "India’s First Local Agentic Coding Harness for Small LLMs",
            "h1_pre": "India’s First Local Agentic",
            "h1_accent": "Coding Harness for Small LLMs.",
            "sub": "Autonomous Ask, Plan, and Agent workflows inside Visual Studio Code. Optimized for compact local Ollama models, SSH-hosted remote GPUs, diff-first review, and verified test execution.",
            "pill_cmd": "VS Code 1.106+ · Local Ollama · Encrypted SSH GPU",
            "primary_text": "Install from Marketplace",
            "primary_href": VSCODE_MARKETPLACE_URL,
            "secondary_text": "Watch Working Demo",
            "secondary_href": INTRO_VIDEO_URL,
        },
        "tuxnestlinux": {
            "badge": "India’s First Lightweight Agentic AI Harness for Linux",
            "h1_pre": "India’s First Lightweight",
            "h1_accent": "Agentic AI Harness for Linux.",
            "sub": "Built for Linux engineering workflows: deterministic tool execution on small local models, encrypted SSH GPU forwarding, and full terminal-to-workspace transparency.",
            "pill_cmd": "ssh -L 11435:127.0.0.1:11434 user@gpu-workstation",
            "primary_text": "Explore Linux Harness",
            "primary_href": "/features/",
            "secondary_text": "Watch Intro Video",
            "secondary_href": INTRO_VIDEO_URL,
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

    stack_tiles = [
        ("Small-LLM Harness", "M12 3a9 9 0 1 0 9 9 9 9 0 0 0-9-9zm0 4a5 5 0 1 1-5 5 5 5 0 0 1 5-5z"),
        ("VS Code Coding", "M17 3l4 2v14l-4 2-9-7-4 3-2-1.5 5-3.5-5-3.5L4 7l4 3z"),
        ("Windows Desktop", "M4 5h16a1 1 0 0 1 1 1v9a1 1 0 0 1-1 1H4a1 1 0 0 1-1-1V6a1 1 0 0 1 1-1zm5 14h6"),
        ("SSH Remote GPU", "M5 12h14M13 6l6 6-6 6"),
        ("Linux Native", "M12 2l3 6 6 1-4.5 4.2 1.2 6.3L12 16.5 6.3 19.5l1.2-6.3L3 9l6-1z"),
    ]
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


def build_marquee_bar() -> str:
    """Enterprise PrebuiltUI hairline marquee showcasing capabilities across all 5 applications."""
    items = [
        ("ECOSYSTEM", "India’s First Hybrid-Compute Agentic AI Ecosystem", "https://tuxnest.pages.dev/"),
        ("DESKTOP", "India’s First Local Agentic AI Harness for Small LLMs", "https://tuxnestdesktop.pages.dev/"),
        ("VS CODE", "India’s First Local Agentic Coding Harness for Small LLMs", "https://tuxnestforvscode.pages.dev/"),
        ("SSH", "India’s First Zero-Ops Cross-Platform SSH GPU AI Orchestrator", "https://tuxnestssh.pages.dev/"),
        ("LINUX", "India’s First Lightweight Agentic AI Harness for Linux", "https://tuxnestlinux.pages.dev/"),
        ("GPU MATRIX", "Dedicated Reasoning & LLM Capacity Matrix (0.5B to 1.7T MoE)", "https://tuxnestdesktop.pages.dev/gpu-utilization/"),
        ("DEMO", "Watch TuxNest Live Product Walkthrough", INTRO_VIDEO_URL),
    ]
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
    """Enterprise Product Suite & Architecture grid with distinct icons (zero repeated penguin icons)."""
    apps = [
        (
            "TuxNest Ecosystem",
            "Hybrid-Compute AI Suite",
            "India’s First Hybrid-Compute Agentic AI Ecosystem uniting desktop, editor, and remote GPU orchestration.",
            "https://tuxnest.pages.dev/",
            "https://tuxnest.pages.dev/platform/",
            "Open Suite",
            "M12 2L2 7l10 5 10-5-10-5zM2 17l10 5 10-5M2 12l10 5 10-5",
        ),
        (
            "TuxNest Desktop",
            "Microsoft Store (India)",
            "India’s First Local Agentic AI Harness for Small LLMs. Zero-code Windows workspace with reviewed artifacts.",
            MS_STORE_URL,
            "https://tuxnestdesktop.pages.dev/",
            "Microsoft Store",
            "M4 5h16a1 1 0 0 1 1 1v9a1 1 0 0 1-1 1H4a1 1 0 0 1-1-1V6a1 1 0 0 1 1-1zm5 14h6",
        ),
        (
            "TuxNest for VS Code",
            "VS Code Marketplace",
            "India’s First Local Agentic Coding Harness for Small LLMs. Ask, Plan, and Agent modes with diff verification.",
            VSCODE_MARKETPLACE_URL,
            "https://tuxnestforvscode.pages.dev/",
            "Marketplace",
            "M17 3l4 2v14l-4 2-9-7-4 3-2-1.5 5-3.5-5-3.5L4 7l4 3z",
        ),
        (
            "TuxNest Linux",
            "Linux Harness",
            "India’s First Lightweight Agentic AI Harness for Linux. Designed for local Ollama, CUDA/ROCm, and SSH GPUs.",
            "https://tuxnestlinux.pages.dev/",
            "https://tuxnestlinux.pages.dev/roadmap/",
            "Linux Track",
            "M4 17l6-6-6-6M12 19h8",
        ),
        (
            "Small-LLM Execution",
            "0.5B–1.7T GPU Matrix",
            "Dedicated desktop reasoning on laptops (2GB–12GB VRAM) and full GPU utilization up to multi-node MoE clusters.",
            "https://tuxnestdesktop.pages.dev/gpu-utilization/",
            "https://tuxnestssh.pages.dev/gpu-sizing/",
            "GPU Matrix",
            "M12 3a9 9 0 1 0 9 9 9 9 0 0 0-9-9zm0 5a4 4 0 1 1-4 4 4 4 0 0 1 4-4z",
        ),
        (
            "TuxNest SSH",
            "Linux · Windows · macOS",
            "India’s First Zero-Ops Cross-Platform SSH GPU AI Orchestrator—cut startup AI costs with zero GPU setup knowledge.",
            "https://tuxnestssh.pages.dev/",
            "https://tuxnestssh.pages.dev/startups/",
            "Open SSH Site",
            "M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z",
        ),
        (
            "BYO Free-Tier APIs",
            "Provider Agnostic",
            "Bring your own OpenAI-compatible, vLLM, LM Studio, or free-tier API key when external scale is needed.",
            "https://tuxnestforvscode.pages.dev/models/",
            "https://tuxnest.pages.dev/privacy/",
            "Boundaries",
            "M21 2l-2 2m-7.61 7.61a5.5 5.5 0 1 1-7.778 7.778 5.5 5.5 0 0 1 7.777-7.777zm0 0L15.5 7.5m0 0l3 3L22 7l-3-3m-3.5 3.5L19 4",
        ),
        (
            "Product Walkthrough",
            "Working Intro Video",
            "Watch the pre-launch working walkthrough showcasing TuxNest’s local agentic harness and hybrid GPU flow.",
            INTRO_VIDEO_URL,
            "https://tuxnest.pages.dev/developer-workflows/",
            "Watch Video",
            "M5 3l14 9-14 9V3z",
        ),
    ]

    cells = []
    for title, tag, desc, open_url, details_url, cta_lbl, svg_d in apps:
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
        '    <h2 class="text-center text-xs sm:text-sm font-medium uppercase tracking-wider text-zinc-600 m-0">TuxNest Product Suite &amp; Hybrid-Compute Capabilities</h2>\n'
        "  </div>\n"
        '  <div class="mx-auto max-w-7xl grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 border-l border-zinc-200 bg-white">\n'
        f'    {"".join(cells)}\n'
        "  </div>\n"
        "</div>"
    )


def build_video_showcase() -> str:
    """Enterprise PrebuiltUI video showcase featuring an interactive click-to-play product walkthrough."""
    return f"""
<div class="px-auto">
  <section class="relative mx-auto max-w-7xl border-x border-b border-zinc-200 bg-white" aria-labelledby="tn-intro-video">
    <div class="relative border-b border-zinc-200 px-4 py-12 text-center">
      {corner_crosshairs(top=False, bottom=True)}
      <span class="inline-flex items-center rounded-full border border-zinc-200 bg-zinc-50 px-3 py-1 text-xs font-medium text-zinc-600">Working Product Walkthrough</span>
      <h2 id="tn-intro-video" class="mt-3 font-urbanist text-3xl sm:text-4xl font-semibold tracking-tight text-zinc-950">See the TuxNest Agentic Harness in Action</h2>
      <p class="mx-auto mt-3 max-w-2xl text-sm sm:text-base text-zinc-500">Watch the live product intro demonstrating local small-LLM execution, Desktop &amp; VS Code workflows, and hybrid GPU control.</p>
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
              <span class="block font-urbanist text-lg sm:text-2xl font-semibold tracking-tight text-white">Watch TuxNest Working Demo &amp; Intro</span>
              <span class="mt-1 block text-xs sm:text-sm text-zinc-400">Local Small-LLM Harness · Windows Desktop · VS Code · Encrypted SSH GPU</span>
            </div>
            <span class="hidden sm:inline-flex flex-wrap items-center justify-center gap-2 text-[11px] font-mono text-zinc-400">
              <span class="rounded border border-white/10 bg-white/5 px-2.5 py-1">Ask · Plan · Agent</span>
              <span class="rounded border border-white/10 bg-white/5 px-2.5 py-1">127.0.0.1 Ollama</span>
              <span class="rounded border border-white/10 bg-white/5 px-2.5 py-1">Click to Play</span>
            </span>
          </button>
        </div>
        <div class="flex flex-wrap items-center justify-between gap-3 border-t border-zinc-800 bg-zinc-950 px-5 py-3 text-xs text-zinc-300">
          <span>TuxNest Official Product Demo · Local Small-LLM &amp; Hybrid Compute Harness</span>
          <a href="{INTRO_VIDEO_URL}" target="_blank" rel="noopener noreferrer" class="font-medium text-white underline underline-offset-4 hover:text-indigo-300">Open on YouTube &#8599;</a>
        </div>
      </div>
    </div>
  </section>
</div>
"""


def build_interactive_showcase(site_key: str) -> str:
    """PrebuiltUI Featured Split Grid + Interactive Ask/Plan/Agent/SSH Workspace Switcher."""
    return """
<div class="px-auto">
  <section class="relative mx-auto max-w-7xl border-x border-b border-zinc-200 bg-white" aria-labelledby="tn-interactive-workflow">
    <div class="border-b border-zinc-200 px-4 py-12 text-center relative">
      <span class="pointer-events-none absolute -bottom-1.5 -left-1.5 z-20 size-2.5 rotate-45 border border-zinc-200 bg-white" aria-hidden="true"></span>
      <span class="pointer-events-none absolute -bottom-1.5 -right-1.5 z-20 size-2.5 rotate-45 border border-zinc-200 bg-white" aria-hidden="true"></span>
      <h2 id="tn-interactive-workflow" class="font-urbanist text-3xl sm:text-4xl font-semibold tracking-tight text-zinc-950">Interactive Harness Modes &amp; Compute Routing</h2>
      <p class="mx-auto mt-3 max-w-xl text-sm sm:text-base text-zinc-500">Switch between Ask, Plan, Agent, and Remote SSH GPU modes to inspect execution boundaries and verified outputs.</p>
    </div>

    <div class="grid grid-cols-1 lg:grid-cols-12 border-b border-zinc-200 bg-white" data-tn-tabs>
      <div class="lg:col-span-7 border-b lg:border-b-0 lg:border-r border-zinc-200 bg-white p-6 sm:p-8 flex flex-col justify-between">
        <div>
          <div class="inline-flex flex-wrap gap-1.5 rounded-lg border border-zinc-200 bg-zinc-50 p-1" role="tablist" aria-label="TuxNest workflow modes">
            <button type="button" role="tab" aria-selected="true" data-tn-tab="ask" class="rounded-md bg-zinc-900 px-3.5 py-1.5 text-xs font-medium text-white shadow-xs transition-colors">Ask</button>
            <button type="button" role="tab" aria-selected="false" data-tn-tab="plan" class="rounded-md bg-white px-3.5 py-1.5 text-xs font-medium text-zinc-600 hover:text-zinc-950 transition-colors">Plan</button>
            <button type="button" role="tab" aria-selected="false" data-tn-tab="agent" class="rounded-md bg-white px-3.5 py-1.5 text-xs font-medium text-zinc-600 hover:text-zinc-950 transition-colors">Agent</button>
            <button type="button" role="tab" aria-selected="false" data-tn-tab="ssh" class="rounded-md bg-white px-3.5 py-1.5 text-xs font-medium text-zinc-600 hover:text-zinc-950 transition-colors">Remote GPU · SSH</button>
          </div>

          <div data-tn-panel="ask" class="mt-6 space-y-4">
            <h3 class="text-xl font-medium text-zinc-950">Read-only local inspection for Small LLMs</h3>
            <p class="text-sm text-zinc-500 leading-relaxed">Query project files and technical documentation using local Ollama on loopback with zero external API calls.</p>
            <div class="rounded-lg border border-zinc-800 bg-zinc-950 p-4 font-mono text-xs leading-6 text-zinc-200">
              <div class="mb-2 text-[11px] text-zinc-400">endpoint: http://127.0.0.1:11434 · local-only</div>
              <div><span class="text-emerald-400">$</span> ollama list</div>
              <div class="text-zinc-400">qwen2.5-coder:7b &nbsp; 4.7 GB &nbsp; 100% GPU</div>
            </div>
          </div>

          <div data-tn-panel="plan" class="hidden mt-6 space-y-4">
            <h3 class="text-xl font-medium text-zinc-950">Structured diff-first planning</h3>
            <p class="text-sm text-zinc-500 leading-relaxed">Inspect proposed file targets and line-level edits before anything is written to disk. Preserves a clean rollback state.</p>
            <div class="rounded-lg border border-zinc-800 bg-zinc-950 p-4 font-mono text-xs leading-6 text-zinc-200">
              <div class="mb-2 text-[11px] text-zinc-400">mode: plan · human approval gate</div>
              <div>1. Inspect project configuration &amp; source targets</div>
              <div>2. Propose reviewable diff (+18 / -6 lines)</div>
              <div class="text-sky-300">&#8594; Awaiting explicit operator approval</div>
            </div>
          </div>

          <div data-tn-panel="agent" class="hidden mt-6 space-y-4">
            <h3 class="text-xl font-medium text-zinc-950">Inspect &#8594; Plan &#8594; Propose &#8594; Run &#8594; Verify</h3>
            <p class="text-sm text-zinc-500 leading-relaxed">Executes bounded tool calls and verifies actual exit codes and test suites rather than relying on unverified model claims.</p>
            <div class="rounded-lg border border-zinc-800 bg-zinc-950 p-4 font-mono text-xs leading-6 text-zinc-200">
              <div class="mb-2 text-[11px] text-zinc-400">mode: agent · verified execution</div>
              <div class="text-sky-300">[read] src/handler.ts (142 lines)</div>
              <div class="text-emerald-400">[test] exit code 0 · all checks passed</div>
            </div>
          </div>

          <div data-tn-panel="ssh" class="hidden mt-6 space-y-4">
            <h3 class="text-xl font-medium text-zinc-950">Encrypted remote GPU compute over SSH</h3>
            <p class="text-sm text-zinc-500 leading-relaxed">Keep source code and approvals on a thin laptop while forwarding model inference securely to an authorized GPU workstation.</p>
            <div class="rounded-lg border border-zinc-800 bg-zinc-950 p-4 font-mono text-xs leading-6 text-zinc-200">
              <div class="mb-2 text-[11px] text-zinc-400">transport: ssh tunnel · user-controlled</div>
              <div><span class="text-emerald-400">$</span> ssh -L 11435:127.0.0.1:11434 user@gpu-workstation</div>
              <div class="text-emerald-400">&#10003; Remote Ollama mapped locally</div>
            </div>
          </div>
        </div>
      </div>

      <div class="lg:col-span-5 divide-y divide-zinc-200 bg-white">
        <div class="p-6 hover:bg-[#F7F8F8] transition-colors">
          <span class="text-xs font-medium text-indigo-700">ZERO-CLOUD LOCAL HARNESS</span>
          <h3 class="mt-1 text-base font-medium text-zinc-950">Free On-Device Small LLMs</h3>
          <p class="mt-1 text-sm text-zinc-500">Zero mandatory cloud subscription. Run local Ollama models directly on loopback 127.0.0.1.</p>
        </div>
        <div class="p-6 hover:bg-[#F7F8F8] transition-colors">
          <span class="text-xs font-medium text-zinc-500">HYBRID COMPUTE · SSH</span>
          <h3 class="mt-1 text-base font-medium text-zinc-950">Authorized Workstation GPU</h3>
          <p class="mt-1 text-sm text-zinc-500">Connect laptops to desktop or enterprise GPU servers over encrypted SSH tunnels.</p>
        </div>
        <div class="p-6 hover:bg-[#F7F8F8] transition-colors">
          <span class="text-xs font-medium text-zinc-500">OPTIONAL · BYO KEY</span>
          <h3 class="mt-1 text-base font-medium text-zinc-950">Free-Tier &amp; Enterprise APIs</h3>
          <p class="mt-1 text-sm text-zinc-500">Bring your own OpenAI-compatible, vLLM, LM Studio, or llama.cpp endpoint with explicit consent.</p>
        </div>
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
    """Shared PrebuiltUI GPU capacity matrix, Desktop reasoning utilization, and Zero-Ops Startup SSH architecture."""
    badge = "TUXNEST DESKTOP · DEDICATED REASONING & FULL GPU UTILIZATION" if is_desktop_page else "TUXNEST SSH · ZERO-OPS CROSS-PLATFORM GPU ORCHESTRATION"
    heading = (
        "Complete GPU Utilization &amp; LLM Sizing Architecture"
        if is_desktop_page
        else "From Thin Laptops to Multi-Node Clusters — Matched by Capacity"
    )
    sub = (
        "Run dedicated local reasoning in TuxNest Desktop with 100% GPU/VRAM utilization, or scale effortlessly across owned and remote GPUs via TuxNest SSH on Linux, Windows, and macOS."
        if is_desktop_page
        else "Whether optimizing an everyday laptop, saturating dedicated high-VRAM GPU hardware, or launching at startup stage with zero GPU knowledge—TuxNest matches the right architecture to every hardware tier."
    )

    tracks = [
        (
            "01 · DEDICATED DESKTOP REASONING",
            "Complete GPU &amp; LLM Utilization",
            "Purpose-built desktop pipelines keep GPU tensor cores saturated on multi-step dedicated reasoning, repository indexing, and reviewed code synthesis without arbitrary cloud throttling.",
        ),
        (
            "02 · LAPTOP-FIRST OPTIMIZATION",
            "Optimized for Laptops (0.5B–14B)",
            "Working on a standard laptop? TuxNest ships bounded context loops and quantized Small-LLM profiles (2GB–12GB VRAM or 4GB–24GB system RAM) so laptops stay fast, cool, and 100% offline.",
        ),
        (
            "03 · OWNED HIGH-PERFORMANCE HARDWARE",
            "Capacity-Matched Architectures",
            "Already own a 24GB RTX card, dual 48GB GPUs, or an 8x 80GB node? TuxNest automatically aligns Ollama, vLLM, llama.cpp, or MoE multi-GPU layouts to your exact hardware capacity.",
        ),
        (
            "04 · STARTUP ZERO-KNOWLEDGE INTERFACE",
            "Linux · Windows · macOS · Slash AI Costs",
            "At startup stage with zero knowledge of GPUs, CUDA drivers, or SSH tunnels? TuxNest SSH provides one guided cross-platform UI on Linux, Windows, and macOS to cut recurring API costs completely.",
        ),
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

    cross_link_url = "https://tuxnestssh.pages.dev/" if is_desktop_page else "https://tuxnestdesktop.pages.dev/gpu-utilization/"
    cross_link_lbl = "Open TuxNest SSH Cross-Platform Orchestrator &#8599;" if is_desktop_page else "Explore TuxNest Desktop Dedicated Reasoning &#8599;"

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
        f'        <a href="{cross_link_url}" class="inline-flex items-center rounded-full border border-zinc-200 bg-white px-4 py-2 text-xs font-medium text-zinc-800 hover:border-zinc-400 hover:text-zinc-950 transition-colors">{cross_link_lbl}</a>\n'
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
        '        <div class="rounded-lg border border-zinc-200 bg-white p-4"><strong class="block text-zinc-950">Linux Native UI</strong><span class="text-zinc-500">Zero manual terminal flags on Ubuntu, Debian, Fedora &amp; Arch workstations.</span></div>\n'
        '        <div class="rounded-lg border border-zinc-200 bg-white p-4"><strong class="block text-zinc-950">Windows Native UI</strong><span class="text-zinc-500">Seamless bridge alongside TuxNest Desktop &amp; Microsoft Store workflows.</span></div>\n'
        '        <div class="rounded-lg border border-zinc-200 bg-white p-4"><strong class="block text-zinc-950">macOS Unified &amp; SSH UI</strong><span class="text-zinc-500">Drive Apple Silicon local memory or tunnel cleanly to remote GPU nodes.</span></div>\n'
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
    """Enterprise PrebuiltUI light multi-column footer (no GitHub/private links)."""
    logo_src = get_logo_src(site_key)
    names = {
        "tuxnest": ("tuxnest", "India’s First Hybrid-Compute Agentic AI Ecosystem. Local workspace. Remote compute. Human control."),
        "tuxnestdesktop": ("tuxnest desktop", "India’s First Local Agentic AI Harness for Small LLMs. Dedicated reasoning and full GPU utilization."),
        "tuxnestforvscode": ("tuxnest vscode", "India’s First Local Agentic Coding Harness for Small LLMs inside Visual Studio Code."),
        "tuxnestlinux": ("tuxnest linux", "India’s First Lightweight Agentic AI Harness for Linux. Built for local models and SSH GPUs."),
        "tuxnestssh": ("tuxnest ssh", "India’s First Zero-Ops Cross-Platform SSH GPU AI Orchestrator across Linux, Windows, and macOS."),
    }
    wordmark, desc = names[site_key]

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
            <span>0.5B–1.7T Models</span><span class="text-zinc-300">·</span><span>Linux · Win · Mac</span><span class="text-zinc-300">·</span><span>Zero-Ops SSH</span>
          </div>
        </div>
        <div class="text-left md:text-right">
          <span class="block text-xs font-semibold uppercase tracking-wider text-zinc-900">Official Distribution</span>
          <div class="mt-3 inline-flex flex-wrap items-center divide-x divide-zinc-200 text-sm text-zinc-600">
            <a href="{MS_STORE_URL}" class="pr-3 hover:text-zinc-950">Microsoft Store</a>
            <a href="{VSCODE_MARKETPLACE_URL}" class="px-3 hover:text-zinc-950">VS Code Marketplace</a>
            <a href="https://tuxnestssh.pages.dev/" class="px-3 hover:text-zinc-950">TuxNest SSH</a>
            <a href="{INTRO_VIDEO_URL}" class="pl-3 hover:text-zinc-950">Product Demo</a>
          </div>
        </div>
      </div>

      <div class="mt-12 grid grid-cols-2 gap-8 border-t border-zinc-200 pt-12 pb-12 sm:grid-cols-4 text-sm">
        <div class="space-y-2.5">
          <h3 class="text-sm font-medium text-zinc-950 mb-3">Product Suite</h3>
          <a href="https://tuxnest.pages.dev/" class="block text-zinc-500 hover:text-zinc-950">TuxNest Ecosystem</a>
          <a href="https://tuxnestdesktop.pages.dev/" class="block text-zinc-500 hover:text-zinc-950">TuxNest Desktop</a>
          <a href="https://tuxnestforvscode.pages.dev/" class="block text-zinc-500 hover:text-zinc-950">TuxNest for VS Code</a>
          <a href="https://tuxnestssh.pages.dev/" class="block text-zinc-500 hover:text-zinc-950">TuxNest SSH{new_badge_with_ticks("NEW")}</a>
          <a href="https://tuxnestlinux.pages.dev/" class="block text-zinc-500 hover:text-zinc-950">TuxNest Linux{new_badge_with_ticks("NEXT")}</a>
        </div>
        <div class="space-y-2.5">
          <h3 class="text-sm font-medium text-zinc-950 mb-3">Architecture &amp; GPU</h3>
          <a href="https://tuxnestdesktop.pages.dev/gpu-utilization/" class="block text-zinc-500 hover:text-zinc-950">Desktop GPU Utilization</a>
          <a href="https://tuxnestssh.pages.dev/gpu-sizing/" class="block text-zinc-500 hover:text-zinc-950">0.5B–1.7T Sizing Matrix</a>
          <a href="https://tuxnestssh.pages.dev/startups/" class="block text-zinc-500 hover:text-zinc-950">Startup Cost Reduction</a>
          <a href="https://tuxnestforvscode.pages.dev/docs/agent/" class="block text-zinc-500 hover:text-zinc-950">Ask · Plan · Agent</a>
        </div>
        <div class="space-y-2.5">
          <h3 class="text-sm font-medium text-zinc-950 mb-3">Documentation</h3>
          <a href="https://tuxnestforvscode.pages.dev/docs/getting-started/" class="block text-zinc-500 hover:text-zinc-950">Getting Started</a>
          <a href="https://tuxnestforvscode.pages.dev/documentation/" class="block text-zinc-500 hover:text-zinc-950">VS Code Docs</a>
          <a href="https://tuxnestdesktop.pages.dev/guides/" class="block text-zinc-500 hover:text-zinc-950">Desktop Guides</a>
          <a href="https://tuxnest.pages.dev/roadmap/" class="block text-zinc-500 hover:text-zinc-950">Product Roadmap</a>
        </div>
        <div class="space-y-2.5">
          <h3 class="text-sm font-medium text-zinc-950 mb-3">Trust &amp; Governance</h3>
          <a href="https://tuxnest.pages.dev/privacy/" class="block text-zinc-500 hover:text-zinc-950">Privacy &amp; Data Control</a>
          <a href="https://tuxnest.pages.dev/legal/" class="block text-zinc-500 hover:text-zinc-950">Licensing &amp; Legal</a>
          <a href="/llms.txt" class="block text-zinc-500 hover:text-zinc-950">AI Reference (llms.txt)</a>
          <a href="/sitemap.xml" class="block text-zinc-500 hover:text-zinc-950">XML Sitemap</a>
        </div>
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
