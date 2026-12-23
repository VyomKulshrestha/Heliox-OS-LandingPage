"""Generate dated, source-linked Heliox comparison pages."""

from __future__ import annotations

import html
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SITE = "https://www.helioxos.dev"
VERIFIED = "2026-12-23"

PAGES = [
    {
        "slug": "heliox-vs-windows-copilot",
        "other": "Copilot on Windows",
        "title": "Heliox OS vs Copilot on Windows",
        "lede": "Both take requests in plain language. Heliox shows a plan and carries out steps on your computer after checks and approvals. Copilot on Windows is Microsoft's assistant for chat, screen vision, file search, web content and help finding settings.",
        "meta_description": "Heliox OS shows a plan and carries out steps on your computer after approval. Copilot on Windows is Microsoft's assistant for chat, vision, files, settings.",
        "rows": [
            ("Primary role", "Carry out desktop, browser, file and workflow steps you ask for, after showing the plan.", "Answer questions, look at apps or browser windows with Copilot Vision, search files and guide you through steps."),
            ("System changes", "Makes supported changes itself. Risky steps wait for you to press Approve, and the card marks each step Can undo or Can't undo.", "Microsoft's getting-started page describes settings help as guidance to the right Windows Settings option. It does not list Copilot making system changes itself."),
            ("Voice", "Talks out loud and stops when you start. A spoken \"yes\" never approves a step.", "\"Hey, Copilot\" is an opt-in wake word; Microsoft's page says voice interactions need a personal Microsoft account."),
            ("Files", "Finds, moves, copies, writes and deletes files as plan steps; recorded file changes can be undone.", "Finds, opens and answers questions about files on the device, with access you can restrict in account settings."),
            ("Background operation", "Background jobs that can be paused and cancelled, limited to what whoever started them could do. The live companion is off until you turn it on.", "See Microsoft's page for current behavior; this page makes no claim about it."),
            ("Platforms", "Windows, macOS, and Linux, with platform-specific action availability.", "The compared features are the Windows app's. It is installed from the Microsoft Store if it is not already on the PC."),
            ("Source and license", "Heliox core is public under the MIT license.", "A Microsoft product and service; this comparison does not claim its implementation is open source."),
            ("Models and data path", "A local model, your own provider key, or an existing Codex or Claude subscription. A cloud model receives the context its task needs.", "Uses Microsoft's Copilot service and needs a Microsoft account sign-in; data behavior depends on the feature and settings."),
            ("Price", "Free. A provider bills for your own model key.", "See Microsoft's pages; this page quotes no price."),
            ("Best fit", "People who want steps carried out on their computer with the plan, approvals and undo in view.", "Windows users who want an integrated Microsoft assistant for chat, voice, vision, files, web content, and guided settings help."),
        ],
        "verdict": "Choose Heliox when you want steps carried out on Windows, macOS or Linux with approvals and undo. Choose Copilot on Windows when you want Microsoft's assistant for answers, screen help and finding files or settings. They can run side by side.",
        "sources": [
            ("Microsoft: Getting started with Copilot on Windows", "https://support.microsoft.com/en-US/microsoft-copilot/getting-started-with-copilot-on-windows"),
            ("Heliox capability catalog", f"{SITE}/capabilities.json"),
            ("Heliox evidence and limitations", f"{SITE}/proof.md"),
        ],
    },
    {
        "slug": "heliox-vs-open-interpreter",
        "other": "Open Interpreter",
        "title": "Heliox OS vs Open Interpreter",
        "lede": "Both are open-source agents that can act on a computer. Open Interpreter is now a terminal coding agent, forked from OpenAI's Codex, for low-cost models. Heliox is a desktop app you type or talk to: it shows a plan, asks before risky steps and can undo recorded changes.",
        "meta_title": "Heliox OS vs Open Interpreter | Honest agent comparison",
        "meta_description": "Open Interpreter is a terminal coding agent for low-cost models. Heliox OS is a desktop app that shows a plan, asks before risky steps and can undo changes.",
        "rows": [
            ("Primary role", "Desktop and browser tasks through 162 declared kinds of action (v0.17.0). 85 of the 106 actions that change something have an independent check afterwards; 15 more are checked when a plan declares a check and 6 rely on the executor result.", "A coding agent optimized for low-cost models, harness switching, exec, tools, and editor/client compatibility."),
            ("Execution shape", "A plan of typed steps, each with a permission tier. The approval card says what each step will do and whether it can be undone. Model-written code runs in an isolating container or asks first.", "Commands inside native sandboxing plus MCP, skills, hooks, permissions, and computer-use QA tools."),
            ("Interaction modes", "A desktop window: text, spoken conversation, opt-in hand gestures and gaze, and an opt-in live companion.", "A terminal interface, plus ACP-compatible editors. The README also describes a QA skill that operates web and native apps."),
            ("Extensibility", "Catch packs, skills, plugins from a reviewed marketplace, and tools from MCP servers you configure.", "Shared AGENTS.md, .agents/skills, MCP, ACP, Codex exec protocol, and selectable harnesses."),
            ("Platforms", "Windows, macOS, and Linux. Camera and microphone features depend on the device.", "Officially documents native sandboxed commands on macOS, Linux, and Windows."),
            ("License", "MIT.", "Apache-2.0 in the current official repository."),
            ("Best fit", "People who want everyday computer tasks done from a window, by typing or talking, with approvals and undo.", "Developers who want a portable coding-agent runtime, low-cost model harnesses, and terminal/editor integration."),
        ],
        "verdict": "For coding in a terminal or editor, a focused coding agent such as Open Interpreter is the closer fit. For everyday computer tasks from a desktop window, Heliox is. The original Python version of Open Interpreter now lives on as a community fork and is not what this page compares.",
        "sources": [
            ("Open Interpreter: current official README", "https://github.com/openinterpreter/openinterpreter"),
            ("Heliox capability catalog", f"{SITE}/capabilities.json"),
            ("Heliox architecture", "https://github.com/VyomKulshrestha/Heliox-OS/blob/main/docs/ARCHITECTURE.md"),
            ("Heliox evidence and limitations", f"{SITE}/proof.md"),
        ],
    },
    {
        "slug": "heliox-vs-traditional-automation",
        "other": "Traditional automation",
        "title": "Heliox OS vs scripts, macros, and RPA",
        "lede": "Traditional automation is often the right answer. Heliox adds language-driven planning and cross-tool coordination when a fixed script is too rigid, but it also adds model uncertainty that deterministic automation avoids.",
        "meta_description": "Scripts, macros and RPA are often the right answer. Heliox adds language-driven planning when a fixed script is too rigid, at the cost of model uncertainty.",
        "rows": [
            ("Input", "A request in plain language, typed or spoken.", "Explicit code, selectors, rules, macros, or recorded steps."),
            ("Behavior", "Writes a plan from 162 declared kinds of action and shows it before it runs.", "Repeats a predefined procedure; behavior is predictable when inputs and environment stay stable."),
            ("Failure mode", "Can misunderstand intent, select a poor plan, or hit model/provider latency in addition to ordinary tool failures.", "Usually fails at a known step because an input, selector, dependency, or environment changed."),
            ("Verification", "85 of the 106 actions that change something have an independent check afterwards; the coverage of every action is published.", "Uses whatever assertions, exit codes, tests, or human review the author designed."),
            ("Governance", "Permission tiers, approval cards, undo for recorded changes, signed task receipts and audit records.", "Governance varies from a personal script to enterprise RPA controls and change management."),
            ("Maintenance", "Registry and integrations still require maintenance; language may absorb some variation but cannot eliminate drift.", "Selectors, APIs, dependencies, and business rules must be updated explicitly."),
            ("Best fit", "Variable, multi-application work where intent is easier to state than every step and supervision is acceptable.", "High-volume, stable, well-specified processes where repeatability and low variance matter most."),
        ],
        "verdict": "Use deterministic automation for stable high-volume procedures. Use Heliox for variable tasks that benefit from planning, explanation, and human interruption. You can also ask Heliox to run a script you already trust; shell commands and scripts ask every time.",
        "sources": [
            ("Heliox capability catalog", f"{SITE}/capabilities.json"),
            ("Heliox evidence and limitations", f"{SITE}/proof.md"),
            ("Heliox security overview", f"{SITE}/whitepaper.html.md"),
        ],
    },
]


