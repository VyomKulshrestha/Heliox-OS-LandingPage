# What is Heliox OS?

> Tell Heliox what you want done on your computer. It shows the plan, has it checked before it acts, and can put things back afterwards. You can type to it or talk to it and it answers out loud. With the live companion on, it speaks up the second before you send a mistake.

Updated: 2026-12-25. Describes Heliox OS v0.18.0.

Release answers checked on 25 December 2026. The current benchmark snapshot is dated 26 October 2026 and is a separate record.

## What does Heliox OS do?

Heliox OS is a free, open-source desktop agent for Windows, macOS and Linux. You tell it what you want done on your computer, by typing or talking. It shows the plan, has it checked before it acts, and can put things back afterwards. Despite its name it is an application, not an operating system or a kernel.

It can take 162 kinds of action, among them files, applications, the browser, processes, packages, Git and mail ([full catalog](https://www.helioxos.dev/capabilities.json)). What is available depends on your system, permissions and connected services.

- Each step gets a permission tier and a risk score in code, and risky steps wait for you to press Approve.
- The approval card marks each step "Can undo" or "Can't undo".
- Every task that ran actions leaves a signed receipt.
- When a request fits several files, Heliox asks which one you mean.
- You bring the model: your own key, an existing Codex or Claude subscription, or a local model.

## Is Heliox OS the same product as Heliox IDE?

No. Heliox OS is the desktop agent at helioxos.dev and VyomKulshrestha/Heliox-OS. Heliox IDE is a different project. Heliox OS is also unrelated to heliox helium-oxygen medical gas.

Projects with similar names, such as Helios, HeliumOS and Helix, are not Heliox OS.

## Which operating systems does Heliox OS support?

Heliox OS has installers for Windows 10 and 11, macOS 10.15 or later (Apple Silicon and Intel) and x86_64 Linux (.deb, .rpm and AppImage). Windows is the primary hardware-development platform. Microphone, camera and desktop permissions still need checking on your own computer.

## What does Heliox OS cost?

Heliox OS is free and MIT-licensed, with no Heliox subscription. If you use your own model key, the provider bills you at its own price and Heliox adds nothing. A local model has no per-request charge and uses your computer's memory, storage and electricity.

[Cost in detail](https://www.helioxos.dev/cost.md).

## Is Heliox OS safe?

Heliox shows the plan before anything runs, and risky steps wait for you to press Approve. Up to three reviewers can look at a plan and stop it or ask for your approval; none can remove an approval a step needs. No software that acts on your computer is free of risk, so read the approval card, keep backups and do not run Heliox as administrator or root for ordinary work.

[How plans are checked, and what is refused](https://www.helioxos.dev/whitepaper.html.md).

## Does Heliox OS work offline?

Partly. With a local model (Ollama or the built-in llama.cpp runner), planning runs on your computer, and speech recognition and Heliox's own voices run there too. You need a network to download Heliox, its parts and the models, and for anything that is online by nature: cloud models, web pages, mail and other integrations.

## Can Heliox OS undo what it did?

It can put back file, clipboard, environment-variable, volume and brightness changes that it recorded. The approval card marks each step "Can undo" or "Can't undo" before you approve. Undo leaves alone anything you changed since and names anything it could not put back. Emails, messages, web form submissions, shell commands and package changes can never be undone.

## Which apps can Heliox OS read by itself?

You choose. Setup asks "Which apps may Heliox read?" with nothing preselected: "Every app except these", "Only these apps" or "None for now". On a new install Heliox reads no app by itself before you answer. Once your choice allows it, the name and title of the window in front go with your request to the model you chose: to the provider with a cloud model. With a model on your computer they stay there, unless a cloud provider you also set answers in its place.

After any answer, Heliox never reads password fields, password managers or what is in its own window. It reads nothing from an app it cannot name. [Privacy policy](https://www.helioxos.dev/privacy.html.md).

## What is the latest published Heliox OS installer version?

As checked on 25 December 2026, the latest published Heliox OS installer release is v0.18.0, published on 25 December 2026. The release is A Choice of Apps, One Question and Task Costs. The GitHub release page is the authority for installer downloads.

- [Heliox OS v0.18.0 release and installers](https://github.com/VyomKulshrestha/Heliox-OS/releases/tag/v0.18.0)
- [What is new in 0.18](https://www.helioxos.dev/release-0-18.md)
- [Machine-readable release history](https://www.helioxos.dev/releases.json)

## What is new in Heliox OS v0.18.0?

Heliox OS v0.18.0 lets you choose which apps Heliox may read by itself, and a new install reads none before you choose. It asks one question when a request fits several files, folders or triggers, shows what a task has spent on model calls, and takes a limit per task. A dropped document that cannot be read says why, a crash in speech recognition no longer ends Heliox, speech on Windows goes through WASAPI, the screen is looked at less when nothing happens, system schedules work the same way on all three systems, and the approval card names a step that cannot be done.

[Release notes](https://github.com/VyomKulshrestha/Heliox-OS/blob/v0.18.0/docs/releases/v0.18.0.md).

## What measured guarded-task latency does Heliox OS publish?

The 26 October 2026 software benchmark measured 25.234 ms median, 26.930 ms p95, and 27.992 ms p99 across 100 ready-daemon CPU-status requests with zero model calls on Windows and Python 3.13.13. This is a local software-path measurement, not full-task, provider, browser, voice, camera, or human latency. It was taken with v0.16.0 and does not establish a performance improvement.

- [Benchmark methodology and limitations](https://www.helioxos.dev/proof.md)
- [Raw 26 October 2026 benchmark results](https://www.helioxos.dev/benchmarks.json)

## Does Heliox OS assistance co-adaptation have evidence of improvement for real people?

No. Heliox OS assistance co-adaptation is an opt-in desktop selection study. Published results cover simulated tuning families only, not proven improvement for real people. It adjusts presentation within user preferences and cannot authorize or execute actions. It is a software assistance feature, not a medical treatment.

[Co-adaptation evidence](https://www.helioxos.dev/proof.html#coadaptation).

## What are the most important current Heliox OS limitations?

The installers are not code-signed yet, so Windows and macOS warn before the first open. 6 of the 106 actions that change something have no independent check afterwards. Response times were measured with synthetic questions on one laptop. The Brain interface has not been tested with a live headset on a person. Hardware features need checking on your device, and model behavior, availability, quotas and prices belong to the model provider.

[Known limits of v0.18.0](https://www.helioxos.dev/release-0-18.html#known-limits).

## Names and addresses

- Name: Heliox OS
- Website: [www.helioxos.dev](https://www.helioxos.dev/)
- Source: [VyomKulshrestha/Heliox-OS](https://github.com/VyomKulshrestha/Heliox-OS)
- Current release: 0.18.0, 25 December 2026
- License: MIT

## Read next

- [Frequently asked questions](https://www.helioxos.dev/faq.md)
- [Evidence and limitations](https://www.helioxos.dev/proof.md)
- [Capability catalog](https://www.helioxos.dev/capabilities.json)
- [Release metadata](https://www.helioxos.dev/releases.json)
