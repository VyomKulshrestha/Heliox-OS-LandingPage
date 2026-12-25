# Download Heliox OS

> Heliox OS 0.18.0 is free. The installers are 35 to 41 MB (the AppImage is 119 MB), and they are not code-signed yet, so your system will warn you. This page shows what you will see and how to check the file.

Updated: 2026-12-25. Describes Heliox OS v0.18.0.

Heliox OS is the desktop agent at helioxos.dev and VyomKulshrestha/Heliox-OS. It is a separate project from Heliox IDE and is unrelated to heliox helium-oxygen medical gas.

## Files

| System | File | Size |
| --- | --- | --- |
| Windows 10 and 11 (recommended) | [Heliox-OS_0.18.0_x64-setup.exe](https://github.com/VyomKulshrestha/Heliox-OS/releases/download/v0.18.0/Heliox-OS_0.18.0_x64-setup.exe) | 35 MB |
| Windows 10 and 11 (.msi) | [Heliox-OS_0.18.0_x64_en-US.msi](https://github.com/VyomKulshrestha/Heliox-OS/releases/download/v0.18.0/Heliox-OS_0.18.0_x64_en-US.msi) | 39 MB |
| macOS 10.15 or later, Apple Silicon | [Heliox-OS_0.18.0_aarch64.dmg](https://github.com/VyomKulshrestha/Heliox-OS/releases/download/v0.18.0/Heliox-OS_0.18.0_aarch64.dmg) | 40 MB |
| macOS 10.15 or later, Intel | [Heliox-OS_0.18.0_x64.dmg](https://github.com/VyomKulshrestha/Heliox-OS/releases/download/v0.18.0/Heliox-OS_0.18.0_x64.dmg) | 40 MB |
| Ubuntu and Debian, x86_64 | [Heliox-OS_0.18.0_amd64.deb](https://github.com/VyomKulshrestha/Heliox-OS/releases/download/v0.18.0/Heliox-OS_0.18.0_amd64.deb) | 41 MB |
| Fedora, x86_64 | [Heliox-OS-0.18.0-1.x86_64.rpm](https://github.com/VyomKulshrestha/Heliox-OS/releases/download/v0.18.0/Heliox-OS-0.18.0-1.x86_64.rpm) | 41 MB |
| Other Linux, x86_64 | [Heliox-OS_0.18.0_amd64.AppImage](https://github.com/VyomKulshrestha/Heliox-OS/releases/download/v0.18.0/Heliox-OS_0.18.0_amd64.AppImage) | 119 MB |

All files, the notes and older versions are on the [GitHub release page](https://github.com/VyomKulshrestha/Heliox-OS/releases/tag/v0.18.0).

## Why does Windows say "Windows protected your PC"?

Because the installer is not code-signed yet. Choose More info, then Run anyway. The install prompt will say "Publisher: Unknown". If Smart App Control is on, Windows 11 blocks the app.

Before you install, read [what checks a plan and what is refused](https://www.helioxos.dev/whitepaper.html.md).

## Why does macOS say Apple could not verify Heliox OS?

Because the app is not notarised yet. Drag Heliox-OS to Applications and open it once. On macOS 15 and later, open System Settings, Privacy & Security, and press Open Anyway.

## How do I install Heliox OS on Linux?

Install the .deb or .rpm with your package manager, or make the AppImage executable and run it. The files are for x86_64 and are not signed.

- `sudo apt install ./Heliox-OS_0.18.0_amd64.deb`
- `sudo dnf install ./Heliox-OS-0.18.0-1.x86_64.rpm`

In automated tests the .deb and .rpm install with only their declared dependencies on fresh Ubuntu 24.04 and 22.04 and Fedora 45.

## How do I check the file I downloaded?

Compare its SHA-256 with the list published beside the release, or ask GitHub which workflow built it. A match shows that the file is the one this project's release workflow built. It is not a code signature.

- [SHA256SUMS.txt](https://github.com/VyomKulshrestha/Heliox-OS/releases/download/v0.18.0/SHA256SUMS.txt)
- `sha256sum -c SHA256SUMS.txt --ignore-missing`
- `gh attestation verify Heliox-OS_0.18.0_amd64.deb --repo VyomKulshrestha/Heliox-OS`

More: [RELEASE_SIGNING.md](https://github.com/VyomKulshrestha/Heliox-OS/blob/v0.18.0/docs/RELEASE_SIGNING.md).

## What does the first run download?

Nothing until you press "Set up Heliox". The screen then lists each part with its size and source. The core takes about 450 MB on Windows, 430 MB on macOS and 530 MB on Linux once installed. Without Python 3.11 to 3.13, setup also fetches a private Python of about 110 to 160 MB.

Voice, screen reading, browser automation and a built-in model runner are optional parts you can tick or leave out. Setup then asks which apps Heliox may read by itself; it reads none before you choose.

## What do I need after installing?

A model. Add your own key, sign in with an existing Codex or Claude subscription, or use a local model through Ollama. Heliox itself has no account.

See [what a model costs](https://www.helioxos.dev/cost.md), [running it with a local model](https://www.helioxos.dev/local-ai-assistant.md) and [what is new in 0.18](https://www.helioxos.dev/release-0-18.md). If something does not start, the [questions page](https://www.helioxos.dev/faq.html#daemon-offline) lists the first checks.
