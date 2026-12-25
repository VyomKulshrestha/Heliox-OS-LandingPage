"""Validate canonical discovery metadata and published-release claims."""

from __future__ import annotations

import json
import re
from datetime import date, datetime, timedelta, timezone
from html import unescape
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit
from xml.etree import ElementTree as ET

try:
    import site_links
    from generate_answer_pages import VERSION as ANSWER_VERSION, validate as validate_answer_pages
except ModuleNotFoundError:  # imported as scripts.validate_site_metadata by the unit tests
    from scripts import site_links
    from scripts.generate_answer_pages import VERSION as ANSWER_VERSION, validate as validate_answer_pages

ROOT = Path(__file__).resolve().parents[1]


def latest_calendar_date(now: datetime | None = None) -> date:
    """Date-only sitemap values may originate anywhere, including UTC+14."""
    return (now or datetime.now(timezone.utc)).astimezone(
        timezone(timedelta(hours=14))
    ).date()


class PageMetadata(HTMLParser):
    def __init__(self) -> None:
        super().__init__()
        self.tags: list[tuple[str, dict]] = []

    def handle_starttag(self, tag, attrs) -> None:
        self.tags.append((tag, dict(attrs)))


def validate_current_answers(markup: str, markdown: str, evidence: dict, releases: dict) -> None:
    """Keep concise discovery answers tied to the published source snapshots."""
    graph = json.loads(re.search(
        r'<script type="application/ld\+json">(.*?)</script>', markup, re.S
    ).group(1))["@graph"]
    faq = next(item for item in graph if item["@type"] == "FAQPage")
    answers = {item["name"]: item["acceptedAnswer"]["text"] for item in faq["mainEntity"]}
    release = next(item for item in releases["releases"]
                   if item["version"] == releases["latest_published_version"])
    release_date = date.fromisoformat(release["date"]).strftime("%d %B %Y").lstrip("0")
    capture_date = date.fromisoformat(evidence["captured_on"]).strftime("%d %B %Y").lstrip("0")
    guarded = evidence["guarded_cpu_request"]
    steady = guarded["steady_state"]
    if guarded["total_model_generate_calls"] != 0:
        raise ValueError("Discovery answer cannot claim zero model calls for this evidence")
    expected = {
        "What is the latest published Heliox OS installer version?": (
            f"v{release['version']}", release_date, release["title"],
        ),
        "What measured guarded-task latency does Heliox OS publish?": (
            capture_date, f"{steady['median_ms']:.3f} ms median",
            f"{steady['p95_ms']:.3f} ms p95", f"{steady['p99_ms']:.3f} ms p99",
            f"{steady['iterations']} ready-daemon", guarded["environment"]["python"],
            "zero model calls", "not full-task", "not establish a performance improvement",
        ),
        "Does Heliox OS assistance co-adaptation have evidence of improvement for real people?": (
            "No.", "simulated tuning families only", "not proven improvement for real people",
            "cannot authorize or execute actions", "software assistance feature",
        ),
    }
    visible = unescape(re.sub(r"<[^>]+>", " ", re.sub(r"<script\b.*?</script>", "", markup, flags=re.S)))
    for question, facts in expected.items():
        answer = answers.get(question, "")
        if any(fact not in answer for fact in facts):
            raise ValueError(f"Current discovery answer has stale or missing evidence: {question}")
        if question not in visible or answer not in visible or answer not in markdown:
            raise ValueError(f"Discovery answer must match visible HTML and Markdown: {question}")
    if release["release_url"] not in markup or release["release_url"] not in markdown:
        raise ValueError("Current installer answer must link to the published release")


