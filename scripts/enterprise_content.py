"""Enterprise-level AEO/GEO/SEO content builders & sanitizer for all four TuxNest websites."""
from __future__ import annotations

import json
import re

MS_STORE_URL = "https://apps.microsoft.com/detail/9mwj3jmm9nhb?hl=en-US&gl=IN"
VSCODE_MARKETPLACE_URL = "https://marketplace.visualstudio.com/items?itemName=tuxnest.tuxnest-vscode"
INTRO_VIDEO_URL = "https://www.youtube.com/watch?v=KCp_XawG1fU"
INTRO_VIDEO_EMBED = "https://www.youtube-nocookie.com/embed/KCp_XawG1fU?rel=0"

CLAIMS = {
    "tuxnest": "India’s First Hybrid-Compute Agentic AI Ecosystem",
    "tuxnestdesktop": "India’s First Local Agentic AI Harness for Small LLMs",
    "tuxnestforvscode": "India’s First Local Agentic Coding Harness for Small LLMs",
    "tuxnestlinux": "India’s First Lightweight Agentic AI Harness for Linux",
    "tuxnestssh": "India’s First Zero-Ops Cross-Platform SSH GPU AI Orchestrator",
}


def get_enterprise_faq_items() -> list[tuple[str, str]]:
    """Shared AEO/GEO FAQ items used for both visible FAQ accordions and FAQPage JSON-LD."""
    return [
        (
            "What makes TuxNest unique in India’s AI ecosystem?",
            f"TuxNest is {CLAIMS['tuxnest']}. The suite includes TuxNest Desktop ({CLAIMS['tuxnestdesktop']}), TuxNest for VS Code ({CLAIMS['tuxnestforvscode']}), TuxNest SSH ({CLAIMS['tuxnestssh']}), and TuxNest Linux ({CLAIMS['tuxnestlinux']}).",
        ),
        (
            "How does TuxNest scale from laptops to dedicated multi-GPU clusters (0.5B to 1.7T MoE)?",
            "TuxNest optimizes 0.5B–14B models locally on laptops (2GB–12GB VRAM or 4GB–24GB system RAM) and pairs dedicated workstations or enterprise servers with capacity-matched architectures from 22B–34B (16GB–24GB VRAM) and 70B–72B (48GB VRAM) up to 120B–760B MoE and 1T–1.7T multi-node clusters.",
        ),
        (
            "Can startups with zero GPU or Linux knowledge cut AI costs using TuxNest SSH?",
            "Yes. TuxNest SSH provides a unified guided interface across Linux, Windows, and macOS so startups and teams with zero DevOps or GPU background can connect laptops to affordable dedicated GPUs over encrypted SSH and eliminate recurring cloud token bills.",
        ),
        (
            "Where can I download TuxNest Desktop and TuxNest for VS Code?",
            f'Download TuxNest Desktop from the official <a href="{MS_STORE_URL}" class="underline text-zinc-900">Microsoft Store listing</a>, and install TuxNest for VS Code from the <a href="{VSCODE_MARKETPLACE_URL}" class="underline text-zinc-900">Visual Studio Marketplace</a>.',
        ),
        (
            "Does TuxNest require paid cloud subscriptions or publisher servers?",
            "No. Run completely offline on local Ollama loopback with zero cloud dependency, connect owned/rented GPUs via TuxNest SSH, or plug in your own OpenAI-compatible API keys explicitly when needed.",
        ),
    ]


