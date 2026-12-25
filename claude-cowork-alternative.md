# An open-source alternative to Claude Cowork's computer use

> Heliox publishes this page. Both products carry out tasks on your own computer. Claude Cowork's computer use is part of Anthropic's paid Claude plans on macOS and Windows. Heliox OS is a free, open-source app that also runs on Linux and works with the model you choose.

Updated: 2026-12-25. Describes Heliox OS v0.18.0.

Heliox OS is the desktop agent at helioxos.dev and VyomKulshrestha/Heliox-OS. It is a separate project from Heliox IDE and is unrelated to heliox helium-oxygen medical gas.

## Side by side

The Claude column comes from one article, [Let Claude use your computer in Cowork](https://support.claude.com/en/articles/14128542-let-claude-use-your-computer-in-cowork), read on 23 December 2026. "Not mentioned" means that article does not say, not that the feature is missing.

| Question | Heliox OS v0.18.0 | Claude Cowork computer use |
| --- | --- | --- |
| Systems | Windows 10 and 11, macOS 10.15 or later, Linux x86_64 | macOS and Windows, in the Claude Desktop app. Linux is not mentioned in this article. |
| Who can use it | Anyone; no account with Heliox | Pro, Max and Ultra plans. In beta on Team and Enterprise plans once an owner turns it on. |
| Price | The software is free. A model provider may charge you. | Needs one of those plans. This article gives no prices. |
| Models | Your own key for OpenAI, Gemini, Claude, OpenRouter or Meta; an existing Codex or Claude subscription through the official command-line tool; or a local model | Claude |
| Asking first | Per step. Risky steps wait for you, and the card says what each step will do. | Per app. Claude asks before it uses each app; an approval ends after 2 hours without use or 24 hours at most. Claude is also trained to check with you about actions your request does not clearly cover. |
| Apps it will not control | None by name. Each step follows its permission tier instead. Which apps it may read by itself is your choice, and a new install reads none before you choose. | Some apps are off limits by default. Browsers and many trading apps can be seen but not clicked. You can block more apps. |
| Undo | Recorded file, clipboard, environment-variable, volume and brightness changes. Never emails, web forms or shell commands. | Not mentioned in this article. It says Cowork's deletion protection does not cover computer use. |
| Working in the background | Background jobs, limited to what whoever started them could do directly. | On macOS 15 or later, works in background windows without taking your pointer. |
| Source code | [Public, MIT license](https://github.com/VyomKulshrestha/Heliox-OS) | Not mentioned in this article |

Microsoft has a product with a similar name, Copilot Cowork: see [Heliox OS and Copilot on Windows](https://www.helioxos.dev/heliox-vs-windows-copilot.md).

## Is there an open-source alternative to Claude Cowork that runs on Linux?

Heliox OS is one. It is MIT-licensed, has .deb, .rpm and AppImage files for x86_64 Linux, and shows a plan and an approval card before risky steps. Others are listed on the overview page linked below, with their own sources.

See [open-source computer use agents compared](https://www.helioxos.dev/open-source-computer-use-agents.md).

## Is there a free alternative to Claude Cowork?

Heliox OS is free, MIT-licensed desktop software that carries out tasks on your computer, with no Heliox subscription. If you use a cloud model key, its provider bills you. A local model through Ollama has no per-request charge. The installers are not code-signed yet.

Costs in detail: [what Heliox OS costs](https://www.helioxos.dev/cost.md). Running it without a cloud model: [local AI assistant](https://www.helioxos.dev/local-ai-assistant.md).

## Is there a Claude Cowork alternative for Windows?

Heliox OS runs on Windows 10 and 11, and also on macOS and Linux. It shows the plan before it acts, asks before risky steps and can undo recorded file changes. Windows shows a SmartScreen warning because the installer is not code-signed, and Windows 11 with Smart App Control on blocks it.

Claude Cowork's computer use runs on Windows as well; the table above has the differences.

## Can I use my Claude subscription with Heliox OS?

Yes, for planning. You sign in with Anthropic's own Claude Code command-line tool and Heliox asks it for a text-only plan. Heliox does not copy your login, and Anthropic's plan limits and terms still apply.

Details: [using an existing AI subscription](https://www.helioxos.dev/subscription-models.md).

## Where Claude Cowork is the better choice

- You want a product run by the company that makes the model, with its own help centre.
- You want connectors for services such as Gmail, Google Drive, Microsoft 365 and Slack, which the article says Claude uses before it touches the screen.
- You use a Mac and want the agent to work in background windows while you keep the pointer.
- You do not want to choose or pay for a model separately.

## Where Heliox OS is the better choice

- You use Linux.
- You want a local model, or a model from another company.
- You want each step on a card with "Can undo" or "Can't undo" on it.
- You want to read or change the source code.

## What to know before you switch

Heliox is a small project: 70 GitHub stars on 23 December 2026. Its installers are not code-signed yet, so Windows and macOS warn when you open them, and Windows 11 with Smart App Control on blocks the app.

See [what each system shows](https://www.helioxos.dev/download.md), [what Heliox can and cannot undo](https://www.helioxos.dev/ai-agent-approval-and-undo.md) and [the known limits](https://www.helioxos.dev/release-0-18.html#known-limits).
