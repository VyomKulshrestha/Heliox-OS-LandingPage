# Open-source computer use agents compared

> Heliox publishes this page, and Heliox OS is the smallest project on it. The table says what each project's own README or documentation said on 23 December 2026. It gives no scores.

Updated: 2026-12-25. Describes Heliox OS v0.18.0.

Heliox OS is the desktop agent at helioxos.dev and VyomKulshrestha/Heliox-OS. It is a separate project from Heliox IDE and is unrelated to heliox helium-oxygen medical gas.

## Which open-source agents can use a computer?

Six are compared here: OpenClaw, UI-TARS Desktop, Cua, Agent S, OpenAdapt and Heliox OS. They solve different problems, from chat assistants to research frameworks and test tools, so read the "what it is" column first.

| Project | GitHub stars | What it is | Systems | Licence | Status |
| --- | --- | --- | --- | --- | --- |
| [OpenClaw](https://github.com/openclaw/openclaw) | 396,654 | An assistant you reach from chat apps, with a gateway on your own computer | macOS, Linux, Windows; also iOS and Android apps | MIT | Active |
| [UI-TARS Desktop](https://github.com/bytedance/UI-TARS-desktop) | 39,602 | A desktop app that drives the screen with the UI-TARS vision models | Windows, macOS, browser | Apache-2.0 | Archived on GitHub; last push 9 October 2026 |
| [Cua](https://github.com/trycua/cua) | 36,877 | A driver that gives your own agent control of apps and browsers, over a command line and MCP | macOS, Windows, Linux for its driver | MIT (parts under other licences) | Active |
| [Agent S](https://github.com/simular-ai/Agent-S) | 13,305 | A research framework and desktop app that looks at the screen, clicks and types | macOS, Windows, Linux for the framework; a signed desktop app for macOS and Windows | Apache-2.0 | Active |
| [OpenAdapt](https://github.com/OpenAdaptAI/OpenAdapt) | 1,947 | Records a task and turns it into a repeatable program, or wraps an agent with checks | Install steps for macOS and Linux; Python package | MIT | Active |
| [Heliox OS](https://github.com/VyomKulshrestha/Heliox-OS) | 70 | A desktop app you type or talk to; it shows a plan and carries it out | Windows 10 and 11, macOS 10.15 or later, Linux x86_64 | MIT | Active |

Stars were read from the GitHub API and show attention, not quality.

## Which of them ask before they act, and which can undo?

Agent S, OpenClaw, OpenAdapt and Heliox OS each document some form of approval. Undo of changes on your computer is documented here only for Heliox OS, which does not mean the others lack it: "not mentioned" is about the pages read.

| Project | Asking first | Undo | Source |
| --- | --- | --- | --- |
| OpenClaw | The command approval setting `ask` defaults to `off` on your own machine; other modes ask or block | Not mentioned in the README or the exec approvals page | [README](https://github.com/openclaw/openclaw#readme), [exec approvals](https://docs.openclaw.ai/tools/exec-approvals) |
| UI-TARS Desktop | Not mentioned in the README | Not mentioned in the README | [README](https://github.com/bytedance/UI-TARS-desktop#readme) |
| Cua | Not mentioned for the driver in the README | Not mentioned in the README | [README](https://github.com/trycua/cua#readme) |
| Agent S | Yes: "This Mac" works with approvals for actions; a sandbox runs tools in a Linux virtual machine | Not mentioned in the README | [README](https://github.com/simular-ai/Agent-S#readme) |
| OpenAdapt | Uncertain writes pause for a person to review | Not mentioned in the README; it signs a receipt for each write | [README](https://github.com/OpenAdaptAI/OpenAdapt#readme) |
| Heliox OS | Yes, per step, with one sentence saying what each step will do | Recorded file, clipboard, environment-variable, volume and brightness changes; never emails, web forms or commands | [README](https://github.com/VyomKulshrestha/Heliox-OS#readme), [v0.18.0 notes](https://github.com/VyomKulshrestha/Heliox-OS/blob/v0.18.0/docs/releases/v0.18.0.md) |

## UI-TARS Desktop is archived. What can I use instead?

It depends on what you used it for. For an agent that drives the screen, look at Agent S or Cua. For a desktop app that takes requests and asks before risky steps, look at Heliox OS or the Agent S desktop app. UI-TARS Desktop's code stays available under Apache-2.0.

## Which one should I choose?

Choose by the job. No project here is the right one for everyone.

- You want an assistant in WhatsApp, Slack or Telegram, or on your phone: OpenClaw.
- You build your own agent and need it to control apps: Cua.
- You want a research framework with published benchmark results, or a signed desktop app that can work in a sandbox: Agent S.
- You repeat the same task many times and need each save checked: OpenAdapt.
- You want to type or talk to a desktop app, see each step before it runs and undo file changes: Heliox OS.

## Where Heliox OS is behind

- It has far fewer GitHub stars than the others here: 70.
- Its installers are not code-signed yet; Agent S lists a signed desktop app.
- It publishes no score on a computer-use benchmark such as OSWorld; Agent S does.
- It has no assistant inside chat apps; OpenClaw does.

## Longer comparisons

[Heliox OS and OpenClaw](https://www.helioxos.dev/heliox-vs-openclaw.md), [Heliox OS and Open Interpreter](https://www.helioxos.dev/heliox-vs-open-interpreter.md), which is now a coding agent for the terminal, and [an alternative to Claude Cowork](https://www.helioxos.dev/claude-cowork-alternative.md), whose help article does not mention its source code. For how approval should work in any agent, read [approval and undo](https://www.helioxos.dev/ai-agent-approval-and-undo.md). To drive Heliox from your own agent, use [its local MCP server](https://www.helioxos.dev/mcp-server-control-computer.md).