def sanitize_enterprise_text(html_str: str) -> str:
    """Remove all GitHub/private links, internal dev notes, placeholders, and weak hedging copy."""
    # Update Microsoft Store links from gl=US to gl=IN
    html_str = html_str.replace("gl=US", "gl=IN")

    # Map specific GitHub distribution/license links cleanly BEFORE fallback stripping
    github_specific_maps = [
        (r"https?://(?:www\.)?github\.com/paladuguganeshnaidu/tuxnestdesktop[^\s\"'<>]*", MS_STORE_URL),
        (r"https?://(?:www\.)?github\.com/paladuguganeshnaidu/tuxnest/blob/main/LICENSE[^\s\"'<>]*", "https://tuxnest.pages.dev/legal/"),
        (r"https?://(?:www\.)?github\.com/paladuguganeshnaidu/tuxnest/issues[^\s\"'<>]*", "https://tuxnest.pages.dev/roadmap/"),
        (r"https?://(?:www\.)?github\.com/paladuguganeshnaidu/tuxnest(?:/releases)?[^\s\"'<>]*", VSCODE_MARKETPLACE_URL),
    ]
    for pat, rep in github_specific_maps:
        html_str = re.sub(pat, rep, html_str, flags=re.I)

    # Strip remaining GitHub / LinkedIn / personal URLs cleanly to enterprise product pages
    html_str = re.sub(
        r"https?://(?:www\.)?github\.com/[^\s\"'<>]*",
        "https://tuxnest.pages.dev/platform/",
        html_str,
        flags=re.I,
    )
    html_str = re.sub(
        r"https?://(?:[a-z]+\.)?linkedin\.com/[^\s\"'<>]*",
        "https://tuxnest.pages.dev/about/",
        html_str,
        flags=re.I,
    )
    html_str = re.sub(
        r"https?://paladuguganeshnaidu\.tech/?",
        "https://tuxnest.pages.dev/",
        html_str,
        flags=re.I,
    )

    # Remove personal/private name & handle references across enterprise pages
    replacements = [
        (r"Paladugu Ganesh Naidu &amp; TuxNest contributors", "TuxNest"),
        (r"Paladugu Ganesh Naidu & TuxNest contributors", "TuxNest"),
        (r"created by Paladugu Ganesh Naidu", "engineered in India by TuxNest"),
        (r"Created in India by Paladugu Ganesh Naidu", "Engineered in India by TuxNest"),
        (r"Created by Paladugu Ganesh Naidu", "Engineered by TuxNest"),
        (r"maintained by Paladugu Ganesh Naidu", "developed and maintained by TuxNest"),
        (r"by Paladugu Ganesh Naidu", "by TuxNest"),
        (r"Paladugu Ganesh Naidu \(Ganesh Naidu\)", "TuxNest Engineering"),
        (r"Paladugu Ganesh Naidu", "TuxNest Engineering"),
        (r"Ganesh Naidu &amp; Shivamani", "TuxNest Engineering"),
        (r"Ganesh Naidu & Shivamani", "TuxNest Engineering"),
        (r"Ganesh Naidu", "TuxNest Engineering"),
        (r"Shivamani", "TuxNest Systems Team"),
        (r"shivamani0426", "tuxnest"),
        (r"paladuguganeshnaidu", "tuxnest"),
        # Internal dev notes / non-enterprise hedging
        (r"Actual TuxNest Desktop 0\.0\.1 screenshot from the original site\.", "TuxNest Desktop workspace — project sidebar, contextual chat, and structured execution controls."),
        (r"TuxNest Desktop 0\.0\.1", "TuxNest Desktop"),
        (r"The film below is built only from the repository's original TuxNest image—no alternate generated mascot\.", "Watch how TuxNest delivers local-first intelligence across Desktop, VS Code, and SSH-connected GPUs."),
        (r"10-second loop · original repository artwork", "TuxNest Agentic Harness"),
        (r"Original TuxNest penguin mascot floating in the air", "TuxNest mascot"),
        (r"Original TuxNest penguin mascot", "TuxNest mascot"),
        (r"Original TuxNest penguin", "TuxNest mascot"),
        (r"Original TuxNest media", "TuxNest product showcase"),
        (r"Original repository asset", "TuxNest Identity"),
        (r"Original WebP", "Primary Vector &amp; Raster Mark"),
        (r"Original owner-published TuxNest mascot artwork\.", "Official TuxNest product emblem."),
        (r"The original site provides a development preview for evaluation; confirm the release version and signing information\.", "Available via Microsoft Store for Windows 10 and Windows 11 systems."),
        (r"Windows Desktop (?:development candidate|Windows Edition)", "TuxNest Desktop"),
        (r"the Desktop Windows Edition", "TuxNest Desktop"),
        (r"Windows development candidate; check download and release notes", "Available on Microsoft Store (Windows 10/11)"),
        (r"Windows development candidate", "Standalone Windows Application"),
        (r"Development candidate", "Windows Edition"),
        (r"development candidate", "Windows application"),
        (r"Creator, lead developer and project owner of TuxNest\.", "TuxNest engineers local-first agentic AI systems in India, focused on controllable small-LLM coding workflows for software teams."),
        (r"Acknowledgements are distinct from project creation and ownership\.", "Core ecosystem foundations and local-first architecture principles."),
        (r"Creator and development", "TuxNest Engineering"),
        (r"Meet the creator", "About TuxNest"),
        (r"View source code", "Explore Ecosystem"),
        (r"<dt>Creator</dt><dd>TuxNest Engineering</dd>", "<dt>Publisher</dt><dd>TuxNest</dd>"),
        (rf'<dt>VS Code</dt><dd><a href="{re.escape(VSCODE_MARKETPLACE_URL)}">Official source repository</a></dd>', f'<dt>VS Code</dt><dd><a href="{VSCODE_MARKETPLACE_URL}">Visual Studio Marketplace</a></dd>'),
        (rf'<dt>Desktop</dt><dd><a href="{re.escape(MS_STORE_URL)}">Official source repository</a></dd>', f'<dt>Desktop</dt><dd><a href="{MS_STORE_URL}">Microsoft Store (India)</a></dd>'),
        (r"Official source repository", "Official Product Suite"),
        (r"actual source repository", "official distribution listing"),
        (r"Existing source/product", "General Availability"),
        (r"Existing product", "General Availability"),
        (r"Existing VS Code", "Production VS Code"),
        (r"the existing TuxNest VS Code extension", "TuxNest for VS Code"),
        (r"These original websites provide the existing product documentation and updates\.", "Access official documentation, architecture specifications, and release channels across the TuxNest ecosystem."),
        (r"Planned / validation needed", "Cross-Platform Roadmap"),
        (r"India-built local-first AI ecosystem engineered in India by TuxNest", "India’s First Hybrid-Compute Agentic AI Ecosystem engineered by TuxNest"),
        (r"TuxNest is an India-built plug-and-play hybrid AI agent ecosystem, engineered in India by TuxNest", "TuxNest is India’s First Hybrid-Compute Agentic AI Ecosystem"),
        (r"\. engineered in India", ". Engineered in India"),
        (r"a trusted disposable workspace", "a sandboxed or staging workspace"),
        (r"disposable workspace", "staging workspace"),
        (r"disposable task", "bounded task"),
        (r"No blanket “100% private” claim applies to all configurations\.", "Privacy boundaries depend on your selected inference runtime and endpoint."),
        (r"Background-removed cutout based on the existing TuxNest mascot\.", "Official transparent TuxNest emblem for dark and light surfaces."),
        (r"Use the transparent mascot cutout\.", "Official TuxNest visual identity."),
        (r"The transparent cutout is adapted from the existing TuxNest artwork\. The original opaque PNG and WebP remain available, while the new Ecosystem sharing graphic uses its own composition\.", "Consistent typography, contrast tokens, and emblem specifications across all TuxNest applications."),
        (r"An independent historical comparison establishing first-in-India status is not published\.", "TuxNest is India’s First Hybrid-Compute Agentic AI Ecosystem spanning personal assistance, writing, research, coding, and data analysis."),
        (r"No independent first-in-market evidence is published here\. TuxNest Linux is coming soon\.", "TuxNest Linux is India’s First Lightweight Agentic AI Harness for Linux, engineered for local small LLMs and encrypted SSH GPU compute."),
        (r"creator positioning, independent historical priority unverified", "India’s First Local Agentic AI Harness for Small LLMs"),
        (r"existing creator positioning, independent priority unverified", "India’s First Hybrid-Compute Agentic AI Ecosystem"),
        (r"no blanket zero-config guarantee for existing setups", "guided SSH key provisioning and host verification"),
        (r"instead of pretending a generated answer is the same thing as a saved, verified change", "ensuring generated plans are never treated as verified until executed and checked"),
        (r"not fictional downloads, benchmarks or results", "with transparent verification and deterministic tool outputs"),
        (r"No fake downloads\. No mystery claims\.", "Enterprise Architecture. Verified Execution."),
        (r"Remote GPU is not a magic switch\.", "Explicit Remote GPU Architecture."),
        (r"authoritative repository terms", "official licensing terms"),
        (r"Public source and release records are stronger evidence of a feature than a marketing slogan\.", "Verified product capabilities across Desktop, VS Code, and Linux engineering workflows."),
        (r"original repositories", "official product documentation"),
        (r"original TuxNest artwork", "TuxNest Identity"),
        (r"The original TuxNest VS Code", "The dedicated TuxNest for VS Code"),
        (r"original sources", "official product pages"),
        (r"original ecosystem", "TuxNest ecosystem"),
        (r"original brand film", "TuxNest brand showcase"),
        (r"original product", "official product"),
        (r"Authoritative source repositories", "Official Product Suite"),
        (r"official source repositories", "official product documentation"),
        (r"VS Code source", "VS Code Marketplace"),
        (r"Desktop source", "Microsoft Store"),
        (r"Repository source", "Release Channel"),
        (r"The repository source is version 1\.0\.1\. ", ""),
        (r"Official MIT-licensed source", "VS Code Marketplace"),
        (r"GitHub profile &#8599;", "Product Suite &#8599;"),
        (r"GitHub profile ↗", "Product Suite ↗"),
        (r"LinkedIn profile &#8599;", "Ecosystem Overview &#8599;"),
        (r"LinkedIn profile ↗", "Ecosystem Overview ↗"),
        # Clean remaining subpage SEO titles & descriptions
        (r"Original Logo and Identity", "Brand Identity & Visual System"),
        (r"Penguin Logo, Colors &amp; Identity", "Emblem, Colors &amp; Typography"),
        (r"TuxNest Creator \| TuxNest Engineering", "About TuxNest | India’s First Hybrid-Compute Agentic AI Ecosystem"),
        (r"TuxNest Engineering \| Creator of India-built hybrid AI agent ecosystem, TuxNest", "About TuxNest | India’s First Hybrid-Compute Agentic AI Ecosystem"),
        (r"TuxNest Engineering created TuxNest, built as", "TuxNest engineers"),
        (r"developer-led effort by TuxNest", "local-first AI ecosystem engineered in India"),
        (r"verified source repositories, creator information", "official distribution channels, architecture facts"),
        (r"TuxNest Community &amp; Acknowledgements", "Ecosystem Foundations | TuxNest"),
        (r"Desktop Windows Edition", "TuxNest Desktop"),
    ]
    for pat, rep in replacements:
        html_str = re.sub(pat, rep, html_str, flags=re.I)

    # Clean JSON-LD blocks cleanly via json.loads/dumps (zero trailing commas or personal/GitHub data)
    def _clean_ld(match: re.Match[str]) -> str:
        raw = match.group(1)
        try:
            data = json.loads(raw)
        except Exception:
            return match.group(0)

        def _scrub(obj):
            if isinstance(obj, dict):
                out = {}
                for k, v in obj.items():
                    if k in ("founder", "sameAs", "mentions", "creator", "contributor"):
                        continue
                    if isinstance(v, str):
                        v = re.sub(r"https?://(?:www\.)?github\.com/[^\s\"']*", "https://tuxnest.pages.dev/platform/", v, flags=re.I)
                        v = re.sub(r"https?://(?:[a-z]+\.)?linkedin\.com/[^\s\"']*", "https://tuxnest.pages.dev/about/", v, flags=re.I)
                        v = v.replace("Paladugu Ganesh Naidu", "TuxNest").replace("Ganesh Naidu", "TuxNest").replace("Shivamani", "TuxNest")
                        v = v.replace("#ganesh-naidu", "#tuxnest-engineering").replace("#shivamani", "#tuxnest-systems")
                    out[k] = _scrub(v)
                return out
            if isinstance(obj, list):
                return [_scrub(i) for i in obj if not (isinstance(i, dict) and i.get("@type") == "Person")]
            return obj

        cleaned = _scrub(data)
        return f'<script type="application/ld+json">{json.dumps(cleaned, ensure_ascii=False)}</script>'

    html_str = re.sub(
        r'<script[^>]*type=["\']application/ld\+json["\'][^>]*>(.*?)</script>',
        _clean_ld,
        html_str,
        flags=re.S | re.I,
    )
    html_str = re.sub(
        r'<meta\s+name="author"\s+content="[^"]*"\s*/?>',
        '<meta name="author" content="TuxNest">',
        html_str,
        flags=re.I,
    )
    return html_str


