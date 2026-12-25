"""Generate dated, source-linked Heliox comparison pages."""

from __future__ import annotations

import html
import json
import re
from pathlib import Path

try:
    import site_links
except ModuleNotFoundError:  # imported as a package by the unit tests
    from scripts import site_links

ROOT = Path(__file__).resolve().parents[1]
SITE = "https://www.helioxos.dev"
VERIFIED = "2026-12-23"  # when the other products' pages were read
UPDATED = {"heliox-vs-open-interpreter": "2026-12-25", "heliox-vs-openclaw": "2026-12-25"}  # Heliox column changed since

PAGES = [
    {
        "slug": "heliox-vs-windows-copilot",
        "other": "Copilot on Windows",
        "title": "Heliox OS vs Copilot on Windows",
        "lede": "Copilot on Windows is Microsoft's assistant for chat, screen help, file search and settings, and its Cowork feature can carry out tasks for eligible accounts. Heliox OS is a free, open-source app that carries out steps on your own computer, shows the plan first and can undo recorded changes.",
        "meta_description": "Microsoft Copilot answers, sees your screen and finds files; Copilot Cowork does tasks. Heliox OS is open source, asks per step and can undo. Sources dated.",
        "rows": [
            ("What it does", "Carries out desktop, browser, file and workflow steps you ask for, after showing the plan.", "The Copilot app answers questions, looks at apps or browser windows with Copilot Vision, searches files and opens web content. Copilot Cowork creates documents, sends email, manages the calendar and manages files in OneDrive."),
            ("Asking first", "Risky steps wait for you. The card says in one sentence what each step will do.", "Cowork asks before certain actions, including writing files, payments, messages to people and account changes. Its dialog previews the action."),
            ("Undo", "Recorded file, clipboard, environment-variable, volume and brightness changes. Emails, web forms and shell commands can never be undone.", "Not mentioned in the articles read."),
            ("Windows settings", "Can change supported settings as plan steps.", "Copilot on Windows guides you to the relevant option in Windows Settings."),
            ("Files", "Finds, moves, copies, writes and deletes files on the computer.", "The app finds, opens and answers questions about files on the device, with access you can switch off. Cowork works with files you provide and with OneDrive."),
            ("Voice", "Talks out loud and stops when you start. A spoken \"yes\" never approves a step.", "\"Hey, Copilot\" is an opt-in wake word. Voice interactions are listed for personal Microsoft accounts."),
            ("Where it runs", "A desktop app on Windows, macOS and Linux.", "The app is for Windows in this comparison; Microsoft's help also covers macOS and phones. Cowork runs in the browser and in the Copilot desktop app."),
            ("Accounts and price", "Free, with no Heliox account. A provider may bill for your own model key.", "The app needs a Microsoft sign-in. Cowork needs an eligible Microsoft 365 subscription, in preview for personal accounts, or a Copilot license with usage-based billing at work."),
            ("Models", "Your own key, an existing Codex or Claude subscription, or a local model.", "Microsoft's Copilot service."),
            ("Source code", "Public, MIT license.", "Not mentioned in the articles read."),
        ],
        "other_better": [
            "You use Microsoft 365 and want help with Word, Excel, Outlook and OneDrive in one place.",
            "You want a service from a large company, with support articles.",
            "You want to start without choosing a model or opening an unsigned installer.",
        ],
        "heliox_better": [
            "You want the work done on your own computer, including on Linux.",
            "You want a local model or your choice of provider.",
            "You want each step marked \"Can undo\" or \"Can't undo\" before you approve it.",
        ],
        "verdict": "Choose Copilot for Microsoft 365 work and quick answers on Windows. Choose Heliox for steps on your own files and apps with approvals and undo. They can run side by side.",
        "related": 'See also <a href="/claude-cowork-alternative.html">an open-source alternative to Claude Cowork</a>, <a href="/open-source-computer-use-agents.html">open-source computer use agents compared</a>, <a href="/ai-agent-approval-and-undo.html">how approval and undo work</a> and <a href="/download.html">the download page</a>.',
        "sources": [
            ("Microsoft: access Microsoft Copilot on Windows", "https://support.microsoft.com/en-us/microsoft-365-copilot/access-microsoft-365-copilot-on-windows"),
            ("Microsoft: get started with Copilot Cowork", "https://support.microsoft.com/en-us/microsoft-365-copilot/get-started-with-cowork"),
            ("Microsoft: take control of Cowork actions before they run", "https://support.microsoft.com/en-us/microsoft-365-copilot/cowork-take-control-actions"),
            ("Heliox capability catalog", f"{SITE}/capabilities.json"),
            ("Heliox evidence and limitations", f"{SITE}/proof.md"),
        ],
    },
    {
        "slug": "heliox-vs-openclaw",
        "other": "OpenClaw",
        "title": "Heliox OS vs OpenClaw",
        "lede": "OpenClaw runs an assistant on your computer that you reach from your chat apps and phone. Heliox OS is a desktop app you type or talk to: it shows the plan, asks before risky steps and can undo recorded changes. OpenClaw is a far larger project.",
        "meta_title": "Heliox OS vs OpenClaw | Approvals, Undo and Platforms",
        "meta_description": "OpenClaw runs an assistant in your chat apps. Heliox OS works on your desktop, asks before risky steps and undoes recorded changes. Dated and sourced.",
        "rows": [
            ("What it is", "A desktop app that turns a request into a plan and carries it out on that computer.", "An assistant with a gateway on your own computer, used from chat apps, a web page, a command line and companion apps."),
            ("Where you talk to it", "Its own window, by typing or by voice. A paired phone can send a request that waits for Run on the computer.", "Discord, iMessage, Slack, Teams, Telegram, WhatsApp and more than 20 others, plus apps for macOS, iOS, Android, Windows and Linux."),
            ("Asking before a command", "Shell commands, scripts and unisolated code ask every time, whatever the settings say.", "Set by policy. On gateway and node hosts, exec security defaults to full and ask defaults to off. Modes named ask, auto, allowlist and deny are available, and the documentation recommends auto for coding agents."),
            ("Isolation", "Code a model writes runs without a card only in an isolating container; otherwise it asks or is refused.", "Tools run on the host for the main session unless you configure sandboxing, which is off by default."),
            ("Settings to check first", "Which apps it may read by itself, and whether you want a limit on what a task may cost; the limit is off until you set it. Commands ask every time without a setting.", "Read 25 December 2026: exec security defaults to full on gateway and node hosts, ask defaults to off, and sandboxing is off by default. The documentation gives the command openclaw security audit to check a setup."),
            ("What it reads by itself", "You choose: every app except your list, only the apps on your list, or none for now. A new install reads none before you choose.", "Not checked."),
            ("Undo", "Recorded file, clipboard, environment-variable, volume and brightness changes. Emails, web forms and shell commands can never be undone.", "Not mentioned in the pages read. The approvals page notes that an approved command can still change files."),
            ("Record of what ran", "A signed receipt for every task that ran actions.", "Not checked."),
            ("Models", "Your own key, an existing Codex or Claude subscription, or a local model.", "Hosted and local models, and agent harnesses such as Claude and Codex, as plugins."),
            ("Price and license", "Free, MIT. A provider may bill for your own model key.", "MIT, with no paid tier or hosted service."),
            ("Who runs it", "A small independent project: 70 GitHub stars on 23 December 2026. Installers are not code-signed yet.", "The OpenClaw Foundation, a non-profit that employs the core team: 396,654 GitHub stars on 23 December 2026. Its README says the Foundation signs releases."),
        ],
        "other_better": [
            "You want to reach your assistant from WhatsApp, Slack, Telegram or your phone.",
            "You want one assistant that several people can share.",
            "You want a large project with a paid core team and plugins shared through ClawHub.",
        ],
        "heliox_better": [
            "You sit at the computer and want to see each step before it runs.",
            "You want commands to ask every time without setting a policy first.",
            "You want file changes to be undoable afterwards.",
        ],
        "verdict": "Choose OpenClaw for an assistant in your chat apps and on your phone. Choose Heliox for supervised work at your own desk. If you use OpenClaw, its permission modes page shows how to make commands ask first.",
        "related": 'See also <a href="/open-source-computer-use-agents.html">open-source computer use agents compared</a>, <a href="/ai-agent-approval-and-undo.html">how to make any agent ask before it acts</a>, <a href="/local-ai-assistant.html">running Heliox with a local model</a> and <a href="/download.html">the download page</a>.',
        "sources": [
            ("OpenClaw: README", "https://github.com/openclaw/openclaw#readme"),
            ("OpenClaw: exec approvals", "https://docs.openclaw.ai/tools/exec-approvals"),
            ("OpenClaw: permission modes", "https://docs.openclaw.ai/tools/permission-modes"),
            ("OpenClaw: sandboxing", "https://docs.openclaw.ai/gateway/sandboxing"),
            ("OpenClaw: security", "https://docs.openclaw.ai/gateway/security"),
            ("Heliox security design", "https://github.com/VyomKulshrestha/Heliox-OS/blob/v0.18.0/docs/SECURITY_DESIGN.md"),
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
            ("Primary role", "Desktop and browser tasks through 162 declared kinds of action (v0.18.0). 85 of the 106 actions that change something have an independent check afterwards; 15 more are checked when a plan declares a check and 6 rely on the executor result.", "A coding agent optimized for low-cost models, harness switching, exec, tools, and editor/client compatibility."),
            ("Execution shape", "A plan of typed steps, each with a permission tier. The approval card says what each step will do and whether it can be undone. Model-written code runs in an isolating container or asks first.", "Commands inside native sandboxing plus MCP, skills, hooks, permissions, and computer-use QA tools."),
            ("Interaction modes", "A desktop window: text, spoken conversation, opt-in hand gestures and gaze, and an opt-in live companion.", "A terminal interface, plus ACP-compatible editors. The README also describes a QA skill that operates web and native apps."),
            ("Extensibility", "Catch packs, skills, plugins from a reviewed marketplace, and tools from MCP servers you configure.", "Shared AGENTS.md, .agents/skills, MCP, ACP, Codex exec protocol, and selectable harnesses."),
            ("Platforms", "Windows, macOS, and Linux. Camera and microphone features depend on the device.", "Officially documents native sandboxed commands on macOS, Linux, and Windows."),
            ("License", "MIT.", "Apache-2.0 in the current official repository."),
            ("Best fit", "People who want everyday computer tasks done from a window, by typing or talking, with approvals and undo.", "Developers who want a portable coding-agent runtime, low-cost model harnesses, and terminal/editor integration."),
        ],
        "verdict": "For coding in a terminal or editor, a focused coding agent such as Open Interpreter is the closer fit. For everyday computer tasks from a desktop window, Heliox is. The original Python version of Open Interpreter now lives on as a community fork and is not what this page compares.",
        "related": 'See also <a href="/open-source-computer-use-agents.html">open-source computer use agents compared</a>, <a href="/heliox-vs-openclaw.html">Heliox OS vs OpenClaw</a>, <a href="/subscription-models.html">using a Codex or Claude subscription with Heliox</a> and <a href="/ai-agent-approval-and-undo.html">approval and undo</a>.',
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
        "related": 'See also <a href="/autonomous-workflows.html">background jobs and triggers in Heliox</a>, <a href="/browser-app-control.html">browser and app control</a>, <a href="/ai-agent-approval-and-undo.html">approval and undo</a> and <a href="/open-source-computer-use-agents.html">other open-source agents</a>.',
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
    better = ""
    if page.get("other_better"):
        lists = [(f"Where {page['other']} is the better choice", page["other_better"]), ("Where Heliox OS is the better choice", page["heliox_better"])]
        better = "".join(f"## {title}\n\n" + "\n".join(f"- {item}" for item in items) + "\n\n" for title, items in lists)
    related = re.sub(r'<a href="([^"]+)">(.*?)</a>', rf"[\2]({SITE}\1)", str(page["related"]))
    return f"""# {page['title']}

> {page['lede']}

Last fact-checked: **{VERIFIED}**. Product capabilities and availability change; follow the linked first-party sources for current details.

## Side-by-side

{markdown_table(page['rows'], str(page['other']))}

{better}## Practical choice

{page['verdict']}

{related}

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
    better = ""
    if page.get("other_better"):
        lists = [(f"Where {page['other']} is the better choice", page["other_better"]), ("Where Heliox OS is the better choice", page["heliox_better"])]
        better = "".join(
            f'      <article class="card"><h2>{esc(title)}</h2><ul>' + "".join(f"<li>{esc(item)}</li>" for item in items) + "</ul></article>\n"
            for title, items in lists
        )
    structured = json.dumps(
        {
            "@context": "https://schema.org",
            "@type": "WebPage",
            "name": page["title"],
            "description": page["lede"],
            "dateModified": UPDATED.get(str(page["slug"]), VERIFIED),
            "url": f"{SITE}/{slug}.html",
            "isPartOf": {"@type": "WebSite", "name": "Heliox OS", "url": f"{SITE}/"},
            "about": {"@id": f"{SITE}/#software"},
            "breadcrumb": {
                "@type": "BreadcrumbList",
                "itemListElement": [
                    {"@type": "ListItem", "position": 1, "name": "Heliox OS", "item": f"{SITE}/"},
                    {"@type": "ListItem", "position": 2, "name": page["title"], "item": f"{SITE}/{slug}.html"},
                ],
            },
        }
    ).replace("</", "<\\/")
    return f"""<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{esc(page.get('meta_title') or str(page['title']) + ' | Honest comparison')}</title>
  <meta name="description" content="{esc(page.get('meta_description') or page['lede'])}"><meta name="robots" content="index, follow">
  <link rel="canonical" href="{SITE}/{slug}.html"><link rel="alternate" type="text/markdown" href="{SITE}/{slug}.md">
  {site_links.social_tags(str(page.get('meta_title') or str(page['title']) + ' | Honest comparison'), str(page.get('meta_description') or page['lede']), f"{SITE}/{slug}.html")}
  <link rel="preconnect" href="https://fonts.googleapis.com"><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&amp;family=JetBrains+Mono:wght@500;700&amp;display=swap"><link rel="stylesheet" href="content-page.css">
  <script type="application/ld+json">{structured}</script>
</head>
<body>
  <nav class="site-nav"><div class="shell nav-inner"><a class="brand" href="/"><span>HELIOX</span> OS</a><div class="nav-links"><a href="/download.html">Download</a><a href="/faq.html">FAQ</a><a href="/proof.html">Evidence</a><a href="https://github.com/VyomKulshrestha/Heliox-OS">GitHub</a><a class="sponsor" href="https://github.com/sponsors/VyomKulshrestha">Sponsor</a></div></div></nav>
  <main class="shell">
    <div class="breadcrumb"><a href="/">Heliox OS</a> / Comparisons / {esc(page['other'])}</div>
    <header class="hero"><div class="eyebrow">Comparison · sources checked {VERIFIED}</div><h1>{esc(page['title'])}</h1><p class="lede">{esc(page['lede'])}</p><div class="truth-strip"><span>Published by Heliox</span><span>First-party sources</span><span>Known differences</span><span>No universal-winner claim</span></div></header>
    <section class="grid">
      <article class="card wide"><h2>Side-by-side</h2><p>Checked on {VERIFIED} against the sources below.</p><div class="table-wrap"><table><thead><tr><th>Criterion</th><th>Heliox OS</th><th>{esc(page['other'])}</th></tr></thead><tbody>{rows}</tbody></table></div></article>
{better}      <article class="card wide"><div class="status">Practical choice</div><h2>Which one should you use?</h2><p>{esc(page['verdict'])}</p><p>{page['related']}</p></article>
      <article class="card wide limit"><div class="status">Source boundary</div><h2>Verify the claims</h2><p>Products and previews change. These first-party links define the comparison:</p><ul class="source-list">{sources}</ul></article>
    </section>
  </main>
  <footer>{site_links.render()}<div class="shell footer-inner"><span>Heliox OS · MIT licensed</span><span><a href="/{slug}.md">Markdown version</a> · <a href="/llms.txt">Agent index</a></span></div></footer>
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
