# What is new in Heliox OS 0.18

> Tell Heliox what you want done on your computer. It shows the plan, has it checked before it acts, and can put things back afterwards. Version 0.18.0 lets you choose which apps it may read by itself, asks when a request fits several files, and shows what a task has spent on model calls.

Updated: 2026-12-25. Describes Heliox OS v0.18.0.

Heliox OS is the desktop agent at helioxos.dev and VyomKulshrestha/Heliox-OS. It is a separate project from Heliox IDE and is unrelated to heliox helium-oxygen medical gas.

## You choose which apps Heliox may read by itself

Setup asks "Which apps may Heliox read?" with nothing preselected:

- "Every app except these": any app in front, except the ones you list
- "Only these apps": nothing from an app that is not on your list
- "None for now"

Until you answer, Heliox reads no app by itself: not the name or title of the window in front, not the screen and not the clipboard. The choice is checked on every read. It holds for the live companion, screen awareness, the activity timeline, clipboard history, supervision and what the model is told about the app in front.

Once your choice allows it, the name and title of the window in front go with your request to the model you chose: to the provider with a cloud model. With a model on your computer they stay there, unless a cloud provider you also set answers in its place.

After any answer, Heliox never reads password fields, password managers or what is in its own window. It reads nothing from an app it cannot name. Every change of the choice is written down and shown in Settings, Your data. A change that lets Heliox read more waits for your approval in the window.