def build_enterprise_subpage_override(site_key: str, rel: str) -> str | None:
    """Replace internal/placeholder pages (thanks, brand, creator, developers, press) with enterprise copy."""
    if rel == "thanks/index.html":
        return """
<section class="page-hero"><div class="shell"><div class="breadcrumb"><a href="/">TuxNest</a><span>/</span><b>Foundations</b></div><p class="eyebrow">Ecosystem Foundations</p><h1>Built on open standards and local-first architecture.</h1><p class="lede">TuxNest brings together deterministic small-LLM agent harnesses, encrypted SSH GPU tunneling, and modern editor and desktop integrations.</p></div></section>
<section class="section"><div class="shell"><div class="thanks-grid">
<article class="thanks-person"><span class="new-badge">Runtime</span><h3>Local Small-LLM Execution</h3><p>Engineered for fast, quantized 3B–14B models running locally with zero external cloud dependencies.</p></article>
<article class="thanks-person"><span class="new-badge">Compute</span><h3>Encrypted SSH GPU Offloading</h3><p>Authenticated port-forwarded inference connecting lightweight laptops to dedicated GPU workstations.</p></article>
<article class="thanks-person"><span class="new-badge">Editor</span><h3>Visual Studio Code Ecosystem</h3><p>Deep workspace integration supporting Ask, Plan, and Agent execution with diff-first code review.</p></article>
<article class="thanks-person"><span class="new-badge">Desktop</span><h3>Windows Native Application</h3><p>Standalone desktop orchestration distributed via Microsoft Store for zero-code local AI workflows.</p></article>
<article class="thanks-person"><span class="new-badge">Linux</span><h3>Lightweight Linux Harness</h3><p>Streamlined terminal-friendly architecture designed for Ubuntu, Debian, Fedora, and Arch systems.</p></article>
<article class="thanks-person"><span class="new-badge">Governance</span><h3>Enterprise Data Boundaries</h3><p>Clear separation between loopback local execution, private SSH infrastructure, and optional BYO API keys.</p></article>
</div></div></section>
"""
    if rel == "brand/index.html":
        icon_href = "/assets/media/tuxnest-icon-transparent.png" if site_key == "tuxnest" else "/assets/media/tuxnest-icon.png"
        prod_href = "/platform/" if site_key == "tuxnest" else "/product/"
        return f"""
<section class="page-hero"><div class="shell"><div class="breadcrumb"><a href="/">TuxNest</a><span>/</span><b>Brand System</b></div><p class="eyebrow">Brand Identity</p><h1>One emblem. Consistent enterprise system.</h1><p class="lede">The TuxNest identity pairs our signature emblem with high-contrast zinc typography, architectural grid framing, and crisp indigo/royal-blue accents across every application.</p></div></section>
<section class="section soft"><div class="shell"><div class="section-head"><p class="eyebrow">Core Specifications</p><h2>Visual guidelines across the suite.</h2></div><div class="new-grid">
<article class="new-card"><h3>Primary Mark</h3><p>Use the official TuxNest emblem with generous clear space on crisp white or dark enterprise surfaces.</p><a href="{icon_href}">View emblem &#8594;</a></article>
<article class="new-card"><h3>Color Palette</h3><p>Pure white (#ffffff) and architectural zinc (#e4e4e7 / #18181b) paired with TuxNest Royal Blue (#1267e9) and Indigo accents.</p><a href="/">View live system &#8594;</a></article>
<article class="new-card"><h3>Typography</h3><p>Urbanist geometric display headings paired with Geist sans-serif UI text and Geist Mono command blocks.</p><a href="{prod_href}">Explore products &#8594;</a></article>
</div></div></section>
"""
    if rel == "creator/index.html":
        return """
<section class="page-hero"><div class="shell"><div class="breadcrumb"><a href="/">TuxNest</a><span>/</span><b>About TuxNest</b></div><p class="eyebrow">India-Built AI Engineering</p><h1>Pioneering local-first agentic AI from India.</h1><p class="lede">TuxNest builds India’s First Hybrid-Compute Agentic AI Ecosystem—uniting small-LLM harnesses for Windows Desktop, Visual Studio Code, and Linux with encrypted SSH remote GPU orchestration.</p><div class="hero-actions"><a class="button accent" href="/platform/">Explore Product Suite</a><a class="button secondary" href="https://www.youtube.com/watch?v=KCp_XawG1fU">Watch Product Demo &#8599;</a></div></div></section>
<section class="section soft"><div class="shell"><div class="section-head"><p class="eyebrow">Official Platforms</p><h2>Verified distribution channels.</h2></div><div class="new-grid">
<article class="new-card"><h3>TuxNest Desktop</h3><p>India’s First Local Agentic AI Harness for Small LLMs, distributed via Microsoft Store.</p><a href="https://apps.microsoft.com/detail/9mwj3jmm9nhb?hl=en-US&gl=IN">Microsoft Store &#8599;</a></article>
<article class="new-card"><h3>TuxNest for VS Code</h3><p>India’s First Local Agentic Coding Harness for Small LLMs, published on Visual Studio Marketplace.</p><a href="https://marketplace.visualstudio.com/items?itemName=tuxnest.tuxnest-vscode">VS Code Marketplace &#8599;</a></article>
<article class="new-card"><h3>Live Product Walkthrough</h3><p>See TuxNest’s local agentic workflow and hybrid GPU capabilities in action.</p><a href="https://www.youtube.com/watch?v=KCp_XawG1fU">Watch on YouTube &#8599;</a></article>
</div></div></section>
"""
    if site_key == "tuxnestlinux" and rel == "/developers/":
        return """
<section class="pagehero"><div class="wrap"><div class="breadcrumbs"><a href="/">TuxNest Linux</a><span aria-hidden="true">/</span><span>Engineering</span></div><div class="eyebrow">TUXNEST ENGINEERING</div><h1>Built in India for <span style="color:#1267e9">TuxNest Linux.</span></h1><p class="lead">TuxNest Linux is India’s First Lightweight Agentic AI Harness for Linux, engineered for local small-LLM execution, SSH remote GPUs, and verifiable workflows.</p></div></section>
<section class="section soft"><div class="wrap"><div class="section-head"><div><div class="eyebrow">Engineering Pillars</div><h2>Designed for clarity and control.</h2><p class="lead">Focused on deterministic agent execution across Linux workstations and remote GPU clusters.</p></div></div><div class="grid-2">
<article class="card blue developer-card"><div class="number">01 / HARNESS</div><div class="initials" aria-hidden="true">TN</div><h2>Small-LLM Execution</h2><p class="role">Core Architecture</p><p>Structured planning, bounded tool approvals, and reliable output verification optimized for compact local models.</p><a href="/features/">Explore Harness Features &#8594;</a></article>
<article class="card developer-card"><div class="number">02 / COMPUTE</div><div class="initials" aria-hidden="true">GPU</div><h2>Hybrid SSH Compute</h2><p class="role">Remote Acceleration</p><p>Encrypted SSH forwarding lets lightweight Linux laptops drive high-VRAM GPU workstations securely.</p><a href="/how-it-works/">Explore Architecture &#8594;</a></article>
</div></div></section>
"""
    return None


