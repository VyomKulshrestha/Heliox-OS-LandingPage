"""Generate the paired HTML and Markdown pages that answer common questions.

Each page is a list of cards. Text uses a small Markdown subset: [label](url), `code` and **bold**.
Links are written as site paths (/cost.html); the Markdown twin gets absolute links to the Markdown version.
A card with "faq" joins the page's FAQPage data: its first paragraph is the answer and must be plain text.
"""

from __future__ import annotations

import html
import json
import re
from pathlib import Path

try:
    import answer_pages_extra
    import site_links
except ModuleNotFoundError:  # imported as scripts.generate_answer_pages by the unit tests
    from scripts import answer_pages_extra, site_links

ROOT = Path(__file__).resolve().parents[1]
SITE = "https://www.helioxos.dev"
REPO = "https://github.com/VyomKulshrestha/Heliox-OS"
VERSION = "0.18.0"
RELEASED = "2026-12-25"
RELEASED_TEXT = "25 December 2026"
DOCS = f"{REPO}/blob/v{VERSION}"
DOWNLOADS = f"{REPO}/releases/tag/v{VERSION}"
NOTES = f"{DOCS}/docs/releases/v{VERSION}.md"
DOCS_017 = f"{REPO}/blob/v0.17.0"

SENTENCE = (
    "Tell Heliox what you want done on your computer. It shows the plan, has it checked before it acts, "
    "and can put things back afterwards."
)
DISAMBIGUATION = (
    "Heliox OS is the desktop agent at helioxos.dev and VyomKulshrestha/Heliox-OS. It is a separate project from "
    "Heliox IDE and is unrelated to heliox helium-oxygen medical gas."
)

# HTML pages whose Markdown twin is not simply the same name with .md.
TWINS = {
    "/": "/index.html.md",
    "/privacy.html": "/privacy.html.md",
    "/whitepaper.html": "/whitepaper.html.md",
    "/developers": "/developers.md",
    "/contact": "/contact.md",
}

SOFTWARE = {
    "@type": "SoftwareApplication",
    "@id": f"{SITE}/#software",
    "name": "Heliox OS",
    "alternateName": ["Heliox OS desktop agent", "Heliox desktop automation agent"],
    "identifier": REPO,
    "url": f"{SITE}/",
    "codeRepository": REPO,
    "downloadUrl": DOWNLOADS,
    "softwareVersion": VERSION,
    "dateModified": RELEASED,
    "applicationCategory": "UtilitiesApplication",
    "applicationSubCategory": "AI desktop automation agent",
    "operatingSystem": "Windows 10/11, macOS 10.15 or later, Linux (x86_64)",
    "license": "https://opensource.org/license/mit",
    "isAccessibleForFree": True,
    "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD", "url": DOWNLOADS},
    "sameAs": REPO,
    "description": SENTENCE,
    "disambiguatingDescription": DISAMBIGUATION,
}

SPEED_ROWS = [
    ("Voice", "Median", "Slowest turn"),
    ("Pocket TTS on the processor, streaming", "1.48 to 1.59 s", "2.00 to 4.33 s"),
    ("Kokoro on a graphics card", "1.53 to 1.60 s", "2.14 to 2.69 s"),
    ("Kokoro on the processor", "2.10 s", "3.94 s"),
]
SPEED_CONDITIONS = (
    "Time from your last word to the first sound of the answer. Measured on 24 November 2026 on one development "
    "laptop, with synthetic questions played through the real listener, server and voice, Claude Haiku 5.5 as the "
    "talk model and playback silenced."
)
SPEED_NOTE = (
    "Ranges span that day's runs. Every figure includes the talk model's own wait before its first word, which was "
    "0.72 to 1.12 s across those runs. A person's own voice in a real room with the speakers on has not been measured. "
    f"[How it was measured]({DOCS}/docs/INTERACTION_MODEL.md#3-measured)."
)
INSTALL_ROWS = [
    ("System", "Download", "What the system shows, and what to do"),
    (
        "Windows 10 and 11",
        f"`Heliox-OS_{VERSION}_x64-setup.exe` (recommended) or the `.msi`",
        "SmartScreen shows \"Windows protected your PC\": choose More info, then Run anyway. The install prompt says "
        "\"Publisher: Unknown\". Windows 11 with Smart App Control on blocks the app.",
    ),
    (
        "macOS 10.15 or later",
        f"`Heliox-OS_{VERSION}_aarch64.dmg` (Apple Silicon) or `Heliox-OS_{VERSION}_x64.dmg` (Intel)",
        "Drag Heliox-OS to Applications. On macOS 15 and later the first open says Apple could not verify the app: "
        "open System Settings, Privacy & Security, and press Open Anyway.",
    ),
    (
        "Linux (x86_64)",
        f"`Heliox-OS_{VERSION}_amd64.deb`, `Heliox-OS-{VERSION}-1.x86_64.rpm` or `Heliox-OS_{VERSION}_amd64.AppImage`",
        f"`sudo apt install ./Heliox-OS_{VERSION}_amd64.deb`, or `sudo dnf install ./Heliox-OS-{VERSION}-1.x86_64.rpm`, "
        "or make the AppImage executable and run it. These files are not signed.",
    ),
]
SIGNING = (
    "The installers are not code-signed or notarised yet. `SHA256SUMS.txt` and the build attestations on the release "
    "show that a file is the one the release workflow built; they are not a code signature. "
    f"[How to check a download]({DOCS}/docs/RELEASE_SIGNING.md)."
)
KNOWN_LIMITS = [
    "The installers are not code-signed or notarised yet, so Windows and macOS warn before the first open.",
    "\"Which one do you mean?\" covers files, folders and triggers, with two to four candidates. It is asked when the plan "
    "is made, never in the middle of a run.",
    "The cost line covers model calls only, and a task gets no estimate until 5 earlier ones like it have finished. A "
    "limit in dollars can be set only with a cloud provider.",
    "On Linux with Wayland, the live companion and supervision do not read the screen. On X11 they read it only while every "
    "window on it is one Heliox may read, and not at all with \"Only these apps\". A task you ask for can still read the "
    "whole screen on Wayland.",
    "On Linux a system schedule is a line in your crontab. macOS and cron do not report when a task runs next, so Heliox "
    "does not say.",
    "The published response times come from synthetic questions with silent playback. A person's own voice in a real "
    "room with the speakers on has not been measured.",
    "Automated tests do not prove the camera, microphone, speakers, EEG or human accuracy.",
    "6 of the 106 actions that change something rely on the executor's result without an independent check.",
    "The Brain interface is research only. Nothing has been tested with a live headset on a person, and physical "
    "control is turned off in code.",
]
KNOWN_LIMITS_017 = [
    "The installers are not code-signed or notarised yet, so Windows and macOS warn before the first open.",
    "Not built in this version: a cost estimate shown before a task runs, one clarifying question in the middle of a run instead "
    "of guessing, a consent record and an \"only these apps\" mode for the live companion, and faster speech output on "
    f"Windows. The order is in the [roadmap]({DOCS_017}/ROADMAP.md).",
    "The published response times come from synthetic questions with silent playback. A person's own voice in a real "
    "room with the speakers on has not been measured.",
    "Automated tests do not prove the camera, microphone, speakers, EEG or human accuracy. The app's own setup screen "
    "is driven in CI only on Linux; on Windows and macOS it has not been run end to end through its window.",
    "6 of the 106 actions that change something rely on the executor's result without an independent check.",
    "The Brain interface is research only. Nothing has been tested with a live headset on a person, and physical "
    "control is turned off in code.",
]

