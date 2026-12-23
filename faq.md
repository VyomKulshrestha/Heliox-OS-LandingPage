# Heliox OS questions, answered

> Tell Heliox what you want done on your computer. It shows the plan, has it checked before it acts, and can put things back afterwards. These answers describe v0.17.0.

Updated: 2026-12-23. Describes Heliox OS v0.17.0.

Heliox OS is the desktop agent at helioxos.dev and VyomKulshrestha/Heliox-OS. It is a separate project from Heliox IDE and is unrelated to heliox helium-oxygen medical gas.

## What is Heliox OS?

Heliox OS is a free, open-source desktop agent for Windows, macOS and Linux. You tell it what you want done on your computer, by typing or talking. It shows the plan, has it checked before it acts, and can put things back afterwards. Despite its name it is an application, not an operating system or a kernel.

More: [what Heliox OS is and is not](https://www.helioxos.dev/what-is-heliox-os.md).

## Is Heliox OS the same product as Heliox IDE?

No. Heliox OS is the desktop agent at helioxos.dev and VyomKulshrestha/Heliox-OS. Heliox IDE is a different project. Heliox OS is also unrelated to heliox helium-oxygen medical gas.

## Is Heliox OS free? What does it cost?

Heliox OS is free and MIT-licensed, with no Heliox subscription. If you use your own model key, the provider bills you at its own price and Heliox adds nothing. A local model has no per-request charge and uses your computer's memory, storage and electricity.

More: [what costs money and what does not](https://www.helioxos.dev/cost.md).

## Is Heliox OS safe to use?

Heliox shows the plan before anything runs, and risky steps wait for you to press Approve. Up to three reviewers can look at a plan and stop it or ask for your approval; none can remove an approval a step needs. No software that acts on your computer is free of risk, so read the approval card, keep backups and do not run Heliox as administrator or root for ordinary work.

More: [approvals, reviewers, undo and what is refused](https://www.helioxos.dev/whitepaper.html.md).

## Does Heliox OS work offline?

Partly. With a local model (Ollama or the built-in llama.cpp runner), planning runs on your computer, and speech recognition and Heliox's own voices run there too. You need a network to download Heliox, its parts and the models, and for anything that is online by nature: cloud models, web pages, mail and other integrations.

## Which operating systems does Heliox OS support?

Heliox OS has installers for Windows 10 and 11, macOS 10.15 or later (Apple Silicon and Intel) and x86_64 Linux (.deb, .rpm and AppImage). Windows is the primary hardware-development platform. Microphone, camera and desktop permissions still need checking on your own computer.

Downloads and first-open warnings: [v0.17.0 release page](https://www.helioxos.dev/release-0-17.html#install).

## Why does Windows or macOS warn me when I open the installer?

Because the installers are not code-signed or notarised yet. On Windows, choose More info, then Run anyway; with Smart App Control on, Windows 11 blocks the app. On macOS 15 and later, open System Settings, Privacy & Security, and press Open Anyway.

The installers are not code-signed or notarised yet. `SHA256SUMS.txt` and the build attestations on the release show that a file is the one the release workflow built; they are not a code signature. [How to check a download](https://github.com/VyomKulshrestha/Heliox-OS/blob/v0.17.0/docs/RELEASE_SIGNING.md).

## What does Heliox OS download on the first run?

Nothing until you press "Set up Heliox". The screen lists each part with its size and source. The core takes about 450 MB on Windows, 430 MB on macOS and 530 MB on Linux once installed. A computer without Python 3.11 to 3.13 gets a private Python of about 110 to 160 MB, and the system's Python is left alone.

Details per system: [FIRST_RUN.md](https://github.com/VyomKulshrestha/Heliox-OS/blob/v0.17.0/docs/FIRST_RUN.md).

## Which AI models can Heliox OS use?

Your own key for OpenAI, Gemini, Claude, OpenRouter or Meta, an existing Codex or Claude subscription through the provider's official command-line tool, or a local model through Ollama or the built-in llama.cpp runner. OpenRouter accepts an exact catalog model ID, including DeepSeek models it currently lists.

Heliox does not copy provider login files, and a subscription's quota and terms stay with the provider. More: [using an existing AI subscription](https://www.helioxos.dev/subscription-models.md).

## Can I talk to Heliox OS, and how fast does it answer?

Yes. It answers out loud and stops talking when you start. From your last word to the first sound of its answer took 1.48 to 2.10 s (median, depending on the voice) and 2.00 to 4.33 s on the slowest turn, measured on 24 November 2026 on one laptop with synthetic questions, silent playback and Claude Haiku 5.5 as the talk model.

To keep everything on screen as text, turn off "Speak aloud" in Settings, Voice. The per-voice table is on the [v0.17.0 page](https://www.helioxos.dev/release-0-17.html#conversation).

## Can a spoken "yes" approve a step in Heliox OS?

No. A spoken request may ask for anything a typed one may, but a step that voice alone may not run raises a card that only a click or a typed confirmation in the window approves. A spoken "yes" approves nothing, and a spoken "no" denies. Administrator steps, system schedules, writes the system would run by itself and local network addresses stay refused for spoken requests.

## What does the Heliox live companion do?

It notices slips while you type or speak, such as a weekday that does not match its date, a wrong sum, a doubled word, a pasted API key or a risky command, and says so at your next pause. It is off until you turn it on. It never reads password fields, Heliox's own window or the apps on the "Apps Heliox never reads" list. Nothing it reads is logged, stored or sent.

The list starts with 1Password, Bitwarden, KeePass, LastPass, Dashlane and Keychain Access, and you can edit it in Settings. Say "be my live companion" to turn it on and "stop correcting me" to turn it off.

## Can Heliox OS undo what it did?

It can put back file, clipboard, environment-variable, volume and brightness changes that it recorded. The approval card marks each step "Can undo" or "Can't undo" before you approve. Undo leaves alone anything you changed since and names anything it could not put back. Messages, web form submissions, shell commands and package changes can never be undone.

Say "undo that" or press Undo on the finished task. Both open a preview, and the undo needs your click. It is worked out in code, never by a model, and is refused while a task runs. Copies stay on your computer and are pruned after 7 days by default.

## What is a signed task receipt?

A record Heliox writes after every task that ran at least one action: the request, each action and its target, whether you approved it, and the outcome. Parameters and outputs appear only as SHA-256 hashes. A receipt is signed with a key that belongs to your computer and carries the hash of the previous one, so a changed or missing receipt breaks the chain.

Check one with `python -m pilot.workflows.task_receipts verify receipt.json`. When no signing key can be stored, receipts are written unsigned and say so.

## What may a Heliox OS background job do?

Only what whoever started it could do directly. A trigger's stored steps obey whoever made the trigger, both when it is made and every time it fires. Shell commands and scripts ask every time in ordinary use, and background jobs may not run them by themselves.

The full rules: [SECURITY_DESIGN.md](https://github.com/VyomKulshrestha/Heliox-OS/blob/v0.17.0/docs/SECURITY_DESIGN.md).

## Does Heliox OS collect telemetry, and where are my keys stored?

Heliox has no first-party analytics and no automatic crash reporting. Logs and audit records stay on your computer. API keys go to Windows Credential Manager, macOS Keychain or a Secret Service keyring on Linux; if none is available, Heliox refuses to store them elsewhere.

A cloud model or integration you configure receives the context its task needs, under that provider's terms. More: [privacy policy](https://www.helioxos.dev/privacy.html.md).

## Does Heliox OS record what I do on my computer?

Only if you turn on the activity timeline, which is off by default. It records which app and window title were in front and when, never pixels or screen text, and skips password managers and private windows. It is deleted after 7 days by default.

Clipboard history is also off by default and stays in memory only. Settings, Your data lists every store with its size and a Clear button.

## Can my phone run tasks on my computer through Heliox OS?

Only if you turn on phone requests for a paired phone. A request waits on the computer until you press Run there. A fixed read-only list, such as system status, can be allowed to start at once. The phone can never approve or deny anything.

## What can I say to Heliox OS besides tasks?

Built-in commands are answered in code, without a model: "undo that", "what did you do today", "remind me tomorrow at 9 am to send the report", "add call the bank to my list", "tell me when Chrome closes", "what's 15 percent of 240" and "why is my computer slow". Press Ctrl+K or say "what can I say?" for the whole list.

In the 26 October 2026 benchmark all 91 command-guide examples were handled in code with zero model calls. That measures the control path, not speech recognition. See [voice control](https://www.helioxos.dev/voice-control.md).

## Can Heliox OS be controlled by brain signals?

Not as a validated product. In software it works with synthetic and recorded EEG and can read BrainFlow devices, decode in observe-only mode and choose one of a fixed set of reversible goals. Nothing has been tested with a live headset on a person, and physical control is turned off in code.

More: [neural research and its limits](https://www.helioxos.dev/neural-research.md).

## How do I update from Heliox OS 0.16 to 0.17?

Install v0.17.0 for your system. When the app finds the 0.16.0 daemon it offers "Update Heliox", and "See what changes" lists every package that will change with its download size. The update is all or nothing: if it fails, the previous version is put back. Schedules, recordings and triggers made with 0.16 keep running.

The window is now dark unless you chose light before. A trigger whose steps you never approved on a card runs with the narrowest scope, and Heliox tells you once how to bring it back. On macOS, Microphone, Accessibility and Screen Recording permissions may need to be turned off and on again. [All upgrade notes](https://github.com/VyomKulshrestha/Heliox-OS/blob/v0.17.0/docs/releases/v0.17.0.md).

## Heliox OS stays offline or does not connect. What should I check?

Confirm that first-run setup finished, look at the log at ~/.local/state/heliox-os/pilot.log, and make sure port 8785 is free.

## Heliox OS rejects my model key. What should I check?

Enter it again in Settings and confirm that the operating system's credential store is available. Heliox does not read keys from .env files.

## The microphone or camera does not work in Heliox OS. What should I check?

Give Heliox the operating-system permission, select the right device, and close other applications that are using it.

## Heliox OS cannot find an installed application. What should I do?

Use the application's installed display name. A missing or ambiguous match fails visibly instead of opening something else.

## An optional model on Windows reports missing DLLs. How do I fix it?

Install the Microsoft Visual C++ Redistributable, open a new terminal (or restart Windows if the error stays), then reinstall the optional part.

## Does Heliox OS assistance co-adaptation help real people?

That has not been shown. It is an opt-in study that changes presentation only, such as larger targets or a confirmation step, and can never approve or run an action. Published results use simulated people.

It is a software feature, unrelated to heliox medical gas. [Evidence](https://www.helioxos.dev/proof.html#coadaptation).

## What are the known limits of Heliox OS?

The installers are not code-signed yet, so Windows and macOS warn before the first open. 6 of the 106 actions that change something have no independent check afterwards. Response times were measured with synthetic questions on one laptop. The Brain interface has not been tested with a live headset on a person. Hardware features need checking on your device, and model behavior, availability, quotas and prices belong to the model provider.

The full list is on the [v0.17.0 page](https://www.helioxos.dev/release-0-17.html#known-limits).

## How does Heliox OS compare with other tools?

It depends on the job. The comparison pages say what each tool documents, link to the source and say when another tool or a plain script is the better choice.

- [Heliox OS and Copilot on Windows](https://www.helioxos.dev/heliox-vs-windows-copilot.md)
- [Heliox OS and Open Interpreter](https://www.helioxos.dev/heliox-vs-open-interpreter.md)
- [Heliox OS and scripts, macros or RPA](https://www.helioxos.dev/heliox-vs-traditional-automation.md)