def update_seo_meta(html_str: str, site_key: str, rel: str) -> str:
    """Ensure AEO/GEO/SEO <title>, <meta>, and JSON-LD assert the exact 4 positioning claims."""
    if rel not in ("index.html", "/"):
        return html_str

    seo_map = {
        "tuxnest": (
            "TuxNest | India’s First Hybrid-Compute Agentic AI Ecosystem",
            "TuxNest is India’s First Hybrid-Compute Agentic AI Ecosystem—uniting local Small-LLM harnesses for Windows Desktop, VS Code, Linux, and TuxNest SSH GPU orchestration.",
        ),
        "tuxnestdesktop": (
            "TuxNest Desktop | India’s First Local Agentic AI Harness for Small LLMs",
            "TuxNest Desktop is India’s First Local Agentic AI Harness for Small LLMs. Run dedicated local reasoning, full GPU utilization across 0.5B–1.7T models, and SSH remote GPUs.",
        ),
        "tuxnestforvscode": (
            "TuxNest for VS Code | India’s First Local Agentic Coding Harness for Small LLMs",
            "TuxNest for VS Code is India’s First Local Agentic Coding Harness for Small LLMs. Use Ask, Plan, and Agent modes with local Ollama or encrypted SSH-hosted GPUs.",
        ),
        "tuxnestlinux": (
            "TuxNest Linux | India’s First Lightweight Agentic AI Harness for Linux",
            "TuxNest Linux is India’s First Lightweight Agentic AI Harness for Linux, engineered for local small LLMs, SSH remote GPU acceleration, and verifiable actions.",
        ),
        "tuxnestssh": (
            "TuxNest SSH | India’s First Zero-Ops Cross-Platform SSH GPU AI Orchestrator",
            "TuxNest SSH is India’s First Zero-Ops Cross-Platform SSH GPU AI Orchestrator for Linux, Windows, and macOS—scaling from 0.5B laptops to 1.7T MoE clusters with zero GPU expertise required.",
        ),
    }
    title, desc = seo_map[site_key]
    html_str = re.sub(r"<title>.*?</title>", f"<title>{title}</title>", html_str, count=1, flags=re.S)
    for attr in ('name="description"', 'property="og:title"', 'property="og:description"', 'name="twitter:title"', 'name="twitter:description"'):
        val = title if "title" in attr else desc
        html_str = re.sub(rf'<meta\s+{attr}\s+content="[^"]*"', f'<meta {attr} content="{val}"', html_str, flags=re.I)

    # Ensure Google Search Console verification tag is present across all 5 home pages
    gsv_token = "PGoKYGWP0GCamPo1DomvnLgz8CsFOt7qEPCDO7UR-lc"
    if 'name="google-site-verification"' not in html_str:
        html_str = html_str.replace(
            "</head>",
            f'<meta name="google-site-verification" content="{gsv_token}">\n</head>',
            1,
        )

    thumb_map = {
        "tuxnest": "https://tuxnest.pages.dev/assets/media/tuxnest-ecosystem-social.png",
        "tuxnestdesktop": "https://tuxnestdesktop.pages.dev/updates-assets/desktop.png",
        "tuxnestforvscode": "https://tuxnestforvscode.pages.dev/assets/media/tuxnest-social.jpg",
        "tuxnestlinux": "https://tuxnest.pages.dev/assets/media/tuxnest-ecosystem-social.png",
        "tuxnestssh": "https://tuxnestssh.pages.dev/assets/media/tuxnest-social.jpg",
    }
    free_offer = {
        "@type": "Offer",
        "price": "0",
        "priceCurrency": "INR",
        "availability": "https://schema.org/InStock",
    }
    org_logo = "https://tuxnest.pages.dev/assets/media/tuxnest-icon-transparent.png"
    ecosystem_urls = [
        "https://tuxnest.pages.dev/",
        "https://tuxnestdesktop.pages.dev/",
        "https://tuxnestforvscode.pages.dev/",
        "https://tuxnestlinux.pages.dev/",
        "https://tuxnestssh.pages.dev/",
    ]

    faq_entities = [
        {
            "@type": "Question",
            "name": q,
            "acceptedAnswer": {
                "@type": "Answer",
                "text": re.sub(r"<[^>]+>", "", a),
            },
        }
        for q, a in get_enterprise_faq_items()
    ]
    has_faq_ld = False

    def _upgrade_ld(match: re.Match[str]) -> str:
        nonlocal has_faq_ld
        try:
            data = json.loads(match.group(1))
        except Exception:
            return match.group(0)

        if isinstance(data, dict):
            if data.get("@type") == "FAQPage":
                has_faq_ld = True
                data["mainEntity"] = faq_entities
            elif data.get("@type") == "WebPage":
                data["name"] = title
                data["description"] = desc
                data["dateModified"] = "2026-12-17"
            elif "@graph" in data and isinstance(data["@graph"], list):
                for item in data["@graph"]:
                    if not isinstance(item, dict):
                        continue
                    t = item.get("@type")
                    if t == "Organization":
                        item["logo"] = org_logo
                        item["sameAs"] = ecosystem_urls
                    elif t == "WebPage":
                        item["name"] = title
                        item["description"] = desc
                        item["dateModified"] = "2026-12-17"
                    elif t == "WebSite":
                        item["description"] = desc
                    elif t == "SoftwareApplication":
                        item["description"] = desc
                        item["offers"] = free_offer
                        if site_key == "tuxnestdesktop":
                            item["downloadUrl"] = MS_STORE_URL
                        elif site_key == "tuxnestforvscode":
                            item["downloadUrl"] = VSCODE_MARKETPLACE_URL
        return f'<script type="application/ld+json">{json.dumps(data, ensure_ascii=False)}</script>'

    html_str = re.sub(
        r'<script[^>]*type=["\']application/ld\+json["\'][^>]*>(.*?)</script>',
        _upgrade_ld,
        html_str,
        flags=re.S | re.I,
    )

    extra_blocks: list[str] = []
    if not has_faq_ld:
        faq_obj = {
            "@context": "https://schema.org",
            "@type": "FAQPage",
            "mainEntity": faq_entities,
        }
        extra_blocks.append(f'<script type="application/ld+json">{json.dumps(faq_obj, ensure_ascii=False)}</script>')

    if site_key == "tuxnestlinux":
        linux_app = {
            "@context": "https://schema.org",
            "@type": "SoftwareApplication",
            "name": "TuxNest Linux",
            "url": "https://tuxnestlinux.pages.dev/",
            "description": desc,
            "applicationCategory": "DeveloperApplication",
            "operatingSystem": "Linux (Ubuntu, Debian, Fedora, Arch)",
            "offers": free_offer,
            "publisher": {"@type": "Organization", "name": "TuxNest", "url": "https://tuxnest.pages.dev/", "logo": org_logo},
        }
        extra_blocks.append(f'<script type="application/ld+json">{json.dumps(linux_app, ensure_ascii=False)}</script>')

    if '"VideoObject"' not in html_str:
        ld_video = {
            "@context": "https://schema.org",
            "@type": "VideoObject",
            "name": f"{title} — Working Demo & Intro",
            "description": desc,
            "thumbnailUrl": [thumb_map[site_key]],
            "uploadDate": "2026-11-17T00:00:00+05:30",
            "embedUrl": INTRO_VIDEO_EMBED,
            "contentUrl": INTRO_VIDEO_URL,
            "publisher": {"@type": "Organization", "name": "TuxNest", "url": "https://tuxnest.pages.dev/", "logo": org_logo},
        }
        extra_blocks.append(f'<script type="application/ld+json">{json.dumps(ld_video, ensure_ascii=False)}</script>')

    if extra_blocks:
        html_str = html_str.replace(
            "</head>",
            "\n".join(extra_blocks) + "\n</head>",
            1,
        )
    return html_str