WHAT_IS = (
    "Heliox OS is a free, open-source desktop agent for Windows, macOS and Linux. You tell it what you want done on "
    "your computer, by typing or talking. It shows the plan, has it checked before it acts, and can put things back "
    "afterwards. Despite its name it is an application, not an operating system or a kernel."
)
IDE_ANSWER = (
    "No. Heliox OS is the desktop agent at helioxos.dev and VyomKulshrestha/Heliox-OS. Heliox IDE is a different "
    "project. Heliox OS is also unrelated to heliox helium-oxygen medical gas."
)
SYSTEMS_ANSWER = (
    "Heliox OS has installers for Windows 10 and 11, macOS 10.15 or later (Apple Silicon and Intel) and x86_64 Linux "
    "(.deb, .rpm and AppImage). Windows is the primary hardware-development platform. Microphone, camera and desktop "
    "permissions still need checking on your own computer."
)
LIMITS_ANSWER = (
    "The installers are not code-signed yet, so Windows and macOS warn before the first open. 6 of the 106 actions "
    "that change something have no independent check afterwards. Response times were measured with synthetic questions "
    "on one laptop. The Brain interface has not been tested with a live headset on a person. Hardware features need "
    "checking on your device, and model behavior, availability, quotas and prices belong to the model provider."
)
COST_ANSWER = (
    "Heliox OS is free and MIT-licensed, with no Heliox subscription. If you use your own model key, the provider "
    "bills you at its own price and Heliox adds nothing. A local model has no per-request charge and uses your "
    "computer's memory, storage and electricity."
)
SAFE_ANSWER = (
    "Heliox shows the plan before anything runs, and risky steps wait for you to press Approve. Up to three reviewers "
    "can look at a plan and stop it or ask for your approval; none can remove an approval a step needs. No software "
    "that acts on your computer is free of risk, so read the approval card, keep backups and do not run Heliox as "
    "administrator or root for ordinary work."
)
OFFLINE_ANSWER = (
    "Partly. With a local model (Ollama or the built-in llama.cpp runner), planning runs on your computer, and speech "
    "recognition and Heliox's own voices run there too. You need a network to download Heliox, its parts and the "
    "models, and for anything that is online by nature: cloud models, web pages, mail and other integrations."
)
UNDO_ANSWER = (
    "It can put back file, clipboard, environment-variable, volume and brightness changes that it recorded. The "
    "approval card marks each step \"Can undo\" or \"Can't undo\" before you approve. Undo leaves alone anything you "
    "changed since and names anything it could not put back. Emails, messages, web form submissions, shell commands and "
    "package changes can never be undone."
)
SPOKEN_ANSWER = (
    "No. A spoken \"yes\" never approves anything, and a spoken \"no\" denies. A step that voice alone may not run raises "
    "a card in the window, and you approve it with a click or the keyboard. With camera gestures turned on, a thumbs-up "
    "can also approve a card that has been on screen for at least a second. Administrator steps, system schedules, writes the system would run by itself and local network "
    "addresses stay refused for spoken requests."
)
# What Heliox may read by itself (since v0.18.0). The first-run screen's own words are in the product's en.json, "live_access".
WINDOW_NAME = (
    "Once your choice allows it, the name and title of the window in front go with your request to the model you chose: "
    "to the provider with a cloud model. With a model on your computer they stay there, unless a cloud provider you also "
    "set answers in its place."
)
APPS_CHOICE = (
    "You choose. Setup asks \"Which apps may Heliox read?\" with nothing preselected: \"Every app except these\", \"Only "
    "these apps\" or \"None for now\". On a new install Heliox reads no app by itself before you answer."
)
APPS_ANSWER = f"{APPS_CHOICE} {WINDOW_NAME}"
NEVER_READ = (
    "After any answer, Heliox never reads password fields, password managers or what is in its own window. It reads "
    "nothing from an app it cannot name."
)
STILL_WORKS = (
    "Heliox still does what you ask. \"Close this window\" and \"what app am I in?\" work after any answer, because it "
    "looks once, for that request alone. A step you ask for in an app is not governed by the choice."
)
SCREEN_READING = (
    "Reading the screen for errors is a separate setting, off by default. On Windows and macOS it covers only the window in "
    "front. On Linux with X11 it reads the screen only while every window on it is one Heliox may read, and not at all with "
    "\"Only these apps\". On Wayland the screen is not read."
)
LIVE_ANSWER = (
    "The text field you are typing in and what you say to Heliox, only after you turn it on and only in the apps you let "
    "Heliox read. It looks for slips such as a weekday that does not match its date, a wrong sum, a pasted API key or a "
    "risky command, and tells you at your next pause. It never reads password fields, password managers or Heliox's own "
    "window. What it reads is not logged, stored or sent. The name and title of the window in front are separate: they go "
    "with your requests to the model you chose, a cloud model included."
)
LATEST_ANSWER = (
    f"As checked on {RELEASED_TEXT}, the latest published Heliox OS installer release is v{VERSION}, published on "
    f"{RELEASED_TEXT}. The release is A Choice of Apps, One Question and Task Costs. The GitHub release "
    "page is the authority for installer downloads."
)
NEW_ANSWER = (
    f"Heliox OS v{VERSION} lets you choose which apps Heliox may read by itself, and a new install reads none before you "
    "choose. It asks one question when a request fits several files, folders or triggers, shows what a task has spent on "
    "model calls, and takes a limit per task. A dropped document that cannot be read says why, a crash in speech "
    "recognition no longer ends Heliox, speech on Windows goes through WASAPI, the screen is looked at less when nothing "
    "happens, system schedules work the same way on all three systems, and the approval card names a step that cannot be "
    "done."
)


def card(title, *blocks, status="", wide=False, limit=False, faq=False, id=""):
    return {"title": title, "blocks": list(blocks), "status": status, "wide": wide, "limit": limit, "faq": faq, "id": id}


def table(rows):
    return {"table": rows}


def image(src, alt, width, height, caption):
    return {"image": src, "alt": alt, "width": width, "height": height, "caption": caption}


APPROVAL_IMAGE = image(
    "/assets/v0.17/approval-card.webp",
    "Heliox OS approval card in dark mode. The strip shows Safety review: Flagged, World model: Stopped, Gnomon: Clear. "
    "Below it, step one copies a folder of 12,480 files and is marked Can undo; step two deletes a folder and is marked "
    "Can't undo. Deny is highlighted beside Approve & Execute.",
    1440, 900,
    "The v0.17.0 approval card, rendered from the production window with invented data.",
)

