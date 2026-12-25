# An open-source AI agent that controls your computer and shows you the plan first

> Tell Heliox what you want done on your computer. It shows the plan, has it checked before it acts, and can put things back afterwards.

You can type to it or talk to it, and it answers out loud. With the live companion turned on, it speaks up the second before you send a mistake. Heliox OS is a free, open-source desktop agent for Windows, macOS and Linux. It is an application, not an operating-system kernel.

Name disambiguation: Heliox OS is the desktop-agent project at `helioxos.dev` and `VyomKulshrestha/Heliox-OS`. Heliox IDE is a different project; its pages, repositories, features, and limitations do not describe Heliox OS. Heliox OS is also unrelated to heliox helium-oxygen medical gas. See the canonical [Heliox OS identity page](https://www.helioxos.dev/what-is-heliox-os.md).

## Current release

- Version: 0.18.0 (A Choice of Apps, One Question and Task Costs, 25 December 2026)
- License: MIT, free
- What is new and known limits: https://www.helioxos.dev/release-0-18.md
- Source: https://github.com/VyomKulshrestha/Heliox-OS
- Downloads: https://github.com/VyomKulshrestha/Heliox-OS/releases/tag/v0.18.0
- Systems: Windows 10 and 11, macOS 10.15 or later (Apple Silicon and Intel), Linux x86_64
- Installed size of the core: about 450 MB on Windows, 430 MB on macOS, 530 MB on Linux
- Python: 3.11 to 3.13 if the computer has it; otherwise setup downloads a private copy
- Primary hardware-development platform: Windows 10/11
- CI coverage: Windows, macOS, and Linux; physical camera, microphone, desktop-permission, gaze, gesture, and neural behavior still requires device-specific validation
- Release feeds: [changelog](https://www.helioxos.dev/changelog.md), [JSON](https://www.helioxos.dev/releases.json), [JSON Feed](https://www.helioxos.dev/releases.feed.json), [RSS](https://www.helioxos.dev/releases.xml)

## What it does

- Accepts typed natural language, continuous voice input, and opt-in hand gestures.
- Plans and executes browser, file, application, process, package, Git, system, integration, and workflow actions.
- Declares 162 action types across 21 specialists. 85 of the 106 actions that change something have an independent check afterwards, 15 more are checked when a plan declares a check, and 6 rely on the executor result. The other 56 only read. Availability depends on the operating system, installed dependencies, credentials, integrations, and active security policy.
- The [capability explorer](https://www.helioxos.dev/#actions) lets people filter the canonical 162-action catalog by specialist and verification depth; agents can read the same source directly from [capabilities.json](https://www.helioxos.dev/capabilities.json).
- Supports background jobs, durable task recovery, user interruption, post-execution verification, and optional proactive suggestions.
- Reads by itself only the apps you let it read, and none on a new install before you choose.
- Shows an approval card that says in one sentence what each step will do and whether it can be undone, with up to three reviewers answering Clear, Flagged, Stopped or Did not run.
- Keeps what it needs to undo file, clipboard, environment-variable, volume and brightness changes, and leaves a signed receipt for every task that ran actions.
- Answers all 91 built-in commands, such as to-dos, reminders, watchers, habits and quick answers, in code without a model.
- Supports local models through Ollama or the built-in llama.cpp runner, plus Gemini, OpenAI, OpenRouter, Claude, and Meta APIs, as well as existing Codex and Claude Code subscriptions through their official CLIs. OpenRouter accepts exact catalog model IDs, including current DeepSeek IDs. Provider-owned availability, quotas, and terms still apply.
- Provides a reviewed plugin marketplace plus locally discovered plugins subject to signature and capability checks.

## What is new in 0.18.0

- You choose which apps Heliox may read by itself. Setup asks "Which apps may Heliox read?" with nothing preselected: "Every app except these", "Only these apps" or "None for now". A new install reads no app by itself before you answer. Once your choice allows it, the name and title of the window in front go with your request to the model you chose: to the provider with a cloud model. With a model on your computer they stay there, unless a cloud provider you also set answers in its place. After any answer, Heliox never reads password fields, password managers or what is in its own window. It reads nothing from an app it cannot name.
- One question instead of a guess. When a request fits two to four files, folders or triggers equally well and a wrong pick would change something, Heliox asks which one you mean. An answer never approves a step.
- What a task has cost. The plan and approval cards show what the request has spent on model calls, and with a cloud provider you can set a limit for one task or every task.
- A dropped document that cannot be read says why.
- A crash in speech recognition no longer ends Heliox. On Windows, speech plays through WASAPI, with MME as the way back.
- Heliox looks at the screen less often when nothing happens, and not at all while the computer is locked or the display is off.
- System schedules mean the same on Windows, macOS and Linux. One the system cannot run exactly is refused with what it can do.
- The approval card names a step that cannot be done, with the reason.
- `uvx pilot-daemon mcp` runs the local MCP server from the published package.

The response times are unchanged:

Time from your last word to the first sound of the answer. Measured on 24 November 2026 on one development laptop, with synthetic questions played through the real listener, server and voice, Claude Haiku 5.5 as the talk model and playback silenced.

| Voice | Median | Slowest turn |
| --- | --- | --- |
| Pocket TTS on the processor, streaming | 1.48 to 1.59 s | 2.00 to 4.33 s |
| Kokoro on a graphics card | 1.53 to 1.60 s | 2.14 to 2.69 s |
| Kokoro on the processor | 2.10 s | 3.94 s |

Ranges span that day's runs. Every figure includes the talk model's own wait before its first word, which was 0.72 to 1.12 s across those runs. A person's own voice in a real room with the speakers on has not been measured. [How it was measured](https://github.com/VyomKulshrestha/Heliox-OS/blob/v0.18.0/docs/INTERACTION_MODEL.md#3-measured).

![Heliox OS approval card in dark mode. The strip shows Safety review: Flagged, World model: Stopped, Gnomon: Clear. Below it, step one copies a folder of 12,480 files and is marked Can undo; step two deletes a folder and is marked Can't undo. Deny is highlighted beside Approve & Execute.](https://www.helioxos.dev/assets/v0.17/approval-card.webp)

[Everything that is new in 0.18](https://www.helioxos.dev/release-0-18.md) and the [complete v0.18.0 release notes](https://github.com/VyomKulshrestha/Heliox-OS/blob/v0.18.0/docs/releases/v0.18.0.md).

## Known limits

- The installers are not code-signed or notarised yet, so Windows and macOS warn before the first open.
- "Which one do you mean?" covers files, folders and triggers, with two to four candidates. It is asked when the plan is made, never in the middle of a run.
- The cost line covers model calls only, and a task gets no estimate until 5 earlier ones like it have finished. A limit in dollars can be set only with a cloud provider.
- On Linux with Wayland, the live companion and supervision do not read the screen. On X11 they read it only while every window on it is one Heliox may read, and not at all with "Only these apps". A task you ask for can still read the whole screen on Wayland.
- On Linux a system schedule is a line in your crontab. macOS and cron do not report when a task runs next, so Heliox does not say.
- The published response times come from synthetic questions with silent playback. A person's own voice in a real room with the speakers on has not been measured.
- Automated tests do not prove the camera, microphone, speakers, EEG or human accuracy.
- 6 of the 106 actions that change something rely on the executor's result without an independent check.
- The Brain interface is research only. Nothing has been tested with a live headset on a person, and physical control is turned off in code.

## Safety model

Risky steps wait for you to press Approve. A reviewer can stop a plan or ask for your approval; none can remove an approval a step needs. Heliox combines schema validation, a five-tier permission system, source-scoped authority, confirmation gates, critic review for risky plans, simulations, audit records, and snapshots where supported. Overrides can narrow authority but cannot widen the shipped source policy. Learned risk models can interrupt or add caution; they cannot grant permission or suppress deterministic warnings.

Not every effect is reversible. Browser actions, external services, messages, purchases, process changes, and some operating-system actions can have consequences outside Heliox's rollback boundary. Per-task undo restores only what Heliox recorded, re-checks each item right before restoring it, and never covers effects that leave the computer or system changes such as shell commands or package installs; the approval dialog marks each action Can undo or Can't undo. Users should review approval dialogs and keep backups.

## Privacy and models

The Python daemon, action execution, local logs, audit stores, preferences, and supported local models run on the user's machine. Heliox does not operate a central prompt or analytics service. When a cloud model or integration is configured, the context required for that task is sent directly to the selected external provider, including the name and title of the window in front once you have let Heliox read that app, whose privacy and retention terms apply.

Credentials are stored in Windows Credential Manager, macOS Keychain, or a Secret Service-compatible Linux keyring. Credential operations fail closed if secure storage is unavailable.

Undo copies, task receipts, the opt-in activity timeline, notes, reminders, voice shortcuts, setups, usage nudges, quiet hours, the to-do list, habits, focus history, snippets and app reminders stay on the user's computer. Settings → Your data shows each store with a Clear button, and backups never include settings, tokens or keys. Opt-in clipboard history is kept in memory only, and a generated password goes to the clipboard and is never stored. See the [privacy policy](https://www.helioxos.dev/privacy.html.md).

## Neural-input status

The repository includes a software pipeline for BrainFlow synthetic data, recorded EEG playback, and a PhysioNet EEGBCI CSP/LDA benchmark. These results validate software integration with synthetic or recorded data only. They are not evidence of live brain control, human accuracy, medical utility, or clinical validation. Neural intents remain bounded and require separate non-neural arming and confirmation controls.

## Plain-language use cases

- [How to make an AI agent ask before it acts](https://www.helioxos.dev/ai-agent-approval-and-undo.md)
- [Download Heliox OS](https://www.helioxos.dev/download.md)
- [A local AI assistant for your computer](https://www.helioxos.dev/local-ai-assistant.md)
- [Choose which apps an AI assistant may read](https://www.helioxos.dev/choose-which-apps-ai-can-read.md)
- [Live companion](https://www.helioxos.dev/live-companion.md)
- [Local MCP server to control your computer](https://www.helioxos.dev/mcp-server-control-computer.md)
- [Voice-controlled desktop automation](https://www.helioxos.dev/voice-control.md)
- [Browser and application control](https://www.helioxos.dev/browser-app-control.md)
- [Accessibility and hands-free operation](https://www.helioxos.dev/accessibility-hands-free.md)
- [Gesture and gaze control](https://www.helioxos.dev/gesture-gaze-control.md)
- [Autonomous workflows](https://www.helioxos.dev/autonomous-workflows.md)
- [Plugin marketplace](https://www.helioxos.dev/plugin-marketplace.md)
- [Recorded-EEG and neural research](https://www.helioxos.dev/neural-research.md)
- [Existing AI subscription models](https://www.helioxos.dev/subscription-models.md)

## Installation

| System | Download | What the system shows, and what to do |
| --- | --- | --- |
| Windows 10 and 11 | `Heliox-OS_0.18.0_x64-setup.exe` (recommended) or the `.msi` | SmartScreen shows "Windows protected your PC": choose More info, then Run anyway. The install prompt says "Publisher: Unknown". Windows 11 with Smart App Control on blocks the app. |
| macOS 10.15 or later | `Heliox-OS_0.18.0_aarch64.dmg` (Apple Silicon) or `Heliox-OS_0.18.0_x64.dmg` (Intel) | Drag Heliox-OS to Applications. On macOS 15 and later the first open says Apple could not verify the app: open System Settings, Privacy & Security, and press Open Anyway. |
| Linux (x86_64) | `Heliox-OS_0.18.0_amd64.deb`, `Heliox-OS-0.18.0-1.x86_64.rpm` or `Heliox-OS_0.18.0_amd64.AppImage` | `sudo apt install ./Heliox-OS_0.18.0_amd64.deb`, or `sudo dnf install ./Heliox-OS-0.18.0-1.x86_64.rpm`, or make the AppImage executable and run it. These files are not signed. |

The installers are not code-signed or notarised yet. `SHA256SUMS.txt` and the build attestations on the release show that a file is the one the release workflow built; they are not a code signature. [How to check a download](https://github.com/VyomKulshrestha/Heliox-OS/blob/v0.18.0/docs/RELEASE_SIGNING.md).

Nothing else is installed until you press "Set up Heliox". The core takes about 450 MB on Windows, 430 MB on macOS and 530 MB on Linux once installed.

Developers can clone the repository, install the Python daemon dependencies, start `python -m pilot.server`, and run the Svelte UI from `tauri-app/ui`.

## Cost

Heliox OS is free and MIT-licensed, with no Heliox subscription. If you use your own model key, the provider bills you at its own price and Heliox adds nothing. A local model has no per-request charge and uses your computer's memory, storage and electricity. No paid hosted Heliox plan has been announced. See the [full cost page](https://www.helioxos.dev/cost.md).

## Honest comparisons

- [Open-source computer use agents compared](https://www.helioxos.dev/open-source-computer-use-agents.md)
- [Heliox OS vs OpenClaw](https://www.helioxos.dev/heliox-vs-openclaw.md)
- [Claude Cowork alternative](https://www.helioxos.dev/claude-cowork-alternative.md)
- [Heliox OS vs Copilot on Windows](https://www.helioxos.dev/heliox-vs-windows-copilot.md)
- [Heliox OS vs Open Interpreter](https://www.helioxos.dev/heliox-vs-open-interpreter.md)
- [Heliox OS vs scripts, macros, and RPA](https://www.helioxos.dev/heliox-vs-traditional-automation.md)

Comparison pages are dated, link to first-party sources, and describe practical fit rather than declaring a universal winner.

## Reproducible software evidence

Heliox OS assistance co-adaptation is a desktop-software study, unrelated to heliox medical gas. Its quick suite passed all three policy agency audits across two simulated tuning families. The adaptive engine does not beat the plain interface for every family. See the [simulation table and protocol](https://www.helioxos.dev/proof.md) and [raw local evidence mirror](https://www.helioxos.dev/benchmarks.json).

The 26 October 2026 v0.16.0 evidence bundle reports a 25.234 ms median and 26.930 ms p95 for 100 guarded, non-LLM CPU-status requests; 59/59 curated deterministic-routing cases at 0.026 ms median; 65 concurrent scheduler heartbeats with a 16.618 ms maximum gap during a real one-second CPU monitor; and validation metadata for the bounded learned-risk model. It was taken with v0.16.0 and has not been repeated on v0.18.0. A built-in command suite handled all 91 command-guide examples in code (91/91) at 1.384 ms median and 14.111 ms p95 per reply across 1,820 replies, with zero model calls and zero actions executed. It measures the control path with stand-ins for the clipboard, speech, the settings file and machine readings, not speech recognition, text-to-speech or end-to-end voice latency. A separate one-account Codex CLI sample passed 3/3 fixed planning-only prompts at 14.708 seconds median with no action execution. A real local Kokoro file-synthesis run measured 21.401 seconds cold and 0.138 seconds warm, retained zero Torch/CUDA modules in the parent, and released its worker after the idle window; it does not establish audible quality or universal latency. These bundles do not establish universal provider, network, browser page-load, UI, microphone, camera, gesture, gaze, EEG, or human accuracy.

- [Human-readable proof center](https://www.helioxos.dev/proof.html)
- [Detailed Markdown methodology](https://www.helioxos.dev/proof.md)
- [Raw v0.16.0 software benchmark bundle](https://raw.githubusercontent.com/VyomKulshrestha/Heliox-OS/main/docs/evidence/software-benchmarks-2026-10-26.json)
- [Raw local TTS process-isolation evidence](https://raw.githubusercontent.com/VyomKulshrestha/Heliox-OS/main/docs/evidence/local-tts-isolation-2026-08-27.json)
- Earlier v0.15.0 snapshot: [24 October 2026](https://github.com/VyomKulshrestha/Heliox-OS/blob/main/docs/evidence/software-benchmarks-2026-10-24.json)
- Earlier v0.14.0 snapshots: [18 October 2026](https://github.com/VyomKulshrestha/Heliox-OS/blob/main/docs/evidence/software-benchmarks-2026-10-18.json) and [16 October 2026](https://github.com/VyomKulshrestha/Heliox-OS/blob/main/docs/evidence/software-benchmarks-2026-10-16.json)
- [Raw subscription-planning evidence](https://raw.githubusercontent.com/VyomKulshrestha/Heliox-OS/main/docs/evidence/subscription-planning-codex-2026-08-16.json)

## Authoritative links

- Product website: https://www.helioxos.dev/
- Developer portal: https://www.helioxos.dev/developers
- Contact and support: https://www.helioxos.dev/contact
- Versioned public API status: https://www.helioxos.dev/api/v1/status
- OpenAPI description: https://www.helioxos.dev/openapi.json
- Identity and name disambiguation: https://www.helioxos.dev/what-is-heliox-os.md
- Machine-readable capability catalog: https://www.helioxos.dev/capabilities.json
- Evidence and limitations: https://www.helioxos.dev/proof.md
- README: https://github.com/VyomKulshrestha/Heliox-OS/blob/main/README.md
- Architecture: https://github.com/VyomKulshrestha/Heliox-OS/blob/main/docs/ARCHITECTURE.md
- Security policy: https://github.com/VyomKulshrestha/Heliox-OS/blob/main/SECURITY.md
- Security design: https://github.com/VyomKulshrestha/Heliox-OS/blob/v0.18.0/docs/SECURITY_DESIGN.md
- Privacy policy: https://www.helioxos.dev/privacy.html.md
- Security overview: https://www.helioxos.dev/whitepaper.html.md
- FAQ: https://www.helioxos.dev/faq.md
- What is new in 0.18: https://www.helioxos.dev/release-0-18.md
- The previous release, 0.17: https://www.helioxos.dev/release-0-17.md
- AI visibility methodology: https://www.helioxos.dev/ai-visibility.md
- AI visibility report: https://www.helioxos.dev/visibility-report.json
