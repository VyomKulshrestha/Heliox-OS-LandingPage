"""One list of site pages for the footer of every HTML page, and the social-sharing tags of the templates.

Generated pages call render(). Hand-written pages hold the block between two markers; run this file to refresh them.
validate_site_metadata.py checks that every page carries the current block and that it links every sitemap page.
"""

from __future__ import annotations

import html
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
START = "<!-- site-links:start -->"
END = "<!-- site-links:end -->"

GROUPS = [
    ("Start here", [
        ("/", "Home"),
        ("/what-is-heliox-os.html", "What Heliox OS is"),
        ("/download.html", "Download"),
        ("/release-0-18.html", "What is new in 0.18"),
        ("/release-0-17.html", "Release 0.17"),
        ("/faq.html", "Questions and answers"),
        ("/cost.html", "Cost"),
        ("/changelog.md", "Changelog"),
    ]),
    ("What you can do", [
        ("/voice-control.html", "Voice control"),
        ("/accessibility-hands-free.html", "Hands-free control"),
        ("/gesture-gaze-control.html", "Gestures and gaze"),
        ("/browser-app-control.html", "Browser and apps"),
        ("/autonomous-workflows.html", "Background jobs"),
        ("/live-companion.html", "Live companion"),
        ("/local-ai-assistant.html", "Local AI assistant"),
        ("/plugin-marketplace.html", "Plugins"),
        ("/mcp-server-control-computer.html", "MCP server"),
        ("/subscription-models.html", "Use an AI subscription"),
        ("/neural-research.html", "EEG research"),
    ]),
    ("Compare", [
        ("/open-source-computer-use-agents.html", "Open-source computer use agents"),
        ("/heliox-vs-openclaw.html", "Heliox OS vs OpenClaw"),
        ("/claude-cowork-alternative.html", "Claude Cowork alternative"),
        ("/heliox-vs-windows-copilot.html", "Heliox OS vs Copilot on Windows"),
        ("/heliox-vs-open-interpreter.html", "Heliox OS vs Open Interpreter"),
        ("/heliox-vs-traditional-automation.html", "Heliox OS vs scripts and RPA"),
    ]),
    ("Safety and evidence", [
        ("/ai-agent-approval-and-undo.html", "Approval and undo"),
        ("/whitepaper.html", "Is it safe?"),
        ("/proof.html", "Evidence and benchmarks"),
        ("/privacy.html", "Privacy"),
        ("/choose-which-apps-ai-can-read.html", "Which apps it may read"),
        ("/developers", "Developers and API"),
        ("/contact", "Contact"),
    ]),
]

MANUAL_PAGES = ("index.html", "privacy.html", "whitepaper.html", "proof.html", "developers.html", "contact.html")


def paths() -> list[str]:
    return [path for _, links in GROUPS for path, _ in links]


SITE = "https://www.helioxos.dev"
SHARE_IMAGE = "/assets/v0.17/approval-card.webp"
SHARE_ALT = "Heliox OS approval card with two steps, one marked Can undo and one marked Can't undo, beside Deny and Approve buttons"


def social_tags(title: str, description: str, url: str, image: str = SHARE_IMAGE, alt: str = SHARE_ALT) -> str:
    """Open Graph and Twitter card tags, and the release feed, for the head of a page."""
    rows = [("og:title", title), ("og:description", description), ("og:type", "article"), ("og:url", url),
            ("og:site_name", "Heliox OS"), ("og:image", SITE + image), ("og:image:alt", alt)]
    tags = [f'<meta property="{name}" content="{html.escape(value, quote=True)}">' for name, value in rows]
    tags.append('<meta name="twitter:card" content="summary_large_image">')
    tags.append(f'<link rel="alternate" type="application/rss+xml" href="{SITE}/releases.xml" title="Heliox OS releases">')
    return "\n  ".join(tags)


def render() -> str:
    groups = "".join(
        f"<div><strong>{title}</strong><ul>"
        + "".join(f'<li><a href="{path}">{label}</a></li>' for path, label in links)
        + "</ul></div>"
        for title, links in GROUPS
    )
    return f'{START}<nav class="site-links" aria-label="All pages">{groups}</nav>{END}'


def refresh(markup: str) -> str:
    """Replace the block of a hand-written page; a page without one gets it at the start of its last footer."""
    if START in markup:
        return re.sub(re.escape(START) + ".*?" + re.escape(END), lambda _: render(), markup, flags=re.S)
    position = markup.rindex("<footer")
    position = markup.index(">", position) + 1
    return markup[:position] + render() + markup[position:]


def main() -> None:
    for name in MANUAL_PAGES:
        path = ROOT / name
        path.write_text(refresh(path.read_text(encoding="utf-8")), encoding="utf-8", newline="\n")
    print(f"Refreshed the page list on {len(MANUAL_PAGES)} hand-written pages.")


if __name__ == "__main__":
    main()