FAQ_PAGE = {
    "slug": "faq",
    "crumb": "FAQ",
    "eyebrow": "Questions and answers",
    "title": "Questions about Heliox OS",
    "meta_title": "Heliox OS Questions and Answers | Cost, Safety, Offline",
    "meta_description": "Direct answers about Heliox OS: price, supported systems, offline use, local models, approvals, undo, the unsigned installers, telemetry and current limits.",
    "lede": SENTENCE + " These answers describe v" + VERSION + ".",
    "strip": ["Free and MIT-licensed", "Windows, macOS, Linux", f"Updated {RELEASED_TEXT}"],
    "cards": [
        card("What is Heliox OS?", WHAT_IS, "More: [what Heliox OS is and is not](/what-is-heliox-os.html).", faq=True, wide=True, id="what"),
        card("Is Heliox OS the same product as Heliox IDE?", IDE_ANSWER, faq=True, id="heliox-ide"),
        card("Who is Heliox OS for?",
             "People who want everyday computer tasks done from a desktop app by typing or talking, and who want to see each step and be able to undo file changes. It suits people who are comfortable opening an installer that is not code-signed yet. It is not for medical use and is not certified assistive technology.",
             faq=True, id="who-for"),
        card("What does Heliox OS cost per month?", COST_ANSWER, "More: [what costs money and what does not](/cost.html).", faq=True, id="cost"),
        card("Is Heliox OS safe to use?", SAFE_ANSWER, "More: [approvals, reviewers, undo and what is refused](/whitepaper.html).", faq=True, id="safe"),
        card("Does Heliox OS work offline?", OFFLINE_ANSWER, faq=True, id="offline"),
        card("Which operating systems does Heliox OS support?", SYSTEMS_ANSWER, "Downloads and first-open warnings: [download page](/download.html).", faq=True, id="systems"),
        card("Is the Heliox OS installer signed? Why does my system warn me?",
             "Because the installers are not code-signed or notarised yet. On Windows, SmartScreen shows \"Windows protected your PC\": choose More info, then Run anyway; with Smart App Control on, Windows 11 blocks the app. On macOS 15 and later, open System Settings, Privacy & Security, and press Open Anyway.",
             SIGNING, faq=True, id="installer-warning"),
        card("What does Heliox OS download on the first run?",
             "Nothing until you press \"Set up Heliox\". The screen lists each part with its size and source. The core takes about 450 MB on Windows, 430 MB on macOS and 530 MB on Linux once installed. A computer without Python 3.11 to 3.13 gets a private Python of about 110 to 160 MB, and the system's Python is left alone.",
             f"Details per system: [FIRST_RUN.md]({DOCS}/docs/FIRST_RUN.md).", faq=True, id="first-run"),
        card("Which AI models can Heliox OS use?",
             "Your own key for OpenAI, Gemini, Claude, OpenRouter or Meta, an existing Codex or Claude subscription through the provider's official command-line tool, or a local model through Ollama or the built-in llama.cpp runner. OpenRouter accepts an exact catalog model ID, including DeepSeek models it currently lists.",
             "Heliox does not copy provider login files, and a subscription's quota and terms stay with the provider. More: [using an existing AI subscription](/subscription-models.html).", faq=True, id="models"),
        card("Can I talk to Heliox OS, and how fast does it answer?",
             "Yes. It answers out loud and stops talking when you start. From your last word to the first sound of its answer took 1.48 to 2.10 s (median, depending on the voice) and 2.00 to 4.33 s on the slowest turn, measured on 24 November 2026 on one laptop with synthetic questions, silent playback and Claude Haiku 5.5 as the talk model.",
             "To keep everything on screen as text, turn off \"Speak aloud\" in Settings, Voice. The per-voice table is on the [voice page](/voice-control.html#response-time).", faq=True, id="voice"),
        card("Can a spoken \"yes\" approve a step in Heliox OS?", SPOKEN_ANSWER, faq=True, id="spoken-approval"),
        card("What does the Heliox OS live companion read on my screen?", LIVE_ANSWER,
             "Say \"be my live companion\" to turn it on and \"stop correcting me\" to turn it off. More: [the live companion](/live-companion.html).", faq=True, id="live-companion"),
        card("Which apps can Heliox OS read by itself, and where does that go?", APPS_ANSWER,
             NEVER_READ + " Every change of the choice is shown in Settings, Your data.",
             STILL_WORKS + " You can change the choice in Settings, Live companion. More: [privacy policy](/privacy.html).", faq=True, wide=True, id="which-apps"),
        card("What does Heliox OS do when my request fits several files?",
             "It asks one question and waits. When two to four files, folders or triggers fit equally well and a wrong pick would change something, Heliox asks which one you mean and does nothing until you answer. Your answer chooses a file and never approves a step.",
             "When nothing fits, the reply says what was looked for and where. A background job does not ask; it stops before its first change and tells you why. \"Ask when unsure\" in Settings, Security turns the question off.", faq=True, id="which-one"),
        card("Can I see what a Heliox OS task has cost and set a limit?",
             "Yes. The plan and approval cards show what the request has spent on model calls so far. With a cloud provider you can set a limit in dollars for one task or for every task, and at the limit the task pauses before its next model call until you answer in the window.",
             "A range appears once 5 earlier tasks like it have finished. More: [cost](/cost.html#task-cost).", faq=True, id="task-cost"),
        card("What is new in the latest version of Heliox OS?", NEW_ANSWER, "Full list: [what is new in 0.18](/release-0-18.html).", faq=True, wide=True, id="whats-new"),
        card("Can Heliox OS undo what it did?", UNDO_ANSWER,
             "Say \"undo that\" or press Undo on the finished task. Both open a preview, and the undo needs your click. It is worked out in code, never by a model, and is refused while a task runs. Copies stay on your computer and are pruned after 7 days by default.", faq=True, id="undo"),
        card("What is a signed task receipt?",
             "A record Heliox writes after every task that ran at least one action: the request, each action and its target, whether you approved it, and the outcome. Parameters and outputs appear only as SHA-256 hashes. A receipt is signed with a key that belongs to your computer and carries the hash of the previous one, so a changed or missing receipt breaks the chain.",
             "Check one with `python -m pilot.workflows.task_receipts verify receipt.json`. When no signing key can be stored, receipts are written unsigned and say so.", faq=True, id="receipts"),
        card("What may a Heliox OS background job do?",
             "Only what whoever started it could do directly. A trigger's stored steps obey whoever made the trigger, both when it is made and every time it fires. Shell commands and scripts ask every time in ordinary use, and background jobs may not run them by themselves.",
             f"The full rules: [SECURITY_DESIGN.md]({DOCS}/docs/SECURITY_DESIGN.md).", faq=True, id="background-jobs"),
        card("Does Heliox OS collect telemetry, and where are my keys stored?",
             "Heliox has no first-party analytics and no automatic crash reporting. Logs and audit records stay on your computer. API keys go to Windows Credential Manager, macOS Keychain or a Secret Service keyring on Linux; if none is available, Heliox refuses to store them elsewhere.",
             "A cloud model or integration you configure receives the context its task needs, under that provider's terms. More: [privacy policy](/privacy.html).", faq=True, id="privacy"),
        card("Does Heliox OS record what I do on my computer?",
             "A history of your apps is kept only if you turn on the activity timeline, which is off by default. It records which app and window title were in front and when, only for apps you let Heliox read, never pixels or screen text, and skips password managers and private windows. It is deleted after 7 days by default.",
             "Separately, Heliox notes the names of apps, without window titles, for its suggestions. \"Apps and windows Heliox noted\" in Your data clears them. Clipboard history is also off by default and stays in memory only. Settings, Your data lists every store with its size and a Clear button.", faq=True, id="activity"),
        card("Can my phone run tasks on my computer through Heliox OS?",
             "Only if you turn on phone requests for a paired phone. A request waits on the computer until you press Run there. A fixed read-only list, such as system status, can be allowed to start at once. The phone can never approve or deny anything.",
             faq=True, id="phone"),
        card("What can I say to Heliox OS besides tasks?",
             "Built-in commands are answered in code, without a model: \"undo that\", \"what did you do today\", \"remind me tomorrow at 9 am to send the report\", \"add call the bank to my list\", \"tell me when Chrome closes\", \"what's 15 percent of 240\" and \"why is my computer slow\". Press Ctrl+K or say \"what can I say?\" for the whole list.",
             "In the 26 October 2026 benchmark all 91 command-guide examples were handled in code with zero model calls. That measures the control path, not speech recognition. See [voice control](/voice-control.html).", faq=True, id="commands"),
        card("Can Heliox OS be controlled by brain signals?",
             "Not as a validated product. In software it works with synthetic and recorded EEG and can read BrainFlow devices, decode in observe-only mode and choose one of a fixed set of reversible goals. Nothing has been tested with a live headset on a person, and physical control is turned off in code.",
             "More: [neural research and its limits](/neural-research.html).", faq=True, id="brain"),
        card("How do I update from Heliox OS 0.17 to 0.18?",
             "Install v0.18.0 for your system. When the app finds the 0.17.0 daemon it offers \"Update Heliox\", and \"See what changes\" lists every package that will change. If the update fails, the previous version is put back. Heliox goes on reading what it read before: \"Every app except these\", with the list you had.",
             "You can change that choice in Settings, Live companion. Scheduled tasks made earlier keep running. "
             "On macOS, Microphone, Accessibility and Screen Recording permissions may need to be turned off and on again. "
             f"[All upgrade notes]({NOTES}).", faq=True, id="upgrade", wide=True),
        card("Heliox OS stays offline or does not connect. What should I check?",
             "Confirm that first-run setup finished, look at the log at ~/.local/state/heliox-os/pilot.log, and make sure port 8785 is free.",
             faq=True, id="daemon-offline"),
        card("Heliox OS rejects my model key. What should I check?",
             "Enter it again in Settings and confirm that the operating system's credential store is available. Heliox does not read keys from .env files.",
             faq=True, id="key-rejected"),
        card("The microphone or camera does not work in Heliox OS. What should I check?",
             "Give Heliox the operating-system permission, select the right device, and close other applications that are using it.",
             faq=True, id="microphone"),
        card("Heliox OS says speech recognition stopped working. What should I do?",
             "Press \"Try again\"; typing still works meanwhile. Speech recognition runs in a process of its own, so a crash there does not end Heliox. It is started again once, and a second stop within a day leaves it off.",
             "After a stop while it used the graphics card, recognition runs on the processor for 7 days.", faq=True, id="speech-stopped"),
        card("Why can't Heliox OS read the document I dropped?",
             "The sentence above the message field names the file and the reason: a type it does not read, a password, damage, no text, too large or too slow to read. It reads Word documents (.docx), PDFs and plain text files, with up to 500,000 bytes of text.",
             faq=True, id="dropped-document"),
        card("Heliox OS cannot find an installed application. What should I do?",
             "Use the application's installed display name. A missing or ambiguous match fails visibly instead of opening something else.",
             faq=True, id="app-not-found"),
        card("An optional model on Windows reports missing DLLs. How do I fix it?",
             "Install the Microsoft Visual C++ Redistributable, open a new terminal (or restart Windows if the error stays), then reinstall the optional part.",
             faq=True, id="missing-dlls"),
        card("Does Heliox OS assistance co-adaptation help real people?",
             "That has not been shown. It is an opt-in study that changes presentation only, such as larger targets or a confirmation step, and can never approve or run an action. Published results use simulated people.",
             "It is a software feature, unrelated to heliox medical gas. [Evidence](/proof.html#coadaptation).", faq=True, id="co-adaptation"),
        card("What are the known limits of Heliox OS?", LIMITS_ANSWER, "The full list is on the [v0.18.0 page](/release-0-18.html#known-limits).", faq=True, limit=True, wide=True, id="limits"),
        card("How do Heliox OS and OpenClaw differ?",
             "OpenClaw is an assistant you reach from chat apps and phones, and a far larger project. Heliox OS is a desktop app that shows a plan, asks for approval step by step and can undo recorded changes. OpenClaw's documentation says command approval is off by default on your own machine; Heliox asks for every shell command.",
             "Sources and date: [Heliox OS vs OpenClaw](/heliox-vs-openclaw.html).", faq=True, id="vs-openclaw"),
        card("How do Heliox OS and Claude Cowork differ?",
             "Claude Cowork's computer use is part of Anthropic's paid plans on macOS and Windows and asks per app. Heliox OS is free and open source, also runs on Linux, works with models from several companies or a local one, and asks per step.",
             "Sources and date: [Claude Cowork alternative](/claude-cowork-alternative.html).", faq=True, id="vs-cowork"),
        card("What are the alternatives to Heliox OS?",
             "Open-source agents such as OpenClaw, Agent S, Cua and OpenAdapt, commercial products such as Claude Cowork and Microsoft Copilot, a terminal coding agent such as Open Interpreter, or a plain script. Each suits a different job.",
             "See [open-source computer use agents compared](/open-source-computer-use-agents.html).", faq=True, id="alternatives"),
        card("How does Heliox OS compare with other tools?",
             "It depends on the job. The comparison pages say what each tool documents, link to the source and say when another tool or a plain script is the better choice.",
             ["[Heliox OS and Copilot on Windows](/heliox-vs-windows-copilot.html)", "[Heliox OS and Open Interpreter](/heliox-vs-open-interpreter.html)", "[Heliox OS and scripts, macros or RPA](/heliox-vs-traditional-automation.html)"], faq=True, wide=True, id="compare"),
    ],
}