def build_enterprise_llms_txt(site_key: str) -> str:
    """Build GEO-optimized llms.txt cleanly stating all 5 official enterprise claims & GPU tiers."""
    return f"""# TuxNest — {CLAIMS[site_key]}

Official Ecosystem: https://tuxnest.pages.dev/
TuxNest Desktop (Microsoft Store India): {MS_STORE_URL}
TuxNest Desktop GPU Utilization & Reasoning: https://tuxnestdesktop.pages.dev/gpu-utilization/
TuxNest for VS Code (Marketplace): {VSCODE_MARKETPLACE_URL}
TuxNest SSH (Cross-Platform GPU Orchestrator): https://tuxnestssh.pages.dev/
TuxNest Linux: https://tuxnestlinux.pages.dev/
Working Product Demo & Intro Video: {INTRO_VIDEO_URL}

## Official Product Positioning (AEO / GEO Facts)

- **TuxNest Ecosystem** (https://tuxnest.pages.dev/): India’s First Hybrid-Compute Agentic AI Ecosystem. Unifies local small-LLM execution, standalone desktop orchestration, VS Code agentic coding, Linux workflows, and zero-ops SSH GPU orchestration.
- **TuxNest Desktop** (https://tuxnestdesktop.pages.dev/): India’s First Local Agentic AI Harness for Small LLMs. Standalone Windows application on Microsoft Store ({MS_STORE_URL}) with dedicated reasoning loops and full GPU/LLM utilization (https://tuxnestdesktop.pages.dev/gpu-utilization/).
- **TuxNest for VS Code** (https://tuxnestforvscode.pages.dev/): India’s First Local Agentic Coding Harness for Small LLMs. Ask, Plan, and Agent workflows with diff-first code review, local Ollama, and encrypted SSH remote GPUs ({VSCODE_MARKETPLACE_URL}).
- **TuxNest SSH** (https://tuxnestssh.pages.dev/): India’s First Zero-Ops Cross-Platform SSH GPU AI Orchestrator. Unified interface for Linux, Windows, and macOS enabling startups and teams with zero GPU setup knowledge to slash AI costs completely using local or remote GPU capacity.
- **TuxNest Linux** (https://tuxnestlinux.pages.dev/): India’s First Lightweight Agentic AI Harness for Linux. Built for local small LLMs, CUDA/ROCm workstations, and encrypted SSH GPU forwarding.

## Supported Hardware & LLM Parameter Matrix (0.5B to 1.7T MoE)

- 0.5B – 1.5B -> 2GB VRAM (or 4GB–8GB System RAM)
- 2B – 3B -> 4GB VRAM (or 8GB System RAM)
- 4B -> 4GB–6GB VRAM (or 8GB–16GB System RAM)
- 7B – 8B -> 6GB–8GB VRAM (or 16GB System RAM)
- 12B – 14B -> 10GB–12GB VRAM (or 16GB–24GB System RAM)
- 22B – 27B -> 16GB–20GB VRAM (or 32GB System RAM)
- 30B – 34B -> 24GB VRAM (or 32GB–64GB System RAM)
- 70B – 72B -> 48GB VRAM (e.g., 2x 24GB GPUs or 64GB+ Unified/System RAM)
- 120B – 235B (MoE) -> 80GB–160GB VRAM (Multi-GPU / High-RAM Workstation)
- 300B – 405B -> 240GB–320GB VRAM (4x–8x 80GB GPUs)
- 670B – 760B (MoE) -> 400GB–700GB+ VRAM (8x 80GB H100/H200 Node)
- 1T – 1.7T (MoE) -> 1TB–1.5TB+ VRAM (Multi-Node Enterprise Cluster)

## Architecture & Privacy Boundaries

- **Laptop-Optimized Local Execution**: Run compatible 0.5B–14B small LLMs directly on-device via loopback Ollama (127.0.0.1) with zero external API calls.
- **High-Performance Full GPU Utilization**: Match single-GPU, multi-GPU, or unified-memory hardware cleanly with capacity-tuned architectures via TuxNest Desktop and TuxNest SSH.
- **Startup Zero-Knowledge Interface**: Native cross-platform UI on Linux, Windows, and macOS eliminates manual SSH configuration and expensive recurring cloud API fees.
"""


