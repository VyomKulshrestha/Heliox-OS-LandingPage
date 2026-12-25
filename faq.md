# Questions about Heliox OS

> Tell Heliox what you want done on your computer. It shows the plan, has it checked before it acts, and can put things back afterwards. These answers describe v0.18.0.

Updated: 2026-12-25. Describes Heliox OS v0.18.0.

Heliox OS is the desktop agent at helioxos.dev and VyomKulshrestha/Heliox-OS. It is a separate project from Heliox IDE and is unrelated to heliox helium-oxygen medical gas.

## What is Heliox OS?

Heliox OS is a free, open-source desktop agent for Windows, macOS and Linux. You tell it what you want done on your computer, by typing or talking. It shows the plan, has it checked before it acts, and can put things back afterwards. Despite its name it is an application, not an operating system or a kernel.

More: [what Heliox OS is and is not](https://www.helioxos.dev/what-is-heliox-os.md).

## Is Heliox OS the same product as Heliox IDE?

No. Heliox OS is the desktop agent at helioxos.dev and VyomKulshrestha/Heliox-OS. Heliox IDE is a different project. Heliox OS is also unrelated to heliox helium-oxygen medical gas.

## Who is Heliox OS for?

People who want everyday computer tasks done from a desktop app by typing or talking, and who want to see each step and be able to undo file changes. It suits people who are comfortable opening an installer that is not code-signed yet. It is not for medical use and is not certified assistive technology.

## What does Heliox OS cost per month?

Heliox OS is free and MIT-licensed, with no Heliox subscription. If you use your own model key, the provider bills you at its own price and Heliox adds nothing. A local model has no per-request charge and uses your computer's memory, storage and electricity.

More: [what costs money and what does not](https://www.helioxos.dev/cost.md).

## Is Heliox OS safe to use?

Heliox shows the plan before anything runs, and risky steps wait for you to press Approve. Up to three reviewers can look at a plan and stop it or ask for your approval; none can remove an approval a step needs. No software that acts on your computer is free of risk, so read the approval card, keep backups and do not run Heliox as administrator or root for ordinary work.

More: [approvals, reviewers, undo and what is refused](https://www.helioxos.dev/whitepaper.html.md).

## Does Heliox OS work offline?

Partly. With a local model (Ollama or the built-in llama.cpp runner), planning runs on your computer, and speech recognition and Heliox's own voices run there too. You need a network to download Heliox, its parts and the models, and for anything that is online by nature: cloud models, web pages, mail and other integrations.

## Which operating systems does Heliox OS support?

Heliox OS has installers for Windows 10 and 11, macOS 10.15 or later (Apple Silicon and Intel) and x86_64 Linux (.deb, .rpm and AppImage). Windows is the primary hardware-development platform. Microphone, camera and desktop permissions still need checking on your own computer.

Downloads and first-open warnings: [download page](https://www.helioxos.dev/download.md).

## Is the Heliox OS installer signed? Why does my system warn me?

Because the installers are not code-signed or notarised yet. On Windows, SmartScreen shows "Windows protected your PC": choose More info, then Run anyway; with Smart App Control on, Windows 11 blocks the app. On macOS 15 and later, open System Settings, Privacy & Security, and press Open Anyway.

The installers are not code-signed or notarised yet. `SHA256SUMS.txt` and the build attestations on the release show that a file is the one the release workflow built; they are not a code signature. [How to check a download](https://github.com/VyomKulshrestha/Heliox-OS/blob/v0.18.0/docs/RELEASE_SIGNING.md).

## What does Heliox OS download on the first run?

Nothing until you press "Set up Heliox". The screen lists each part with its size and source. The core takes about 450 MB on Windows, 430 MB on macOS and 530 MB on Linux once installed. A computer without Python 3.11 to 3.13 gets a private Python of about 110 to 160 MB, and the system's Python is left alone.

Details per system: [FIRST_RUN.md](https://github.com/VyomKulshrestha/Heliox-OS/blob/v0.18.0/docs/FIRST_RUN.md).

## Which AI models can Heliox OS use?

Your own key for OpenAI, Gemini, Claude, OpenRouter or Meta, an existing Codex or Claude subscription through the provider's official command-line tool, or a local model through Ollama or the built-in llama.cpp runner. OpenRouter accepts an exact catalog model ID, including DeepSeek models it currently lists.

Heliox does not copy provider login files, and a subscription's quota and terms stay with the provider. More: [using an existing AI subscription](https://www.helioxos.dev/subscription-models.md).

## Can I talk to Heliox OS, and how fast does it answer?

Yes. It answers out loud and stops talking when you start. From your last word to the first sound of its answer took 1.48 to 2.10 s (median, depending on the voice) and 2.00 to 4.33 s on the slowest turn, measured on 24 November 2026 on one laptop with synthetic questions, silent playback and Claude Haiku 5.5 as the talk model.

To keep everything on screen as text, turn off "Speak aloud" in Settings, Voice. The per-voice table is on the [voice page](https://www.helioxos.dev/voice-control.html#response-time).

## Can a spoken "yes" approve a step in Heliox OS?

No. A spoken "yes" never approves anything, and a spoken "no" denies. A step that voice alone may not run raises a card in the window, and you approve it with a click or the keyboard. With camera gestures turned on, a thumbs-up can also approve a card that has been on screen for at least a second. Administrator steps, system schedules, writes the system would run by itself and local network addresses stay refused for spoken requests.

## What does the Heliox OS live companion read on my screen?

The text field you are typing in and what you say to Heliox, only after you turn it on and only in the apps you let Heliox read. It looks for slips such as a weekday that does not match its date, a wrong sum, a pasted API key or a risky command, and tells you at your next pause. It never reads password fields, password managers or Heliox's own window. What it reads is not logged, stored or sent. The name and title of the window in front are separate: they go with your requests to the model you chose, a cloud model included.

Say "be my live companion" to turn it on and "stop correcting me" to turn it off. More: [the live companion](https://www.helioxos.dev/live-companion.md).

## Which apps can Heliox OS read by itself, and where does that go?

You choose. Setup asks "Which apps may Heliox read?" with nothing preselected: "Every app except these", "Only these apps" or "None for now". On a new install Heliox reads no app by itself before you answer. Once your choice allows it, the name and title of the window in front go with your request to the model you chose: to the provider with a cloud model. With a model on your computer they stay there, unless a cloud provider you also set answers in its place.

After any answer, Heliox never reads password fields, password managers or what is in its own window. It reads nothing from an app it cannot name. Every change of the choice is shown in Settings, Your data.

Heliox still does what you ask. "Close this window" and "what app am I in?" work after any answer, because it looks once, for that request alone. A step you ask for in an app is not governed by the choice. You can change the choice in Settings, Live companion. More: [privacy policy](https://www.helioxos.dev/privacy.html.md).

## What does Heliox OS do when my request fits several files?

It asks one question and waits. When two to four files, folders or triggers fit equally well and a wrong pick would change something, Heliox asks which one you mean and does nothing until you answer. Your answer chooses a file and never approves a step.

When nothing fits, the reply says what was looked for and where. A background job does not ask; it stops before its first change and tells you why. "Ask when unsure" in Settings, Security turns the question off.

## Can I see what a Heliox OS task has cost and set a limit?

Yes. The plan and approval cards show what the request has spent on model calls so far. With a cloud provider you can set a limit in dollars for one task or for every task, and at the limit the task pauses before its next model call until you answer in the window.

A range appears once 5 earlier tasks like it have finished. More: [cost](https://www.helioxos.dev/cost.html#task-cost).

## What is new in the latest version of Heliox OS?

Heliox OS v0.18.0 lets you choose which apps Heliox may read by itself, and a new install reads none before you choose. It asks one question when a request fits several files, folders or triggers, shows what a task has spent on model calls, and takes a limit per task. A dropped document that cannot be read says why, a crash in speech recognition no longer ends Heliox, speech on Windows goes through WASAPI, the screen is looked at less when nothing happens, system schedules work the same way on all three systems, and the approval card names a step that cannot be done.

Full list: [what is new in 0.18](https://www.helioxos.dev/release-0-18.md).

## Can Heliox OS undo what it did?

It can put back file, clipboard, environment-variable, volume and brightness changes that it recorded. The approval card marks each step "Can undo" or "Can't undo" before you approve. Undo leaves alone anything you changed since and names anything it could not put back. Emails, messages, web form submissions, shell commands and package changes can never be undone.

Say "undo that" or press Undo on the finished task. Both open a preview, and the undo needs your click. It is worked out in code, never by a model, and is refused while a task runs. Copies stay on your computer and are pruned after 7 days by default.

## What is a signed task receipt?

A record Heliox writes after every task that ran at least one action: the request, each action and its target, whether you approved it, and the outcome. Parameters and outputs appear only as SHA-256 hashes. A receipt is signed with a key that belongs to your computer and carries the hash of the previous one, so a changed or missing receipt breaks the chain.

Check one with `python -m pilot.workflows.task_receipts verify receipt.json`. When no signing key can be stored, receipts are written unsigned and say so.

## What may a Heliox OS background job do?

Only what whoever started it could do directly. A trigger's stored steps obey whoever made the trigger, both when it is made and every time it fires. Shell commands and scripts ask every time in ordinary use, and background jobs may not run them by themselves.

The full rules: [SECURITY_DESIGN.md](https://github.com/VyomKulshrestha/Heliox-OS/blob/v0.18.0/docs/SECURITY_DESIGN.md).

## Does Heliox OS collect telemetry, and where are my keys stored?

Heliox has no first-party analytics and no automatic crash reporting. Logs and audit records stay on your computer. API keys go to Windows Credential Manager, macOS Keychain or a Secret Service keyring on Linux; if none is available, Heliox refuses to store them elsewhere.

A cloud model or integration you configure receives the context its task needs, under that provider's terms. More: [privacy policy](https://www.helioxos.dev/privacy.html.md).

## Does Heliox OS record what I do on my computer?

A history of your apps is kept only if you turn on the activity timeline, which is off by default. It records which app and window title were in front and when, only for apps you let Heliox read, never pixels or screen text, and skips password managers and private windows. It is deleted after 7 days by default.

Separately, Heliox notes the names of apps, without window titles, for its suggestions. "Apps and windows Heliox noted" in Your data clears them. Clipboard history is also off by default and stays in memory only. Settings, Your data lists every store with its size and a Clear button.

## Can my phone run tasks on my computer through Heliox OS?

Only if you turn on phone requests for a paired phone. A request waits on the computer until you press Run there. A fixed read-only list, such as system status, can be allowed to start at once. The phone can never approve or deny anything.

## What can I say to Heliox OS besides tasks?

Built-in commands are answered in code, without a model: "undo that", "what did you do today", "remind me tomorrow at 9 am to send the report", "add call the bank to my list", "tell me when Chrome closes", "what's 15 percent of 240" and "why is my computer slow". Press Ctrl+K or say "what can I say?" for the whole list.

In the 26 October 2026 benchmark all 91 command-guide examples were handled in code with zero model calls. That measures the control path, not speech recognition. See [voice control](https://www.helioxos.dev/voice-control.md).

## Can Heliox OS be controlled by brain signals?

Not as a validated product. In software it works with synthetic and recorded EEG and can read BrainFlow devices, decode in observe-only mode and choose one of a fixed set of reversible goals. Nothing has been tested with a live headset on a person, and physical control is turned off in code.

More: [neural research and its limits](https://www.helioxos.dev/neural-research.md).

## How do I update from Heliox OS 0.17 to 0.18?

Install v0.18.0 for your system. When the app finds the 0.17.0 daemon it offers "Update Heliox", and "See what changes" lists every package that will change. If the update fails, the previous version is put back. Heliox goes on reading what it read before: "Every app except these", with the list you had.

You can change that choice in Settings, Live companion. Scheduled tasks made earlier keep running. On macOS, Microphone, Accessibility and Screen Recording permissions may need to be turned off and on again. [All upgrade notes](https://github.com/VyomKulshrestha/Heliox-OS/blob/v0.18.0/docs/releases/v0.18.0.md).

## Heliox OS stays offline or does not connect. What should I check?

Confirm that first-run setup finished, look at the log at ~/.local/state/heliox-os/pilot.log, and make sure port 8785 is free.

## Heliox OS rejects my model key. What should I check?

Enter it again in Settings and confirm that the operating system's credential store is available. Heliox does not read keys from .env files.

## The microphone or camera does not work in Heliox OS. What should I check?

Give Heliox the operating-system permission, select the right device, and close other applications that are using it.

## Heliox OS says speech recognition stopped working. What should I do?

Press "Try again"; typing still works meanwhile. Speech recognition runs in a process of its own, so a crash there does not end Heliox. It is started again once, and a second stop within a day leaves it off.

After a stop while it used the graphics card, recognition runs on the processor for 7 days.

## Why can't Heliox OS read the document I dropped?

The sentence above the message field names the file and the reason: a type it does not read, a password, damage, no text, too large or too slow to read. It reads Word documents (.docx), PDFs and plain text files, with up to 500,000 bytes of text.

## Heliox OS cannot find an installed application. What should I do?

Use the application's installed display name. A missing or ambiguous match fails visibly instead of opening something else.

## An optional model on Windows reports missing DLLs. How do I fix it?

Install the Microsoft Visual C++ Redistributable, open a new terminal (or restart Windows if the error stays), then reinstall the optional part.

## Does Heliox OS assistance co-adaptation help real people?

That has not been shown. It is an opt-in study that changes presentation only, such as larger targets or a confirmation step, and can never approve or run an action. Published results use simulated people.

It is a software feature, unrelated to heliox medical gas. [Evidence](https://www.helioxos.dev/proof.html#coadaptation).

## What are the known limits of Heliox OS?

The installers are not code-signed yet, so Windows and macOS warn before the first open. 6 of the 106 actions that change something have no independent check afterwards. Response times were measured with synthetic questions on one laptop. The Brain interface has not been tested with a live headset on a person. Hardware features need checking on your device, and model behavior, availability, quotas and prices belong to the model provider.

The full list is on the [v0.18.0 page](https://www.helioxos.dev/release-0-18.html#known-limits).

## How do Heliox OS and OpenClaw differ?

OpenClaw is an assistant you reach from chat apps and phones, and a far larger project. Heliox OS is a desktop app that shows a plan, asks for approval step by step and can undo recorded changes. OpenClaw's documentation says command approval is off by default on your own machine; Heliox asks for every shell command.

Sources and date: [Heliox OS vs OpenClaw](https://www.helioxos.dev/heliox-vs-openclaw.md).

## How do Heliox OS and Claude Cowork differ?

Claude Cowork's computer use is part of Anthropic's paid plans on macOS and Windows and asks per app. Heliox OS is free and open source, also runs on Linux, works with models from several companies or a local one, and asks per step.

Sources and date: [Claude Cowork alternative](https://www.helioxos.dev/claude-cowork-alternative.md).

## What are the alternatives to Heliox OS?

Open-source agents such as OpenClaw, Agent S, Cua and OpenAdapt, commercial products such as Claude Cowork and Microsoft Copilot, a terminal coding agent such as Open Interpreter, or a plain script. Each suits a different job.

See [open-source computer use agents compared](https://www.helioxos.dev/open-source-computer-use-agents.md).

## How does Heliox OS compare with other tools?

It depends on the job. The comparison pages say what each tool documents, link to the source and say when another tool or a plain script is the better choice.

- [Heliox OS and Copilot on Windows](https://www.helioxos.dev/heliox-vs-windows-copilot.md)
- [Heliox OS and Open Interpreter](https://www.helioxos.dev/heliox-vs-open-interpreter.md)
- [Heliox OS and scripts, macros or RPA](https://www.helioxos.dev/heliox-vs-traditional-automation.md)