RELEASE_PAGE = {
    "slug": "release-0-18",
    "crumb": "Release 0.18",
    "eyebrow": f"Release v{VERSION} · {RELEASED_TEXT}",
    "title": "What is new in Heliox OS 0.18",
    "meta_title": "Heliox OS 0.18 | What is new, downloads and known limits",
    "meta_description": "Heliox OS 0.18.0 (25 December 2026): choose which apps it may read, one question instead of a guess, what a task has cost, installers and known limits.",
    "lede": SENTENCE + f" Version {VERSION} lets you choose which apps it may read by itself, asks when a request fits several files, and shows what a task has spent on model calls.",
    "strip": [f"Version {VERSION}", f"Released {RELEASED_TEXT}", "Free, MIT-licensed"],
    "software": {"releaseNotes": NOTES},
    "cards": [
        card("You choose which apps Heliox may read by itself",
             "Setup asks \"Which apps may Heliox read?\" with nothing preselected:",
             ["\"Every app except these\": any app in front, except the ones you list",
              "\"Only these apps\": nothing from an app that is not on your list",
              "\"None for now\""],
             "Until you answer, Heliox reads no app by itself: not the name or title of the window in front, not the screen and not the clipboard. The choice is checked on every read. It holds for the live companion, screen awareness, the activity timeline, clipboard history, supervision and what the model is told about the app in front.",
             WINDOW_NAME,
             NEVER_READ + " Every change of the choice is written down and shown in Settings, Your data. A change that lets Heliox read more waits for your approval in the window.",
             STILL_WORKS + f" More: [which apps an assistant may read](/choose-which-apps-ai-can-read.html), [the live companion](/live-companion.html), the [privacy policy](/privacy.html) and [SECURITY_DESIGN.md]({DOCS}/docs/SECURITY_DESIGN.md).",
             wide=True, id="apps"),
        card("One question instead of a guess",
             "When a request fits two to four files, folders or triggers equally well and a wrong pick would change something, Heliox asks which one you mean: \"Which report do you mean, report-march.docx or report-april.docx?\" It does nothing until you answer.",
             "Press a choice, type it or say it (\"the April one\"). \"Forget it\" ends the question with nothing done. An answer chooses and never approves: the plan still gets its reviews and its card. The question waits five minutes. A background job does not ask; it stops before its first change and tells you why. \"Ask when unsure\" in Settings, Security turns this off.",
             wide=True, id="one-question"),
        card("What a task has cost, and a limit for it",
             "The plan and approval cards show what the request has spent on model calls: \"Spent so far: $0.035. No estimate yet.\" Once 5 earlier tasks with the same models and the same number of steps that call a model have finished, the card adds the range those cost.",
             "With a cloud provider you can set a limit in dollars for one task, or for every task in Settings. At the limit the task pauses before its next model call and goes on only when you answer in the window. A background job stops and says so. More: [cost](/cost.html).",
             wide=True, id="task-cost"),
        card("A dropped document that cannot be read says why",
             "Heliox reads Word documents (.docx), PDFs and plain text files dropped on the message field. When it cannot, one sentence names the file and the reason: \"report.pdf is protected with a password, so Heliox can't read it. Save a copy without the password and drop that.\"",
             "A document may hold up to 500,000 bytes of text. A PDF is read for at most 30 seconds, and one that crashes its reader is reported as damaged while the app carries on.",
             id="documents"),
        card("A crash in speech recognition no longer ends Heliox",
             "Speech recognition runs in a process of its own. A crash costs the sentence being read, and the process is started again once. A second stop within a day leaves it off, with a \"Try again\" button, and Heliox says: \"Speech recognition stopped working on this computer, so I can't hear you. Typing still works.\"",
             id="speech-recognition"),
        card("Speech output on Windows goes through WASAPI",
             "This takes a fixed part, under a tenth of a second, off the wait before the first sound. If WASAPI fails on a device, the voice goes on through MME, the interface earlier versions used. Settings, Voice, \"Sound output\" has Automatic, WASAPI and Classic (MME). macOS and Linux play sound as before.",
             id="wasapi"),
        card("Fewer looks at the screen while nothing happens",
             "Once you have let it read apps, screen awareness takes a picture every 3 seconds while you are active. After a minute with no input and nothing new, the interval grows to 30 seconds, or 60 on battery. Your next key or click brings it back within about a second.",
             "No picture is taken while the computer is locked, the display is off or an app Heliox never reads is in front. Where the system does not report input, such as KDE or sway on Wayland, the interval grows to 12 seconds.",
             id="screen-looks"),
        card("System schedules mean the same on all three systems",
             "Ask for once at a date and time, every so many minutes or hours, every day, chosen weekdays or one day of the month. The card says it in words: \"Every day at 9:00, run backup.cmd --full, without asking you each time.\" Heliox writes it for Task Scheduler, launchd or your crontab and reads it back to check it.",
             "A schedule the system cannot run exactly is refused with what it can do. The command is one program with its arguments; pipes, redirects and several commands go in a script file. A task Heliox does not recognise as its own is never replaced. Examples: [background jobs and schedules](/autonomous-workflows.html).",
             id="schedules"),
        card("A step that cannot be done is named",
             "The approval card says which step is left out and why, along with any later step that needs it. Only the other steps run, and the result and the receipt count the ones left out as not done.",
             id="left-out"),
        card("Triggers by description",
             "\"Delete the trigger that watches notes.txt\" works, and so do pausing one trigger, turning it on again and asking what it does. Heliox does not ask you for a generated name.",
             id="triggers"),
        card("An MCP server from the published package",
             "`uvx pilot-daemon mcp` runs the local MCP server on Windows, macOS and Linux. It starts no daemon and opens no port, and says so when Heliox is not running. `heliox-mcp` works as before. Set-up, tools and limits: [the local MCP server](/mcp-server-control-computer.html).",
             id="mcp"),
        card("Response times",
             "v0.18.0 publishes no new response times. These are the current figures.", SPEED_CONDITIONS, table(SPEED_ROWS), SPEED_NOTE, wide=True, id="conversation"),
        card("Download and install", "File links, sizes and checksums are on the [download page](/download.html).", table(INSTALL_ROWS), SIGNING, f"[All files for v{VERSION}]({DOWNLOADS}).", wide=True, id="install"),
        card("Upgrading from 0.17",
             ["When the app finds the 0.17.0 daemon it offers \"Update Heliox\". \"See what changes\" lists every package that will change and changes nothing. If the update fails, the previous version is put back.",
              "Heliox goes on reading what it read before: \"Every app except these\", with the list you had. The record gets one entry that says so. You can change the choice in Settings, Live companion.",
              "Choosing to read less deletes nothing. Names recorded earlier stay until you clear \"Activity timeline\" and \"Apps and windows Heliox noted\" in Your data.",
              "Tasks already in the system's scheduler keep running as they are. On Windows, one made by an earlier version is listed under \"Other scheduled tasks\" and is not replaced by a new task of the same name.",
              "\"Ask when unsure\" is on, the limit for a task's cost is off, and \"Sound output\" on Windows is Automatic.",
              "On macOS, Microphone, Accessibility and Screen Recording permissions may need to be turned off and on again."],
             wide=True, id="upgrading"),
        card("Known limits", KNOWN_LIMITS, status="Known limits", limit=True, wide=True, id="known-limits"),
        card("Sources",
             [f"[v{VERSION} release notes]({NOTES})", "[Changelog](/changelog.md)", "[Evidence and limitations](/proof.html)", "[Action catalog](/capabilities.json)", "[Machine-readable releases](/releases.json)", "[The previous release, 0.17](/release-0-17.html)"],
             wide=True, id="sources"),
    ],
}