Heliox still does what you ask. "Close this window" and "what app am I in?" work after any answer, because it looks once, for that request alone. A step you ask for in an app is not governed by the choice. More: [which apps an assistant may read](https://www.helioxos.dev/choose-which-apps-ai-can-read.md), [the live companion](https://www.helioxos.dev/live-companion.md), the [privacy policy](https://www.helioxos.dev/privacy.html.md) and [SECURITY_DESIGN.md](https://github.com/VyomKulshrestha/Heliox-OS/blob/v0.18.0/docs/SECURITY_DESIGN.md).

## One question instead of a guess

When a request fits two to four files, folders or triggers equally well and a wrong pick would change something, Heliox asks which one you mean: "Which report do you mean, report-march.docx or report-april.docx?" It does nothing until you answer.

Press a choice, type it or say it ("the April one"). "Forget it" ends the question with nothing done. An answer chooses and never approves: the plan still gets its reviews and its card. The question waits five minutes. A background job does not ask; it stops before its first change and tells you why. "Ask when unsure" in Settings, Security turns this off.

## What a task has cost, and a limit for it

The plan and approval cards show what the request has spent on model calls: "Spent so far: $0.035. No estimate yet." Once 5 earlier tasks with the same models and the same number of steps that call a model have finished, the card adds the range those cost.

With a cloud provider you can set a limit in dollars for one task, or for every task in Settings. At the limit the task pauses before its next model call and goes on only when you answer in the window. A background job stops and says so. More: [cost](https://www.helioxos.dev/cost.md).

## A dropped document that cannot be read says why

Heliox reads Word documents (.docx), PDFs and plain text files dropped on the message field. When it cannot, one sentence names the file and the reason: "report.pdf is protected with a password, so Heliox can't read it. Save a copy without the password and drop that."

A document may hold up to 500,000 bytes of text. A PDF is read for at most 30 seconds, and one that crashes its reader is reported as damaged while the app carries on.

## A crash in speech recognition no longer ends Heliox

Speech recognition runs in a process of its own. A crash costs the sentence being read, and the process is started again once. A second stop within a day leaves it off, with a "Try again" button, and Heliox says: "Speech recognition stopped working on this computer, so I can't hear you. Typing still works."

## Speech output on Windows goes through WASAPI

This takes a fixed part, under a tenth of a second, off the wait before the first sound. If WASAPI fails on a device, the voice goes on through MME, the interface earlier versions used. Settings, Voice, "Sound output" has Automatic, WASAPI and Classic (MME). macOS and Linux play sound as before.

## Fewer looks at the screen while nothing happens

Once you have let it read apps, screen awareness takes a picture every 3 seconds while you are active. After a minute with no input and nothing new, the interval grows to 30 seconds, or 60 on battery. Your next key or click brings it back within about a second.

No picture is taken while the computer is locked, the display is off or an app Heliox never reads is in front. Where the system does not report input, such as KDE or sway on Wayland, the interval grows to 12 seconds.

## System schedules mean the same on all three systems

Ask for once at a date and time, every so many minutes or hours, every day, chosen weekdays or one day of the month. The card says it in words: "Every day at 9:00, run backup.cmd --full, without asking you each time." Heliox writes it for Task Scheduler, launchd or your crontab and reads it back to check it.

A schedule the system cannot run exactly is refused with what it can do. The command is one program with its arguments; pipes, redirects and several commands go in a script file. A task Heliox does not recognise as its own is never replaced. Examples: [background jobs and schedules](https://www.helioxos.dev/autonomous-workflows.md).

## A step that cannot be done is named

The approval card says which step is left out and why, along with any later step that needs it. Only the other steps run, and the result and the receipt count the ones left out as not done.

## Triggers by description

"Delete the trigger that watches notes.txt" works, and so do pausing one trigger, turning it on again and asking what it does. Heliox does not ask you for a generated name.

## An MCP server from the published package

`uvx pilot-daemon mcp` runs the local MCP server on Windows, macOS and Linux. It starts no daemon and opens no port, and says so when Heliox is not running. `heliox-mcp` works as before. Set-up, tools and limits: [the local MCP server](https://www.helioxos.dev/mcp-server-control-computer.md).

## Response times

v0.18.0 publishes no new response times. These are the current figures.

Time from your last word to the first sound of the answer. Measured on 24 November 2026 on one development laptop, with synthetic questions played through the real listener, server and voice, Claude Haiku 5.5 as the talk model and playback silenced.

| Voice | Median | Slowest turn |
| --- | --- | --- |
| Pocket TTS on the processor, streaming | 1.48 to 1.59 s | 2.00 to 4.33 s |
| Kokoro on a graphics card | 1.53 to 1.60 s | 2.14 to 2.69 s |
| Kokoro on the processor | 2.10 s | 3.94 s |

Ranges span that day's runs. Every figure includes the talk model's own wait before its first word, which was 0.72 to 1.12 s across those runs. A person's own voice in a real room with the speakers on has not been measured. [How it was measured](https://github.com/VyomKulshrestha/Heliox-OS/blob/v0.18.0/docs/INTERACTION_MODEL.md#3-measured).

## Download and install

File links, sizes and checksums are on the [download page](https://www.helioxos.dev/download.md).

| System | Download | What the system shows, and what to do |
| --- | --- | --- |
| Windows 10 and 11 | `Heliox-OS_0.18.0_x64-setup.exe` (recommended) or the `.msi` | SmartScreen shows "Windows protected your PC": choose More info, then Run anyway. The install prompt says "Publisher: Unknown". Windows 11 with Smart App Control on blocks the app. |
| macOS 10.15 or later | `Heliox-OS_0.18.0_aarch64.dmg` (Apple Silicon) or `Heliox-OS_0.18.0_x64.dmg` (Intel) | Drag Heliox-OS to Applications. On macOS 15 and later the first open says Apple could not verify the app: open System Settings, Privacy & Security, and press Open Anyway. |
| Linux (x86_64) | `Heliox-OS_0.18.0_amd64.deb`, `Heliox-OS-0.18.0-1.x86_64.rpm` or `Heliox-OS_0.18.0_amd64.AppImage` | `sudo apt install ./Heliox-OS_0.18.0_amd64.deb`, or `sudo dnf install ./Heliox-OS-0.18.0-1.x86_64.rpm`, or make the AppImage executable and run it. These files are not signed. |

The installers are not code-signed or notarised yet. `SHA256SUMS.txt` and the build attestations on the release show that a file is the one the release workflow built; they are not a code signature. [How to check a download](https://github.com/VyomKulshrestha/Heliox-OS/blob/v0.18.0/docs/RELEASE_SIGNING.md).

[All files for v0.18.0](https://github.com/VyomKulshrestha/Heliox-OS/releases/tag/v0.18.0).

## Upgrading from 0.17

- When the app finds the 0.17.0 daemon it offers "Update Heliox". "See what changes" lists every package that will change and changes nothing. If the update fails, the previous version is put back.
- Heliox goes on reading what it read before: "Every app except these", with the list you had. The record gets one entry that says so. You can change the choice in Settings, Live companion.
- Choosing to read less deletes nothing. Names recorded earlier stay until you clear "Activity timeline" and "Apps and windows Heliox noted" in Your data.
- Tasks already in the system's scheduler keep running as they are. On Windows, one made by an earlier version is listed under "Other scheduled tasks" and is not replaced by a new task of the same name.
- "Ask when unsure" is on, the limit for a task's cost is off, and "Sound output" on Windows is Automatic.
- On macOS, Microphone, Accessibility and Screen Recording permissions may need to be turned off and on again.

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

## Sources

- [v0.18.0 release notes](https://github.com/VyomKulshrestha/Heliox-OS/blob/v0.18.0/docs/releases/v0.18.0.md)
- [Changelog](https://www.helioxos.dev/changelog.md)
- [Evidence and limitations](https://www.helioxos.dev/proof.md)
- [Action catalog](https://www.helioxos.dev/capabilities.json)
- [Machine-readable releases](https://www.helioxos.dev/releases.json)
- [The previous release, 0.17](https://www.helioxos.dev/release-0-17.md)