def main() -> None:
    html = (ROOT / "index.html").read_text(encoding="utf-8")
    evidence = json.loads((ROOT / "benchmarks.json").read_text(encoding="utf-8"))
    releases = json.loads((ROOT / "releases.json").read_text(encoding="utf-8"))
    steady = evidence["guarded_cpu_request"]["steady_state"]
    loop = evidence["event_loop_responsiveness"]
    risk = evidence["learned_risk_world_model"]
    evidence_name = f"software-benchmarks-{evidence['captured_on']}.json"
    evidence_date = datetime.fromisoformat(evidence["captured_on"]).strftime("%d %B %Y").lstrip("0")
    css = (ROOT / "style.css").read_text(encoding="utf-8")
    if (
        ".heliox-scroll-world.is-mounted .hworld-copy__actions a" not in css
        or ".heliox-scroll-world.is-mounted .hworld-footer a" not in css
        or "pointer-events: auto" not in css
    ):
        raise SystemExit("cinematic CTA and footer links must remain interactive")
    if '<link rel="canonical" href="https://www.helioxos.dev/"' not in html:
        raise SystemExit("canonical homepage link is missing")
    verification = re.search(
        r'<meta name="google-site-verification" content="([^"]+)"\s*/?>', html
    )
    if not verification or len(verification.group(1)) < 20:
        raise SystemExit("Google Search Console verification metadata is missing")
    match = re.search(
        r'<script type="application/ld\+json">\s*(\{.*?\})\s*</script>',
        html,
        re.DOTALL,
    )
    if not match:
        raise SystemExit("JSON-LD graph is missing")
    graph = json.loads(match.group(1))["@graph"]
    software = next(item for item in graph if item["@type"] == "SoftwareApplication")
    if software["softwareVersion"] != releases["latest_published_version"]:
        raise SystemExit("structured data must describe the latest published installer")
    if software["codeRepository"] != "https://github.com/VyomKulshrestha/Heliox-OS":
        raise SystemExit("canonical code repository drifted")
    if software.get("alternateName") != [
        "Heliox OS desktop agent",
        "Heliox desktop automation agent",
    ]:
        raise SystemExit("structured identity aliases are ambiguous or stale")
    if software.get("identifier") != software["codeRepository"]:
        raise SystemExit("structured identity does not use the canonical repository")
    if software.get("mainEntityOfPage") != (
        "https://www.helioxos.dev/what-is-heliox-os.html"
    ):
        raise SystemExit("structured identity page is not canonical")
    disambiguation = software.get("disambiguatingDescription", "")
    if (
        "helioxos.dev" not in disambiguation
        or "Heliox IDE" not in disambiguation
        or "helium-oxygen medical gas" not in disambiguation
    ):
        raise SystemExit("structured identity lacks the Heliox IDE boundary")
    # The cinematic homepage makes its legacy main inert. FAQ schema belongs on
    # the static identity page, whose questions remain accessible after rendering.
    if any(item["@type"] == "FAQPage" for item in graph):
        raise SystemExit("homepage must not advertise an inert FAQ as visible content")
    identity_html = (ROOT / "what-is-heliox-os.html").read_text(encoding="utf-8")
    identity_graph = json.loads(re.search(
        r'<script type="application/ld\+json">(.*?)</script>', identity_html, re.S
    ).group(1))["@graph"]
    identity_faq = next((item for item in identity_graph if item["@type"] == "FAQPage"), None)
    faq_questions = {
        item.get("name") for item in (identity_faq or {}).get("mainEntity", [])
    }
    required_identity_questions = {
        "Is Heliox OS the same product as Heliox IDE?",
        "Which operating systems does Heliox OS support?",
        "What are the most important current Heliox OS limitations?",
    }
    if not required_identity_questions.issubset(faq_questions):
        raise SystemExit("identity-page schema lacks identity, platform, or limits FAQ signals")
    visible_text = unescape(re.sub(r"<[^>]+>", " ", re.sub(r"<script\b.*?</script>", "", identity_html, flags=re.S)))
    for question in identity_faq["mainEntity"]:
        for value in (question["name"], question["acceptedAnswer"]["text"]):
            if value not in visible_text:
                raise SystemExit("identity-page FAQ schema must match visible page content")
    if "Download v0.9.0" in html or "Heliox-OS_0.9.0_" in html:
        raise SystemExit("website still advertises the superseded installer")
    if "cdn.tailwindcss.com" in html or "tailwind.config =" in html:
        raise SystemExit("homepage must use compiled CSS instead of the Tailwind runtime CDN")
    if 'fetchpriority="high"' not in html:
        raise SystemExit("above-fold cinematic poster must be prioritized")
    generated_css = ROOT / "assets" / "tailwind.generated.css"
    if 'href="assets/tailwind.generated.css?v=1"' not in html or not generated_css.exists():
        raise SystemExit("homepage compiled CSS asset is missing")
    if generated_css.stat().st_size < 20_000:
        raise SystemExit("compiled Tailwind CSS is unexpectedly incomplete")
    required_homepage_evidence = (
        'id="benchmarks"',
        f"Measured software evidence · {evidence_date}",
        f"{steady['median_ms']:.3f} ms",
        f"{steady['p95_ms']:.3f} ms p95",
        "59 / 59",
        f"{loop['heartbeat_ticks']} ticks",
        f"{loop['heartbeat_max_ms']:.3f} ms",
        f"{risk['training_samples'] / 1000:g}k / {risk['validation_samples'] / 1000:g}k",
        evidence_name,
        "14.708 s median",
        "zero destructive actions",
        "audible TTS",
        "not population-level language accuracy",
    )
    for claim in required_homepage_evidence:
        if claim not in html:
            raise SystemExit(f"homepage is missing direct benchmark evidence: {claim}")
    stale_pipeline_claims = (
        "continuous ReAct loop",
        "3D world-model via MediaPipe",
        "Post-execution verification confirms action success",
    )
    if any(claim in html for claim in stale_pipeline_claims):
        raise SystemExit("homepage restored a stale pipeline or verification claim")
    cinematic_copy = (ROOT / "scroll-world-init.js").read_text(encoding="utf-8")
    if "continuous ReAct loop" in cinematic_copy:
        raise SystemExit("cinematic copy restored the removed ReAct pipeline claim")
    benchmark_dataset = software.get("subjectOf", {})
    if benchmark_dataset.get("@type") != "Dataset":
        raise SystemExit("structured software metadata does not expose benchmark evidence")
    required_dataset_fields = {
        "@id",
        "name",
        "description",
        "url",
        "dateModified",
        "license",
        "creator",
        "measurementTechnique",
        "variableMeasured",
        "distribution",
    }
    if not required_dataset_fields.issubset(benchmark_dataset):
        missing = sorted(required_dataset_fields - set(benchmark_dataset))
        raise SystemExit(f"structured benchmark dataset is incomplete: {missing}")
    if benchmark_dataset["dateModified"] != evidence["captured_on"]:
        raise SystemExit("structured benchmark date differs from the evidence snapshot")
    if software["dateModified"] < benchmark_dataset["dateModified"]:
        raise SystemExit("structured software date is older than its benchmark evidence")
    raw_evidence_prefix = (
        "https://raw.githubusercontent.com/VyomKulshrestha/Heliox-OS/main/"
        "docs/evidence/"
    )
    distributions = benchmark_dataset["distribution"]
    if not distributions or not all(
        item.get("contentUrl", "").startswith(raw_evidence_prefix)
        for item in distributions
    ):
        raise SystemExit("structured benchmark downloads must resolve to raw JSON")

    expected_counters = {
        "162": "162",
        "30": "30+",
        "21": "21",
    }
    for target, visible_value in expected_counters.items():
        pattern = rf'data-target="{target}"(?:\s+data-suffix="\+")?[^>]*>{re.escape(visible_value)}<'
        if not re.search(pattern, html):
            raise SystemExit(
                f"counter {target} must expose its real value without requiring JavaScript"
            )
    capabilities = json.loads((ROOT / "capabilities.json").read_text(encoding="utf-8"))
    if capabilities["summary"]["action_types"] != 162:
        raise SystemExit("current-source capability catalog is stale")
    summary = capabilities["summary"]
    checked, effects = summary["independent_postcondition_verifiers"], summary["effect_actions"]
    unchecked = effects - checked - summary["declared_postcondition_verifiers"]
    if (
        "162 action types" not in html
        or f"{checked} of the {effects} actions that change something" not in html
        or f"{unchecked} rely on the executor result" not in html
    ):
        raise SystemExit("homepage does not state current release coverage and verification depth")
    overview = (ROOT / "index.html.md").read_text(encoding="utf-8")
    if "OpenRouter" not in overview or "DeepSeek" not in overview:
        raise SystemExit("agent-readable overview omits current model-provider support")
    if "capability explorer" not in overview or "capabilities.json" not in overview:
        raise SystemExit("agent-readable overview omits the capability explorer source")
    for identity_boundary in (
        "Heliox IDE",
        "helium-oxygen medical gas",
        "what-is-heliox-os.md",
    ):
        if identity_boundary not in overview:
            raise SystemExit(f"agent-readable overview omits identity boundary: {identity_boundary}")
    identity_html = (ROOT / "what-is-heliox-os.html").read_text(encoding="utf-8")
    identity_markdown = (ROOT / "what-is-heliox-os.md").read_text(encoding="utf-8")
    validate_current_answers(identity_html, identity_markdown, evidence, releases)
    if (
        '<link rel="canonical" href="https://www.helioxos.dev/what-is-heliox-os.html">'
        not in identity_html
        or 'href="https://www.helioxos.dev/what-is-heliox-os.md"' not in identity_html
    ):
        raise SystemExit("Heliox OS identity page lacks canonical HTML/Markdown signals")
    identity_match = re.search(
        r'<script type="application/ld\+json">\s*(\{.*?\})\s*</script>',
        identity_html,
        re.DOTALL,
    )
    if not identity_match:
        raise SystemExit("Heliox OS identity page lacks JSON-LD")
    identity_graph = json.loads(identity_match.group(1))["@graph"]
    identity_software = next(
        item for item in identity_graph if item["@type"] == "SoftwareApplication"
    )
    if (
        identity_software.get("codeRepository") != software["codeRepository"]
        or "Heliox IDE" not in identity_software.get("disambiguatingDescription", "")
    ):
        raise SystemExit("identity-page schema drifted from the canonical Heliox OS entity")
    faq_markdown = (ROOT / "faq.md").read_text(encoding="utf-8")
    llms = (ROOT / "llms.txt").read_text(encoding="utf-8")
    for source_name, source in (
        ("identity Markdown", identity_markdown),
        ("FAQ", faq_markdown),
        ("LLM index", llms),
    ):
        for boundary in ("Heliox IDE", "Windows", "macOS", "Linux", "provider"):
            if boundary not in source:
                raise SystemExit(f"{source_name} omits identity boundary: {boundary}")
    if re.search(r'class="[^"]*count-up[^"]*"[^>]*>0\+?<', html):
        raise SystemExit("crawler-visible counters must not render as zero")
    if "<!-- 10 Specialist Agents -->" in html:
        raise SystemExit("stale specialist count remains in homepage source")
    if 'href="proof.html"' not in html:
        raise SystemExit("homepage does not expose the human-readable evidence center")
    if 'href="/developers"' not in html or "Developers / API" not in html:
        raise SystemExit("homepage does not expose the Heliox OS developer portal")
    if 'href="/contact"' not in html:
        raise SystemExit("homepage does not expose the Heliox OS contact page")
    olud_page = "https://olud.ai/project/vyomkulshrestha-heliox-os.html"
    olud_badge = "https://olud.ai/badge.php?tool=vyomkulshrestha-heliox-os"
    if olud_page not in html or olud_badge not in html:
        raise SystemExit("homepage does not expose the verified olud.ai listing badge")
    olud_fallback_contract = (
        'aria-label="View the Heliox OS listing on olud.ai"',
        'alt="Heliox OS on olud.ai"',
        'onload="this.hidden=false; this.nextElementSibling.hidden=true;"',
        'onerror="this.hidden=true;"',
        '<span class="olud-badge-fallback">OLUD listing &middot; badge unavailable</span>',
    )
    if not all(fragment in html for fragment in olud_fallback_contract):
        raise SystemExit("homepage olud.ai badge lacks its accessible local fallback")
    styles = (ROOT / "style.css").read_text(encoding="utf-8")
    if ".olud-badge-fallback:not([hidden])" not in styles:
        raise SystemExit("homepage olud.ai badge fallback styling is missing")

    scroll_init = (ROOT / "scroll-world-init.js").read_text(encoding="utf-8")
    if "href: 'what-is-heliox-os.html'" not in scroll_init or 'href="what-is-heliox-os.html"' not in html:
        raise SystemExit("identity page must be linked in both static and cinematic content")
    scroll_bootstrap = (ROOT / "scroll-world-bootstrap.js").read_text(encoding="utf-8")
    if "document.addEventListener('DOMContentLoaded'" in scroll_init:
        raise SystemExit("cinematic hydration must not replace the server-rendered LCP on load")
    for event_name in ("wheel", "touchstart", "pointerdown", "keydown"):
        if f"'{event_name}'" not in scroll_init:
            raise SystemExit(f"cinematic hydration omits visitor intent event: {event_name}")
        if f"'{event_name}'" not in scroll_bootstrap:
            raise SystemExit(f"cinematic loader omits visitor intent event: {event_name}")
    if 'src="scroll-world.js' in html or 'src="scroll-world-init.js' in html:
        raise SystemExit("cinematic implementation scripts must not block first paint")
    if not re.search(r'src="scroll-world-bootstrap\.js(?:\?v=\d+)?"', html):
        raise SystemExit("intent-driven cinematic loader is missing")
    if "heliox-storm-agents" in html or "awakening-scene" in html:
        raise SystemExit("retired storm-sequence artwork remains in the homepage")
    if "Material+Symbols+Outlined:FILL@0..1" not in html or "icon_names=" not in html:
        raise SystemExit("Material Symbols must be restricted to the icons in use")
    if not re.search(
        r'<script defer src="scroll-world-bootstrap\.js(?:\?v=\d+)?"></script>',
        html,
    ):
        raise SystemExit("cinematic bootstrap must not block HTML parsing")
    comparison_pages = (
        "heliox-vs-windows-copilot.html",
        "heliox-vs-open-interpreter.html",
        "heliox-vs-traditional-automation.html",
    )
    if 'id="comparisons"' not in html or 'href="#comparisons"' not in html:
        raise SystemExit("homepage comparison pages are not directly navigable")
    for comparison in comparison_pages:
        if f'href="{comparison}"' not in html:
            raise SystemExit(f"homepage does not link comparison page: {comparison}")

    developer_html = (ROOT / "developers.html").read_text(encoding="utf-8")
    developer_markdown = (ROOT / "developers.md").read_text(encoding="utf-8")
    required_developer_contracts = (
        "Heliox OS Developer Portal | Read-Only API, OpenAPI and MCP",
        '<link rel="canonical" href="https://www.helioxos.dev/developers">',
        'href="https://www.helioxos.dev/developers.md"',
        'href="https://www.helioxos.dev/openapi.json"',
        "GET /api/v1/status",
        "application/problem+json",
        "120 requests per 60 seconds",
        "2025-11-25",
        "https://pypi.org/project/pilot-daemon/",
        "There is no npm package",
        "#subdirectory=daemon",
    )
    for contract in required_developer_contracts:
        if contract not in developer_html:
            raise SystemExit(f"developer portal is missing contract: {contract}")
    if len(developer_markdown) < 2_500:
        raise SystemExit("agent-readable developer portal is unexpectedly shallow")

    contact_html = (ROOT / "contact.html").read_text(encoding="utf-8")
    contact_markdown = (ROOT / "contact.md").read_text(encoding="utf-8")
    for contract in (
        "Contact Heliox OS | Support, Security and Project Channels",
        '<link rel="canonical" href="https://www.helioxos.dev/contact">',
        "private GitHub security advisory form",
        "vyomkulshrestha2004@gmail.com",
        "Canonical Heliox OS repository",
    ):
        if contract not in contact_html:
            raise SystemExit(f"contact trust page is missing contract: {contract}")
    if len(contact_markdown) < 1_200:
        raise SystemExit("agent-readable contact page must contain at least 500 characters")

    proof_html = (ROOT / "proof.html").read_text(encoding="utf-8")
    required_proof_claims = (
        '<link rel="canonical" href="https://www.helioxos.dev/proof.html">',
        f'<time datetime="{evidence["captured_on"]}">',
        f"{checked} independent post-condition verifiers",
        "production certificate remains pending",
        "recorded/synthetic EEG research",
        "59/59 regression cases",
        "25,200 training and 5,400 temporal-validation samples",
        "software-benchmarks-2026-10-18.json",
        "local-tts-isolation-2026-08-27.json",
        "subscription-planning-codex-2026-08-16.json",
        "3/3 fixed planning cases",
    )
    for claim in required_proof_claims:
        if claim not in proof_html:
            raise SystemExit(f"evidence center is missing required claim: {claim}")
    if "162 declared actions" not in proof_html or f"{unchecked} rely on the executor result" not in proof_html:
        raise SystemExit("human evidence center has stale current-source action evidence")

    proof_markdown = (ROOT / "proof.md").read_text(encoding="utf-8")
    required_markdown_claims = (
        f"{steady['median_ms']:.3f}",
        f"{steady['p95_ms']:.3f}",
        "59/59",
        f"{loop['heartbeat_ticks']} ticks",
        f"{loop['heartbeat_max_ms']:.3f}",
        f"{risk['training_samples']:,}",
        "5,400",
        evidence_name,
        "Human microphone accuracy is not a release gate",
        "audible quality, device output, and universal latency require separate validation",
        "zero Torch/CUDA modules retained by the parent",
        "No consented, person-disjoint physical benchmark corpus",
        "No live headset/human validation has established control accuracy",
    )
    for claim in required_markdown_claims:
        if claim not in proof_markdown:
            raise SystemExit(f"agent-readable proof is missing required claim: {claim}")

    releases = json.loads((ROOT / "releases.json").read_text(encoding="utf-8"))
    if releases["latest_published_version"] != software["softwareVersion"]:
        raise SystemExit("structured data and release feed disagree")

    stale = validate_answer_pages()
    if stale:
        raise SystemExit("; ".join(stale))
    if ANSWER_VERSION != releases["latest_published_version"]:
        raise SystemExit("answer pages describe a different release")

    sitemap = ET.parse(ROOT / "sitemap.xml")
    namespace = {"s": "http://www.sitemaps.org/schemas/sitemap/0.9"}
    entries = sitemap.findall("s:url", namespace)
    urls = [node.findtext("s:loc", namespaces=namespace) for node in entries]
    if len(urls) != len(set(urls)) or "https://www.helioxos.dev/" not in urls:
        raise SystemExit("sitemap contains duplicates or lacks the canonical homepage")
    last_modified = {
        node.findtext("s:loc", namespaces=namespace): node.findtext(
            "s:lastmod", namespaces=namespace
        )
        for node in entries
    }
    linked = set(site_links.paths())
    for url in urls:
        if urlsplit(url).path not in linked:
            raise SystemExit(f"sitemap page is missing from the footer list: {url}")
    for page in sorted(ROOT.glob("*.html")):
        if page.read_text(encoding="utf-8").count(site_links.render()) != 1:
            raise SystemExit(f"footer page list is missing or stale: {page.name} (run scripts/site_links.py)")
    titles = set()
    for url, modified in last_modified.items():
        parsed = urlsplit(url)
        if parsed.scheme != "https" or parsed.netloc != "www.helioxos.dev" or parsed.query or parsed.fragment:
            raise SystemExit(f"sitemap URL is not canonical: {url}")
        if not modified or date.fromisoformat(modified) > latest_calendar_date():
            raise SystemExit(f"sitemap lastmod is invalid: {url}")
        name = parsed.path.lstrip("/") or "index.html"
        if not Path(name).suffix:
            name += ".html"
        page = ROOT / name
        if not page.is_file():
            raise SystemExit(f"sitemap URL has no source file: {url}")
        if page.suffix != ".html":
            continue
        markup = page.read_text(encoding="utf-8")
        metadata = PageMetadata()
        metadata.feed(markup)
        canonicals = [attrs.get("href") for tag, attrs in metadata.tags if tag == "link" and attrs.get("rel") == "canonical"]
        descriptions = [attrs.get("content", "") for tag, attrs in metadata.tags if tag == "meta" and attrs.get("name") == "description"]
        robots = [attrs.get("content", "") for tag, attrs in metadata.tags if tag == "meta" and attrs.get("name") == "robots"]
        title = re.findall(r"<title>(.*?)</title>", markup, re.S | re.I)
        if canonicals != [url] or len(descriptions) != 1 or not descriptions[0].strip():
            raise SystemExit(f"canonical or description metadata is missing/duplicated: {url}")
        if len(title) != 1 or not title[0].strip() or title[0] in titles or not any(tag == "h1" for tag, _ in metadata.tags):
            raise SystemExit(f"page needs a unique title and a visible h1: {url}")
        # Bing Webmaster Tools flags titles over 60 characters, snippets outside
        # its range, and pages with more than one h1.
        if not 50 <= len(unescape(title[0]).strip()) <= 60:
            raise SystemExit(f"search title must be 50-60 characters: {url}")
        if not 120 <= len(descriptions[0]) <= 158:
            raise SystemExit(f"meta description must be 120-158 characters: {url}")
        if sum(tag == "h1" for tag, _ in metadata.tags) != 1:
            raise SystemExit(f"page must have exactly one h1: {url}")
        if any("noindex" in value.lower() for value in robots):
            raise SystemExit(f"sitemap includes a noindex page: {url}")
        for tag in ("og:title", "og:description", "og:url", "og:image", "og:image:alt"):
            if sum(attrs.get("property") == tag for _, attrs in metadata.tags) != 1:
                raise SystemExit(f"page needs exactly one {tag}: {url}")
        if not any(attrs.get("name") == "twitter:card" for _, attrs in metadata.tags):
            raise SystemExit(f"page has no Twitter card: {url}")
        if "cdn.tailwindcss.com" in markup:
            raise SystemExit(f"page loads the Tailwind development script: {url}")
        titles.add(title[0])
        for block in re.findall(r'<script type="application/ld\+json">(.*?)</script>', markup, re.S):
            json.loads(block)
    for url in ("https://www.helioxos.dev/", "https://www.helioxos.dev/proof.html"):
        if (last_modified.get(url) or "") < evidence["captured_on"]:
            raise SystemExit(f"evidence page lastmod is older than the benchmark date: {url}")
    print(f"Validated canonical metadata, release truth, and {len(urls)} sitemap URLs.")


if __name__ == "__main__":
    main()