RELEASE_017_PAGE = {
    "slug": "release-0-17",
    "crumb": "Release 0.17",
    "eyebrow": "Release v0.17.0 · 23 December 2026",
    "title": "What was new in Heliox OS 0.17",
    "version": "0.17.0",
    "note": "This page describes v0.17.0. The current release is v" + VERSION + ": [what is new in 0.18](/release-0-18.html).",
    "meta_title": "Heliox OS 0.17 | What was new, speed and known limits",
    "meta_description": "Heliox OS 0.17.0 (23 December 2026): talk in real time, a live companion, approval cards in plain sentences, clearer undo and the known limits at the time.",
    "lede": SENTENCE + " Version 0.17.0 lets you talk with it in real time and makes each approval card say what a step will do.",
    "strip": ["Version 0.17.0", "Released 23 December 2026", "Free, MIT-licensed"],
    "image": APPROVAL_IMAGE,
    "software": {
        "screenshot": {"@type": "ImageObject", "url": f"{SITE}/assets/v0.17/approval-card.webp", "caption": APPROVAL_IMAGE["caption"]},
    },
    "cards": [
        card("Talk with it in real time",
             "Heliox answers out loud as a conversation and stops talking when you start. Replies are written as sentences to be heard, and the planner plans the request you just made rather than earlier ones. An optional face beside the conversation moves its mouth with the voice; it is off by default.",
             SPEED_CONDITIONS, table(SPEED_ROWS), SPEED_NOTE, wide=True, id="conversation"),
        card("The live companion speaks up before you send a mistake",
             "Turn it on in Settings or say \"be my live companion\". While you type or speak it notices slips such as a weekday that does not match its date, a wrong sum, a doubled word, a pasted API key or a risky command, and says so at your next pause. It learns how long you pause mid-sentence.",
             "It never reads:",
             ["password fields", "Heliox's own window", "the apps on the \"Apps Heliox never reads\" list, which starts with 1Password, Bitwarden, KeePass, LastPass, Dashlane and Keychain Access and which you can edit in Settings"],
             f"Nothing it reads is logged, stored or sent. On the [Live Bench]({DOCS_017}/docs/LIVE_BENCH.md) (105 scripted scenarios, three simulated typists, 12 November 2026) it made 165 of 168 catches with no false alarm. Those are simulated people, not recordings of real sessions. Anyone can teach it a new slip with a [catch pack]({DOCS_017}/docs/LIVE_CATCHES.md).",
             wide=True, id="live-companion"),
        card("Approval cards say what each step will do",
             "The card shows what you asked above the steps. Each step says in one plain sentence what it will do, how much it touches and whether it can be undone. Three reviewers answer side by side in one strip: Clear, Flagged, Stopped or Did not run, with the reason. When a reviewer stopped the plan, Deny is the highlighted button.",
             id="approval-cards"),
        card("Speak a request, click to approve it",
             "A spoken request may ask for anything a typed one may. A step that voice alone may not run raises a card, and you approve it in the window with a click or the keyboard. With camera gestures turned on, a thumbs-up in front of the visible card also works. Heliox reads the card's first step aloud and ends with \"Press Approve on the screen to go ahead.\" A spoken \"yes\" approves nothing, and a spoken \"no\" denies.",
             "Steps that need administrator rights, create a system schedule, write somewhere the system runs by itself or reach a local network address stay refused for spoken requests.",
             id="spoken-requests"),
        card("Checks after actions, and an undo that says what it left",
             f"85 of the 106 actions that change something have an independent check afterwards, and 15 more are checked when a plan declares a check ([capabilities.json](/capabilities.json)). The undo card counts what it put back and names anything it could not, such as a file that stays. Every task that ran actions still leaves a signed receipt that `python -m pilot.workflows.task_receipts verify receipt.json` checks.",
             image("/assets/v0.17/undo-names-what-stays.webp", "Heliox OS after the request Undo that: 4 of 5 changes put back, and 1 could not be undone: launch-release.zip stays.", 960, 320, "The undo card, cropped from the production window with invented data."),
             wide=True, id="undo"),
        card("What is now enforced",
             ["A background job may do only what whoever started it could do directly. A trigger's stored steps obey whoever made the trigger, when it is made and at every fire.",
              "Code a model writes runs without a card only in the isolating container; anywhere else it asks or is refused. Shell commands, scripts and code outside the container ask every time.",
              "A write into a place the system runs by itself (start-up folders, the task scheduler, shell profiles, LaunchAgents, systemd units, the registry keys Windows starts programs from, and similar) asks every time, and the card says the system will run or load the file later.",
              "Heliox's own browser goes through the same address check as its HTTP requests. A local network address is reached only when you asked for it, and the card names it.",
              "A step's child process gets a cleaned environment.",
              "Before a protection is taken away, something is sent off the computer, Heliox starts watching or recording, or your data is cleared, the daemon asks you in its own dialog.",
              "A password or token inside a web address is taken out, and the request stops."],
             f"Details: [SECURITY_DESIGN.md]({DOCS_017}/docs/SECURITY_DESIGN.md) and the [security page](/whitepaper.html).", wide=True, id="enforced"),
        card("A dark window and a \"Speak aloud\" switch",
             "The window is dark by default, and its background moves only while something happens. \"Speak aloud\" (Settings, Voice) turns Heliox's speech off: everything stays on screen as text and no local voice is loaded.",
             id="new-look"),
        card("A Brain interface section that says what is not ready",
             "Works in software today: synthetic and recorded EEG, BrainFlow devices, observe-only decoding, and choosing one of a fixed set of reversible goals. Waits for a headset: any test on a person. The section records, uploads and signs up for nothing.",
             "More: [neural research and its limits](/neural-research.html).", status="Research only", limit=True, id="brain-interface"),
        card("First run",
             "Nothing is installed until you press \"Set up Heliox\". The screen lists each part with its size and source; the core takes about 450 MB on Windows, 430 MB on macOS and 530 MB on Linux once installed. A computer without Python 3.11 to 3.13 gets a private Python (about 110 to 160 MB) and the system's Python is left alone. A failure shows on screen with what to do and Retry.",
             "What automated tests prove on each system:",
             ["Linux: the .deb and the AppImage, each on a fresh Ubuntu 24.04, show the setup screen, set Heliox up and start its daemon. The .deb and .rpm install with only their declared dependencies on fresh Ubuntu 24.04 and 22.04 and Fedora 45.",
              "Windows: the installer installs silently, the environment is set up, the installed app starts its daemon and its page reaches it, and uninstalling removes the program. The setup button itself is not pressed in CI.",
              "macOS: the release job checks that the app and the disk images are built."], wide=True, id="first-run"),
        card("Current release and downloads",
             "[What is new in 0.18](/release-0-18.html) and the [download page](/download.html) have the current installers.",
             f"[All files for v0.17.0]({REPO}/releases/tag/v0.17.0) stay on GitHub.", id="install"),
        card("Upgrading from 0.16",
             ["When the app finds the 0.16.0 daemon it offers \"Update Heliox\". \"See what changes\" lists every package that will change, with its download size, and changes nothing. If the update fails, the previous version is put back.",
              "Schedules, recordings and triggers made with 0.16 keep running. A trigger whose stored steps you never approved on a card runs with the narrowest scope, and Heliox tells you once how to bring it back.",
              "The window is dark unless you chose light before; it no longer follows the system's theme.",
              "The local voice needs PyTorch below 2.16. If Heliox finds a newer one, the system voice speaks and Heliox says once how to repair it.",
              "\"Speak aloud\" is on. The live companion and the face stay off until you turn them on.",
              "On macOS, Microphone, Accessibility and Screen Recording permissions may need to be turned off and on again."],
             wide=True, id="upgrading"),
        card("Known limits", KNOWN_LIMITS_017, status="Known limits", limit=True, wide=True, id="known-limits"),
        card("Sources",
             [f"[v0.17.0 release notes]({DOCS_017}/docs/releases/v0.17.0.md)", "[Changelog](/changelog.md)", "[Evidence and limitations](/proof.html)", "[Action catalog](/capabilities.json)", "[Machine-readable releases](/releases.json)"],
             wide=True, id="sources"),
    ],
}

