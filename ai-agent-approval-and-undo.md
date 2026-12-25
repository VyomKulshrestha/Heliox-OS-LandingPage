# How to make an AI agent ask before it acts

> An agent that can delete files should show you the step first, wait for your answer, and tell you which changes can be put back. The first part of this page works for any agent. The second says exactly what Heliox OS does.

Updated: 2026-12-25. Describes Heliox OS v0.18.0.

Heliox OS is the desktop agent at helioxos.dev and VyomKulshrestha/Heliox-OS. It is a separate project from Heliox IDE and is unrelated to heliox helium-oxygen medical gas.

## How do I stop an AI agent deleting my files?

Keep its approval prompts on, limit which folders it can reach, and keep a backup or version control that the agent cannot write to. Approval stops most mistakes; the backup covers the ones you approve by accident.

- Leave approval on for deletes, commands, installs and anything sent to other people.
- Look through every "always allow" grant you have given, and remove the ones you no longer need.
- Give the agent the one folder it needs, not your whole home folder.
- Commit your work or copy the folder before a large change.
- Do not run the agent as administrator or root for ordinary work.
- Treat text on web pages and in emails as something that may try to instruct the agent.

## What should an approval prompt show?

What you asked, what the step will do in plain words, how much it touches, where, and whether it can be undone. A prompt that shows only a tool name or a long command teaches people to press yes.

## Which approvals are worth keeping?

The ones for steps you could not take back: deleting, overwriting, running commands, installing, paying, sending messages and changing settings. Reading and listing can usually run without asking.

## What does a Heliox OS approval card say?

It shows your request, then one sentence per step built in code from what the step will really do, each marked "Can undo" or "Can't undo". You can untick single steps and run the rest.

Sentences v0.18.0 builds for real steps:

- "Delete the folder drafts in launch (14 files, 2.3 GB)."
- "Replace report.docx in Documents (it exists; 48 KB)."
- "Close Notepad (unsaved work would be lost)."
- "Run this command: git clean -fdx. I can't tell in advance what it changes."

The card also shows what the request has spent on model calls so far, and names any step that cannot be done, with the reason. Only the other steps run, and the receipt counts the ones left out as not done.

Up to three reviewers answer on the same card: Clear, Flagged, Stopped or Did not run. If one stopped the plan, Deny is the highlighted button.

![Heliox OS approval card in dark mode. The strip shows Safety review: Flagged, World model: Stopped, Gnomon: Clear. Below it, step one copies a folder of 12,480 files and is marked Can undo; step two deletes a folder and is marked Can't undo. Deny is highlighted beside Approve & Execute.](https://www.helioxos.dev/assets/v0.17/approval-card.webp)

The v0.17.0 approval card, rendered from the production window with invented data.

## Which steps does Heliox OS always ask about?

Shell commands, scripts and code outside its isolating container ask every time, whatever the settings say. So does any write into a place the system runs by itself, such as start-up folders, the task scheduler and shell profiles.

Creating, writing, copying and moving files in your own folders does not ask by default. Those are the changes undo is there for. Deleting always asks.

System changes and destructive steps wait for approval too. The rules are in [SECURITY_DESIGN.md](https://github.com/VyomKulshrestha/Heliox-OS/blob/v0.18.0/docs/SECURITY_DESIGN.md), and the permission of every action is in [capabilities.json](https://www.helioxos.dev/capabilities.json).

## What if my request fits more than one file?

An agent should ask, because a guess can change the wrong file. When two to four files, folders or triggers fit equally well and a wrong pick would change something, Heliox OS asks which one you mean and does nothing until you answer.

For example: "Which report do you mean, report-march.docx or report-april.docx?" Your answer chooses and never approves; the plan still gets its card.

## What can Heliox OS undo, and what can it not undo?

It can put back files it wrote, moved, copied or deleted, the clipboard, environment variables, volume and brightness. It can never undo emails, web form submissions, remote commands, tool calls to MCP servers, shell commands, package changes or other system changes.

| Rule | What it means for you |
| --- | --- |
| Changed since | A file you edited after the task is left alone and reported. Undo never overwrites your work. |
| How long | Copies are kept 7 days and up to 2,048 MB in total by default. |
| Large changes | A change over 512 MB still runs, but is listed as not undoable. |
| After a restart | Earlier clipboard text and variable values are gone. They are kept in memory only. |
| Asking first | Undo shows what it will put back and waits for your approval. It names anything it could not put back. |
| Who decides | Undo is worked out in code from what Heliox recorded, never by a model. |

The limits are defaults you can change. Source: [per-task undo](https://github.com/VyomKulshrestha/Heliox-OS/blob/v0.18.0/docs/SECURITY_DESIGN.md).

## Can an AI agent's actions be rolled back?

Some can. Heliox OS can put back file, clipboard, environment-variable, volume and brightness changes that it recorded, and leaves alone anything you changed since. Emails, web form submissions, shell commands and package changes cannot be rolled back, so read those steps before you approve.

## How do I check afterwards what an agent did?

Look for a record you can check, not only a summary the model wrote. Heliox OS writes a signed receipt after every task that ran actions: the request, each action and its target, whether you approved it, and the outcome.

Check an exported receipt with `python -m pilot.workflows.task_receipts verify receipt.json`. File contents and messages appear only as hashes. Other projects document signed receipts too: see [OpenAdapt](https://github.com/OpenAdaptAI/OpenAdapt), which signs a receipt for each write (its README, read 23 December 2026).

## What approval does not protect you from

- You can approve the wrong thing. Read the line about what cannot be undone.
- A check afterwards is not always there: 6 of the 106 actions that change something rely on the executor's result.
- Heliox's reviewers include AI models, and models make mistakes. They can stop a plan or ask you; they cannot remove an approval a step needs.

## Related pages

[Is Heliox OS safe?](https://www.helioxos.dev/whitepaper.html.md) covers what is refused outright. [Background jobs](https://www.helioxos.dev/autonomous-workflows.md) explains what a job may do while you are away. [Open-source computer use agents](https://www.helioxos.dev/open-source-computer-use-agents.md) lists what other projects say about approvals. [The local MCP server](https://www.helioxos.dev/mcp-server-control-computer.md) puts tasks from other programs on the same card. To try the card yourself, [download Heliox OS](https://www.helioxos.dev/download.md).
