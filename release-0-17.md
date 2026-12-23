# What is new in Heliox OS 0.17

> Tell Heliox what you want done on your computer. It shows the plan, has it checked before it acts, and can put things back afterwards. Version 0.17.0 lets you talk with it in real time and makes each approval card say what a step will do.

Updated: 2026-12-23. Describes Heliox OS v0.17.0.

![Heliox OS approval card in dark mode. The strip shows Safety review: Flagged, World model: Stopped, Gnomon: Clear. Below it, step one copies a folder of 12,480 files and is marked Can undo; step two deletes a folder and is marked Can't undo. Deny is highlighted beside Approve & Execute.](https://www.helioxos.dev/assets/v0.17/approval-card.webp)

The v0.17.0 approval card, rendered from the production window with invented data.

Heliox OS is the desktop agent at helioxos.dev and VyomKulshrestha/Heliox-OS. It is a separate project from Heliox IDE and is unrelated to heliox helium-oxygen medical gas.

## Talk with it in real time

Heliox answers out loud as a conversation and stops talking when you start. Replies are written as sentences to be heard, and the planner plans the request you just made rather than earlier ones. An optional face beside the conversation moves its mouth with the voice; it is off by default.

Time from your last word to the first sound of the answer. Measured on 24 November 2026 on one development laptop, with synthetic questions played through the real listener, server and voice, Claude Haiku 5.5 as the talk model and playback silenced.

| Voice | Median | Slowest turn |
| --- | --- | --- |
| Pocket TTS on the processor, streaming | 1.48 to 1.59 s | 2.00 to 4.33 s |
| Kokoro on a graphics card | 1.53 to 1.60 s | 2.14 to 2.69 s |
| Kokoro on the processor | 2.10 s | 3.94 s |

Ranges span that day's runs. Every figure includes the talk model's own wait before its first word, which was 0.72 to 1.12 s across those runs. A person's own voice in a real room with the speakers on has not been measured. [How it was measured](https://github.com/VyomKulshrestha/Heliox-OS/blob/v0.17.0/docs/INTERACTION_MODEL.md#3-measured).

## The live companion speaks up before you send a mistake

Turn it on in Settings or say "be my live companion". While you type or speak it notices slips such as a weekday that does not match its date, a wrong sum, a doubled word, a pasted API key or a risky command, and says so at your next pause. It learns how long you pause mid-sentence.

It never reads:

- password fields
- Heliox's own window
- the apps on the "Apps Heliox never reads" list, which starts with 1Password, Bitwarden, KeePass, LastPass, Dashlane and Keychain Access and which you can edit in Settings

Nothing it reads is logged, stored or sent. On the [Live Bench](https://github.com/VyomKulshrestha/Heliox-OS/blob/v0.17.0/docs/LIVE_BENCH.md) (105 scripted scenarios, three simulated typists, 12 November 2026) it made 165 of 168 catches with no false alarm. Those are simulated people, not recordings of real sessions. Anyone can teach it a new slip with a [catch pack](https://github.com/VyomKulshrestha/Heliox-OS/blob/v0.17.0/docs/LIVE_CATCHES.md).

## Approval cards say what each step will do

The card shows what you asked above the steps. Each step says in one plain sentence what it will do, how much it touches and whether it can be undone. Three reviewers answer side by side in one strip: Clear, Flagged, Stopped or Did not run, with the reason. When a reviewer stopped the plan, Deny is the highlighted button.

## Speak a request, click to approve it

A spoken request may ask for anything a typed one may. A step that voice alone may not run raises a card, and you approve it in the window with a click or the keyboard. With camera gestures turned on, a thumbs-up in front of the visible card also works. Heliox reads the card's first step aloud and ends with "Press Approve on the screen to go ahead." A spoken "yes" approves nothing, and a spoken "no" denies.

Steps that need administrator rights, create a system schedule, write somewhere the system runs by itself or reach a local network address stay refused for spoken requests.

## Checks after actions, and an undo that says what it left

85 of the 106 actions that change something have an independent check afterwards, and 15 more are checked when a plan declares a check ([capabilities.json](https://www.helioxos.dev/capabilities.json)). The undo card counts what it put back and names anything it could not, such as a file that stays. Every task that ran actions still leaves a signed receipt that `python -m pilot.workflows.task_receipts verify receipt.json` checks.

![Heliox OS after the request Undo that: 4 of 5 changes put back, and 1 could not be undone: launch-release.zip stays.](https://www.helioxos.dev/assets/v0.17/undo-names-what-stays.webp)

The undo card, cropped from the production window with invented data.

## What is now enforced

- A background job may do only what whoever started it could do directly. A trigger's stored steps obey whoever made the trigger, when it is made and at every fire.
- Code a model writes runs without a card only in the isolating container; anywhere else it asks or is refused. Shell commands, scripts and code outside the container ask every time.
- A write into a place the system runs by itself (start-up folders, the task scheduler, shell profiles, LaunchAgents, systemd units, the registry keys Windows starts programs from, and similar) asks every time, and the card says the system will run or load the file later.
- Heliox's own browser goes through the same address check as its HTTP requests. A local network address is reached only when you asked for it, and the card names it.
- A step's child process gets a cleaned environment.
- Before a protection is taken away, something is sent off the computer, Heliox starts watching or recording, or your data is cleared, the daemon asks you in its own dialog.
- A password or token inside a web address is taken out, and the request stops.

Details: [SECURITY_DESIGN.md](https://github.com/VyomKulshrestha/Heliox-OS/blob/v0.17.0/docs/SECURITY_DESIGN.md) and the [security page](https://www.helioxos.dev/whitepaper.html.md).

## A dark window and a "Speak aloud" switch

The window is dark by default, and its background moves only while something happens. "Speak aloud" (Settings, Voice) turns Heliox's speech off: everything stays on screen as text and no local voice is loaded.

## A Brain interface section that says what is not ready

Works in software today: synthetic and recorded EEG, BrainFlow devices, observe-only decoding, and choosing one of a fixed set of reversible goals. Waits for a headset: any test on a person. The section records, uploads and signs up for nothing.

More: [neural research and its limits](https://www.helioxos.dev/neural-research.md).

## First run

Nothing is installed until you press "Set up Heliox". The screen lists each part with its size and source; the core takes about 450 MB on Windows, 430 MB on macOS and 530 MB on Linux once installed. A computer without Python 3.11 to 3.13 gets a private Python (about 110 to 160 MB) and the system's Python is left alone. A failure shows on screen with what to do and Retry.

What automated tests prove on each system:

- Linux: the .deb and the AppImage, each on a fresh Ubuntu 24.04, show the setup screen, set Heliox up and start its daemon. The .deb and .rpm install with only their declared dependencies on fresh Ubuntu 24.04 and 22.04 and Fedora 45.
- Windows: the installer installs silently, the environment is set up, the installed app starts its daemon and its page reaches it, and uninstalling removes the program. The setup button itself is not pressed in CI.
- macOS: the release job checks that the app and the disk images are built.

## Download and install

File links, sizes and checksums are on the [download page](https://www.helioxos.dev/download.md).

| System | Download | What the system shows, and what to do |
| --- | --- | --- |
| Windows 10 and 11 | `Heliox-OS_0.17.0_x64-setup.exe` (recommended) or the `.msi` | SmartScreen shows "Windows protected your PC": choose More info, then Run anyway. The install prompt says "Publisher: Unknown". Windows 11 with Smart App Control on blocks the app. |
| macOS 10.15 or later | `Heliox-OS_0.17.0_aarch64.dmg` (Apple Silicon) or `Heliox-OS_0.17.0_x64.dmg` (Intel) | Drag Heliox-OS to Applications. On macOS 15 and later the first open says Apple could not verify the app: open System Settings, Privacy & Security, and press Open Anyway. |
| Linux (x86_64) | `Heliox-OS_0.17.0_amd64.deb`, `Heliox-OS-0.17.0-1.x86_64.rpm` or `Heliox-OS_0.17.0_amd64.AppImage` | `sudo apt install ./Heliox-OS_0.17.0_amd64.deb`, or `sudo dnf install ./Heliox-OS-0.17.0-1.x86_64.rpm`, or make the AppImage executable and run it. These files are not signed. |

The installers are not code-signed or notarised yet. `SHA256SUMS.txt` and the build attestations on the release show that a file is the one the release workflow built; they are not a code signature. [How to check a download](https://github.com/VyomKulshrestha/Heliox-OS/blob/v0.17.0/docs/RELEASE_SIGNING.md).

[All files for v0.17.0](https://github.com/VyomKulshrestha/Heliox-OS/releases/tag/v0.17.0).

## Upgrading from 0.16

- When the app finds the 0.16.0 daemon it offers "Update Heliox". "See what changes" lists every package that will change, with its download size, and changes nothing. If the update fails, the previous version is put back.
- Schedules, recordings and triggers made with 0.16 keep running. A trigger whose stored steps you never approved on a card runs with the narrowest scope, and Heliox tells you once how to bring it back.
- The window is dark unless you chose light before; it no longer follows the system's theme.
- The local voice needs PyTorch below 2.16. If Heliox finds a newer one, the system voice speaks and Heliox says once how to repair it.
- "Speak aloud" is on. The live companion and the face stay off until you turn them on.
- On macOS, Microphone, Accessibility and Screen Recording permissions may need to be turned off and on again.

## Known limits

- The installers are not code-signed or notarised yet, so Windows and macOS warn before the first open.
- Not built yet: a cost estimate shown before a task runs, one clarifying question in the middle of a run instead of guessing, a consent record and an "only these apps" mode for the live companion, and faster speech output on Windows. The order is in the [roadmap](https://github.com/VyomKulshrestha/Heliox-OS/blob/v0.17.0/ROADMAP.md).
- The published response times come from synthetic questions with silent playback. A person's own voice in a real room with the speakers on has not been measured.
- Automated tests do not prove the camera, microphone, speakers, EEG or human accuracy. The app's own setup screen is driven in CI only on Linux; on Windows and macOS it has not been run end to end through its window.
- 6 of the 106 actions that change something rely on the executor's result without an independent check.
- The Brain interface is research only. Nothing has been tested with a live headset on a person, and physical control is turned off in code.

## Sources

- [v0.17.0 release notes](https://github.com/VyomKulshrestha/Heliox-OS/blob/v0.17.0/docs/releases/v0.17.0.md)
- [Changelog](https://www.helioxos.dev/changelog.md)
- [Evidence and limitations](https://www.helioxos.dev/proof.md)
- [Action catalog](https://www.helioxos.dev/capabilities.json)
- [Machine-readable releases](https://www.helioxos.dev/releases.json)