IDENTITY_PAGE = {
    "slug": "what-is-heliox-os",
    "crumb": "What it is",
    "eyebrow": "What Heliox OS is",
    "title": "What is Heliox OS?",
    "meta_title": "What is Heliox OS? The open-source AI desktop agent",
    "meta_description": "Heliox OS is a free desktop agent: say what you want done, see the plan, approve risky steps and undo changes. Not Heliox IDE, a gas mixture or a kernel.",
    "lede": SENTENCE + " You can type to it or talk to it and it answers out loud. With the live companion on, it speaks up the second before you send a mistake.",
    "strip": ["An application, not a kernel", "Windows, macOS, Linux", "Free, MIT-licensed", "Not Heliox IDE"],
    "note": f"Release answers checked on {RELEASED_TEXT}. The current benchmark snapshot is dated 26 October 2026 and is a separate record.",
    "cards": [
        card("What does Heliox OS do?", WHAT_IS,
             "It can take 162 kinds of action, among them files, applications, the browser, processes, packages, Git and mail ([full catalog](/capabilities.json)). What is available depends on your system, permissions and connected services.",
             ["Each step gets a permission tier and a risk score in code, and risky steps wait for you to press Approve.",
              "The approval card marks each step \"Can undo\" or \"Can't undo\".",
              "Every task that ran actions leaves a signed receipt.",
              "When a request fits several files, Heliox asks which one you mean.",
              "You bring the model: your own key, an existing Codex or Claude subscription, or a local model."],
             faq=True, wide=True, id="what-it-does"),
        card("Is Heliox OS the same product as Heliox IDE?", IDE_ANSWER, "Projects with similar names, such as Helios, HeliumOS and Helix, are not Heliox OS.", faq=True, id="heliox-ide"),
        card("Which operating systems does Heliox OS support?", SYSTEMS_ANSWER, faq=True, id="systems"),
        card("What does Heliox OS cost?", COST_ANSWER, "[Cost in detail](/cost.html).", faq=True, id="cost"),
        card("Is Heliox OS safe?", SAFE_ANSWER, "[How plans are checked, and what is refused](/whitepaper.html).", faq=True, id="safe"),
        card("Does Heliox OS work offline?", OFFLINE_ANSWER, faq=True, id="offline"),
        card("Can Heliox OS undo what it did?", UNDO_ANSWER, faq=True, id="undo"),
        card("Which apps can Heliox OS read by itself?", APPS_ANSWER, NEVER_READ + " [Privacy policy](/privacy.html).", faq=True, wide=True, id="which-apps"),
        card("What is the latest published Heliox OS installer version?", LATEST_ANSWER,
             [f"[Heliox OS v{VERSION} release and installers]({DOWNLOADS})", "[What is new in 0.18](/release-0-18.html)", "[Machine-readable release history](/releases.json)"], faq=True, wide=True, id="latest-release"),
        card(f"What is new in Heliox OS v{VERSION}?", NEW_ANSWER, f"[Release notes]({NOTES}).", faq=True, wide=True, id="whats-new"),
        card("What measured guarded-task latency does Heliox OS publish?",
             "The 26 October 2026 software benchmark measured 25.234 ms median, 26.930 ms p95, and 27.992 ms p99 across 100 ready-daemon CPU-status requests with zero model calls on Windows and Python 3.13.13. This is a local software-path measurement, not full-task, provider, browser, voice, camera, or human latency. It was taken with v0.16.0 and does not establish a performance improvement.",
             ["[Benchmark methodology and limitations](/proof.html)", "[Raw 26 October 2026 benchmark results](/benchmarks.json)"], faq=True, wide=True, id="latest-benchmarks"),
        card("Does Heliox OS assistance co-adaptation have evidence of improvement for real people?",
             "No. Heliox OS assistance co-adaptation is an opt-in desktop selection study. Published results cover simulated tuning families only, not proven improvement for real people. It adjusts presentation within user preferences and cannot authorize or execute actions. It is a software assistance feature, not a medical treatment.",
             "[Co-adaptation evidence](/proof.html#coadaptation).", faq=True, wide=True, id="co-adaptation"),
        card("What are the most important current Heliox OS limitations?", LIMITS_ANSWER, "[Known limits of v0.18.0](/release-0-18.html#known-limits).", status="Current limits", limit=True, faq=True, wide=True, id="limits"),
        card("Names and addresses",
             ["Name: Heliox OS", f"Website: [www.helioxos.dev]({SITE}/)", f"Source: [VyomKulshrestha/Heliox-OS]({REPO})", f"Current release: {VERSION}, {RELEASED_TEXT}", "License: MIT"], id="identifiers"),
        card("Read next",
             ["[Frequently asked questions](/faq.html)", "[Evidence and limitations](/proof.html)", "[Capability catalog](/capabilities.json)", "[Release metadata](/releases.json)"], id="read-next"),
    ],
}