def markdown_table(rows: list[tuple[str, str, str]], other: str) -> str:
    lines = [f"| Criterion | Heliox OS | {other} |", "| --- | --- | --- |"]
    lines.extend(f"| {criterion} | {heliox} | {competitor} |" for criterion, heliox, competitor in rows)
    return "\n".join(lines)


def render_markdown(page: dict[str, object]) -> str:
    sources = "\n".join(f"- [{label}]({url})" for label, url in page["sources"])
    return f"""# {page['title']}

> {page['lede']}

Last fact-checked: **{VERIFIED}**. Product capabilities and availability change; follow the linked first-party sources for current details.

## Side-by-side

{markdown_table(page['rows'], str(page['other']))}

## Practical choice

{page['verdict']}

## Sources

{sources}

This page compares documented product scope, not every possible configuration, extension, preview, or future feature. Corrections can be proposed in the [Heliox repository](https://github.com/VyomKulshrestha/Heliox-OS).
"""


def render_html(page: dict[str, object]) -> str:
    esc = lambda value: html.escape(str(value), quote=True)
    slug = esc(page["slug"])
    rows = "".join(
        f"<tr><th scope=\"row\">{esc(criterion)}</th><td>{esc(heliox)}</td><td>{esc(competitor)}</td></tr>"
        for criterion, heliox, competitor in page["rows"]
    )
    sources = "".join(f'<li><a href="{esc(url)}">{esc(label)}</a></li>' for label, url in page["sources"])
    structured = json.dumps(
        {
            "@context": "https://schema.org",
            "@type": "WebPage",
            "name": page["title"],
            "description": page["lede"],
            "dateModified": VERIFIED,
            "url": f"{SITE}/{slug}.html",
            "isPartOf": {"@type": "WebSite", "name": "Heliox OS", "url": f"{SITE}/"},
        }
    ).replace("</", "<\\/")
    return f"""<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{esc(page.get('meta_title') or str(page['title']) + ' | Honest comparison')}</title>
  <meta name="description" content="{esc(page.get('meta_description') or page['lede'])}"><meta name="robots" content="index, follow">
  <link rel="canonical" href="{SITE}/{slug}.html"><link rel="alternate" type="text/markdown" href="{SITE}/{slug}.md">
  <link rel="preconnect" href="https://fonts.googleapis.com"><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&amp;family=JetBrains+Mono:wght@500;700&amp;display=swap"><link rel="stylesheet" href="content-page.css">
  <script type="application/ld+json">{structured}</script>
</head>
<body>
  <nav class="site-nav"><div class="shell nav-inner"><a class="brand" href="/"><span>HELIOX</span> OS</a><div class="nav-links"><a href="/capabilities.json">Capabilities</a><a href="/proof.md">Evidence</a><a href="https://github.com/VyomKulshrestha/Heliox-OS">GitHub</a><a class="sponsor" href="https://github.com/sponsors/VyomKulshrestha">Sponsor</a></div></div></nav>
  <main class="shell">
    <div class="breadcrumb"><a href="/">Heliox OS</a> / Comparisons / {esc(page['other'])}</div>
    <header class="hero"><div class="eyebrow">Comparison · sources checked {VERIFIED}</div><h1>{esc(page['title'])}</h1><p class="lede">{esc(page['lede'])}</p><div class="truth-strip"><span>First-party sources</span><span>Known differences</span><span>No universal-winner claim</span></div></header>
    <section class="grid">
      <article class="card wide"><h2>Side-by-side</h2><p>Checked on {VERIFIED} against the sources below.</p><div class="table-wrap"><table><thead><tr><th>Criterion</th><th>Heliox OS</th><th>{esc(page['other'])}</th></tr></thead><tbody>{rows}</tbody></table></div></article>
      <article class="card wide"><div class="status">Practical choice</div><h2>Which one should you use?</h2><p>{esc(page['verdict'])}</p></article>
      <article class="card wide limit"><div class="status">Source boundary</div><h2>Verify the claims</h2><p>Products and previews change. These first-party links define the comparison:</p><ul class="source-list">{sources}</ul></article>
    </section>
  </main>
  <footer><div class="shell footer-inner"><span>Heliox OS · MIT licensed</span><span><a href="/{slug}.md">Markdown version</a> · <a href="/llms.txt">Agent index</a></span></div></footer>
</body></html>
"""


def main() -> None:
    for page in PAGES:
        slug = str(page["slug"])
        (ROOT / f"{slug}.html").write_text(render_html(page), encoding="utf-8", newline="\n")
        (ROOT / f"{slug}.md").write_text(render_markdown(page), encoding="utf-8", newline="\n")
    print(f"Generated {len(PAGES)} paired comparison pages.")


if __name__ == "__main__":
    main()