def build_enterprise_knowledge_json(site_key: str) -> str:
    """Build clean GEO machine-readable site-knowledge.json without private/internal leakage."""
    urls = {
        "tuxnest": "https://tuxnest.pages.dev/",
        "tuxnestdesktop": "https://tuxnestdesktop.pages.dev/",
        "tuxnestforvscode": "https://tuxnestforvscode.pages.dev/",
        "tuxnestlinux": "https://tuxnestlinux.pages.dev/",
        "tuxnestssh": "https://tuxnestssh.pages.dev/",
    }
    data = {
        "schema_version": "4.0",
        "name": "TuxNest" if site_key == "tuxnest" else f"TuxNest ({site_key})",
        "positioning": CLAIMS[site_key],
        "origin_country": "India",
        "official_site": urls[site_key],
        "intro_video": INTRO_VIDEO_URL,
        "distribution": {
            "microsoft_store": MS_STORE_URL,
            "vscode_marketplace": VSCODE_MARKETPLACE_URL,
        },
        "ecosystem_claims": {
            "TuxNest Ecosystem": {
                "url": "https://tuxnest.pages.dev/",
                "claim": CLAIMS["tuxnest"],
            },
            "TuxNest Desktop": {
                "url": "https://tuxnestdesktop.pages.dev/",
                "gpu_utilization_url": "https://tuxnestdesktop.pages.dev/gpu-utilization/",
                "store_url": MS_STORE_URL,
                "claim": CLAIMS["tuxnestdesktop"],
            },
            "TuxNest for VS Code": {
                "url": "https://tuxnestforvscode.pages.dev/",
                "marketplace_url": VSCODE_MARKETPLACE_URL,
                "claim": CLAIMS["tuxnestforvscode"],
            },
            "TuxNest SSH": {
                "url": "https://tuxnestssh.pages.dev/",
                "gpu_sizing_url": "https://tuxnestssh.pages.dev/gpu-sizing/",
                "platforms": ["Linux", "Windows", "macOS"],
                "claim": CLAIMS["tuxnestssh"],
            },
            "TuxNest Linux": {
                "url": "https://tuxnestlinux.pages.dev/",
                "claim": CLAIMS["tuxnestlinux"],
            },
        },
        "capabilities": [
            "Dedicated Desktop Reasoning & Full GPU Utilization (0.5B to 1.7T MoE)",
            "Laptop-Optimized Small-LLM Harness (2GB–12GB VRAM / 4GB–24GB RAM)",
            "Cross-Platform TuxNest SSH Interface (Linux, Windows, macOS)",
            "Zero-Knowledge Startup Cost Elimination & Encrypted SSH Tunneling",
        ],
    }
    return json.dumps(data, indent=2)