COST_PAGE = {
    "slug": "cost",
    "crumb": "Cost",
    "eyebrow": "Cost",
    "title": "What does Heliox OS cost?",
    "meta_title": "What does Heliox OS cost? Free, with your own AI model",
    "meta_description": "Heliox OS is free and MIT-licensed, with no subscription. A cloud model key is billed by its provider at its own price; a local model has no request fee.",
    "lede": "Nothing. Heliox OS is free, MIT-licensed open-source software. What can cost money is the AI model you choose to connect, and that bill comes from the model's provider.",
    "strip": ["Heliox OS: $0", "No Heliox subscription", "No hosted plan announced"],
    "cards": [
        card("Is Heliox OS free?", COST_ANSWER, "The desktop app, the Python daemon, the action system, local records and the plugin framework are all under the MIT license.", faq=True, wide=True, id="free"),
        card("What does each choice cost?",
             "Heliox adds no charge to any of these. What you supply differs.",
             table([
                 ("Choice", "Heliox charges", "What you supply"),
                 ("Local model through Ollama or the built-in llama.cpp runner", "Nothing", "The model download, storage, memory, processor or graphics time, and electricity"),
                 ("Your own key: OpenAI, Gemini, Claude, OpenRouter or Meta", "Nothing", "The provider's usage charges at the provider's current price"),
                 ("Existing Codex or Claude subscription", "Nothing", "An eligible provider plan, sign-in through the official command-line tool, and that plan's quota"),
                 ("Kokoro or Pocket TTS voice", "Nothing", "The optional download, storage, processor time, and memory while it speaks"),
                 ("The operating system's own voice", "Nothing", "A compatible system voice"),
                 ("Voice, gesture or gaze input", "Nothing", "A compatible microphone or camera"),
                 ("EEG research", "Nothing", "Nothing extra for synthetic or recorded signals; a separately bought headset for live work"),
             ]), faq=True, wide=True, id="choices"),
        card("How much will a model key cost me?",
             "That is your provider's price, and it depends on the model and on how much you use it. This page does not estimate it, because Heliox does not control provider prices.",
             ["[OpenAI API pricing](https://openai.com/business/pricing/#api)", "[Anthropic pricing](https://claude.com/pricing)", "[Gemini API pricing](https://aistudio.google.com/docs/pricing)", "[OpenRouter model catalog](https://openrouter.ai/models)"],
             "Settings has a monthly budget, and you can set a limit for one task.", faq=True, id="model-key"),
        card("Can I see what a task has cost, and stop it at a limit?",
             "Yes. The plan and approval cards show what the request has spent on model calls so far. With a cloud provider you can set a limit in dollars for one task or for every task. At the limit the task pauses before its next model call and goes on only when you answer in the window.",
             "The card reads, for example, \"Spent so far: $0.035. No estimate yet.\" Once 5 earlier tasks with the same models and the same number of steps that call a model have finished, it adds the range those cost. The result shows the measured cost, and \"What did that task cost?\" gives the same figures.",
             ["The limit for every task is \"Ask before a task costs more than (USD)\" in Settings. It is off until you set it.",
              "A background job stops at the limit and says so.",
              "A local model has no charge to show, and a subscription counts against its own limits. For a model without a known price the card gives tokens.",
              "The line covers model calls only."], faq=True, wide=True, id="task-cost"),
        card("How do I use Heliox OS without paying anyone?",
             "Use a local model, a local or system voice, and no paid integrations. Electricity, internet, storage and hardware still cost what they cost.",
             "Built-in commands such as reminders, to-dos and sums need no model at all.", faq=True, id="zero-cost"),
        card("Is there a paid Heliox plan?",
             "No paid hosted Heliox plan or price has been announced. If one is introduced, this page must state the price, what is included, where the data goes and how it relates to the free core.",
             faq=True, wide=True, id="hosted"),
    ],
}


LINK = re.compile(r"\[([^\]]+)\]\(([^)]+)\)")


def all_pages() -> list[dict]:
    import sys

    return [FAQ_PAGE, RELEASE_PAGE, RELEASE_017_PAGE, IDENTITY_PAGE, COST_PAGE, *answer_pages_extra.build(sys.modules[__name__])]


PAGES = all_pages()


def twin(url: str) -> str:
    """Absolute URL of the Markdown version of a site path; other URLs are unchanged."""
    if not url.startswith("/"):
        return url
    path, _, anchor = url.partition("#")
    if path.endswith(".html") or path in TWINS:
        # Anchors name HTML ids, so an anchored link keeps the HTML page.
        if anchor:
            return SITE + url
        path = TWINS.get(path, path.removesuffix(".html") + ".md")
    return SITE + path + (f"#{anchor}" if anchor else "")


def inline_html(text: str) -> str:
    out = html.escape(text, quote=True)
    out = LINK.sub(r'<a href="\2">\1</a>', out)
    out = re.sub(r"`([^`]+)`", r"<code>\1</code>", out)
    return re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", out)


def inline_markdown(text: str) -> str:
    return LINK.sub(lambda match: f"[{match.group(1)}]({twin(match.group(2))})", text)


def block_html(block) -> str:
    if isinstance(block, str):
        return f"<p>{inline_html(block)}</p>"
    if isinstance(block, list):
        return "<ul>" + "".join(f"<li>{inline_html(item)}</li>" for item in block) + "</ul>"
    if "table" in block:
        head, *rows = block["table"]
        thead = "".join(f'<th scope="col">{inline_html(cell)}</th>' for cell in head)
        tbody = "".join(
            f'<tr><th scope="row">{inline_html(row[0])}</th>' + "".join(f"<td>{inline_html(cell)}</td>" for cell in row[1:]) + "</tr>"
            for row in rows
        )
        return f'<div class="table-wrap"><table><thead><tr>{thead}</tr></thead><tbody>{tbody}</tbody></table></div>'
    return (
        f'<figure><img src="{block["image"]}" alt="{html.escape(block["alt"], quote=True)}" width="{block["width"]}" '
        f'height="{block["height"]}" loading="lazy" decoding="async"><figcaption>{inline_html(block["caption"])}</figcaption></figure>'
    )


def block_markdown(block) -> str:
    if isinstance(block, str):
        return inline_markdown(block)
    if isinstance(block, list):
        return "\n".join(f"- {inline_markdown(item)}" for item in block)
    if "table" in block:
        head, *rows = block["table"]
        lines = ["| " + " | ".join(inline_markdown(cell) for cell in head) + " |", "|" + " --- |" * len(head)]
        lines += ["| " + " | ".join(inline_markdown(cell) for cell in row) + " |" for row in rows]
        return "\n".join(lines)
    return f'![{block["alt"]}]({SITE}{block["image"]})\n\n{block["caption"]}'


def canonical(page) -> str:
    return f"{SITE}/{page['slug']}.html"


def structured_data(page) -> dict:
    url = canonical(page)
    graph = [
        {
            "@type": page.get("type", "WebPage"),
            "@id": f"{url}#page",
            "url": url,
            "name": page["title"],
            "headline": page["title"],
            "description": page["meta_description"],
            "dateModified": page.get("updated", RELEASED),
            "inLanguage": "en",
            "isPartOf": {"@id": f"{SITE}/#website"},
            "about": {"@id": f"{SITE}/#software"},
            "breadcrumb": {"@id": f"{url}#breadcrumb"},
        },
        SOFTWARE | page.get("software", {}),
        {
            "@type": "BreadcrumbList",
            "@id": f"{url}#breadcrumb",
            "itemListElement": [
                {"@type": "ListItem", "position": 1, "name": "Heliox OS", "item": f"{SITE}/"},
                {"@type": "ListItem", "position": 2, "name": page["crumb"], "item": url},
            ],
        },
    ]
    if page.get("item_list"):
        graph.append(
            {
                "@type": "ItemList",
                "@id": f"{url}#list",
                "itemListOrder": "https://schema.org/ItemListUnordered",
                "itemListElement": [
                    {
                        "@type": "ListItem",
                        "position": position,
                        "item": {"@type": "SoftwareApplication", "name": name, "url": link, "operatingSystem": systems,
                                 "license": licence, "applicationCategory": "UtilitiesApplication"},
                    }
                    for position, (name, link, systems, licence) in enumerate(page["item_list"], 1)
                ],
            }
        )
    questions = [item for item in page["cards"] if item["faq"]]
    if questions:
        graph.append(
            {
                "@type": "FAQPage",
                "@id": f"{url}#faq",
                "mainEntity": [
                    {"@type": "Question", "name": item["title"], "acceptedAnswer": {"@type": "Answer", "text": item["blocks"][0]}}
                    for item in questions
                ],
            }
        )
    return {"@context": "https://schema.org", "@graph": graph}


def render_markdown(page) -> str:
    parts = [f"# {page['title']}", f"> {page['lede']}", f"Updated: {page.get('updated', RELEASED)}. Describes Heliox OS v{page.get('version', VERSION)}."]
    if page.get("note"):
        parts.append(inline_markdown(page["note"]))
    if page.get("image"):
        parts.append(block_markdown(page["image"]))
    if page["slug"] != "what-is-heliox-os":
        parts.append(DISAMBIGUATION)
    for item in page["cards"]:
        parts.append(f"## {item['title']}")
        parts += [block_markdown(block) for block in item["blocks"]]
    return "\n\n".join(parts) + "\n"


def render_html(page) -> str:
    esc = lambda value: html.escape(str(value), quote=True)
    url = canonical(page)
    slug = page["slug"]
    updated = page.get("updated", RELEASED)
    picture = page.get("image") or APPROVAL_IMAGE
    cards = []
    for item in page["cards"]:
        classes = "card" + (" wide" if item["wide"] else "") + (" limit" if item["limit"] else "")
        status = f'<div class="status">{esc(item["status"])}</div>' if item["status"] else ""
        body = "".join(block_html(block) for block in item["blocks"])
        cards.append(f'      <article class="{classes}" id="{item["id"]}">{status}<h2>{esc(item["title"])}</h2>{body}</article>')
    figure = f'    <div class="shot">{block_html(page["image"])}</div>\n'.replace(' loading="lazy"', "") if page.get("image") else ""
    note = f"    <p>{inline_html(page['note'])}</p>\n" if page.get("note") else ""
    data = json.dumps(structured_data(page), ensure_ascii=False, indent=2).replace("</", "<\\/")
    strip = "".join(f"<span>{esc(value)}</span>" for value in page["strip"])
    return f"""<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{esc(page['meta_title'])}</title>
  <meta name="description" content="{esc(page['meta_description'])}">
  <meta name="robots" content="index, follow, max-image-preview:large">
  <link rel="canonical" href="{url}">
  <link rel="alternate" type="text/markdown" href="{SITE}/{slug}.md">
  <link rel="describedby" href="{SITE}/llms.txt" type="text/plain">
  {site_links.social_tags(page['meta_title'], page['meta_description'], url, picture['image'], picture['alt'])}
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&amp;family=JetBrains+Mono:wght@500;700&amp;display=swap">
  <link rel="stylesheet" href="content-page.css">
  <script type="application/ld+json">
{data}
  </script>
</head>
<body>
  <nav class="site-nav" aria-label="Primary navigation"><div class="shell nav-inner"><a class="brand" href="/"><span>HELIOX</span> OS</a><div class="nav-links"><a href="/download.html">Download</a><a href="/release-0-18.html">Release 0.18</a><a href="/faq.html">FAQ</a><a href="/cost.html">Cost</a><a href="/proof.html">Evidence</a><a href="{REPO}">GitHub</a><a class="sponsor" href="https://github.com/sponsors/VyomKulshrestha">Sponsor</a></div></div></nav>
  <main class="shell">
    <div class="breadcrumb"><a href="/">Heliox OS</a> / {esc(page['crumb'])}</div>
    <header class="hero">
      <div class="eyebrow">{esc(page['eyebrow'])}</div>
      <h1>{esc(page['title'])}</h1>
      <p class="lede">{esc(page['lede'])}</p>
      <div class="truth-strip">{strip}</div>
    </header>
{note}{figure}    <section class="grid">
{chr(10).join(cards)}
    </section>
    <section class="cta"><div><h2>Download Heliox OS {VERSION}</h2><p>Free for Windows, macOS and Linux. The installers are not code-signed yet.</p></div><a href="/download.html">Get the installers</a></section>
  </main>
  <footer>{site_links.render()}<div class="shell footer-inner"><span>Heliox OS · MIT licensed · Updated <time datetime="{updated}">{RELEASED_TEXT}</time></span><span><a href="/{slug}.md">Markdown version</a> · <a href="/llms.txt">Agent index</a></span></div></footer>
</body>
</html>
"""


def validate() -> list[str]:
    """Return a message for every generated file that differs from its source."""
    errors = []
    for page in PAGES:
        for suffix, render in ((".html", render_html), (".md", render_markdown)):
            path = ROOT / f"{page['slug']}{suffix}"
            if not path.is_file() or path.read_text(encoding="utf-8") != render(page):
                errors.append(f"stale generated page: {path.name}")
        for item in page["cards"]:
            if item["faq"] and re.search(r"[`\[*]", item["blocks"][0]):
                errors.append(f"FAQ answer must be plain text: {item['title']}")
    return errors


def main() -> None:
    for page in PAGES:
        (ROOT / f"{page['slug']}.html").write_text(render_html(page), encoding="utf-8", newline="\n")
        (ROOT / f"{page['slug']}.md").write_text(render_markdown(page), encoding="utf-8", newline="\n")
    print(f"Generated {len(PAGES)} paired answer pages.")


if __name__ == "__main__":
    main()
