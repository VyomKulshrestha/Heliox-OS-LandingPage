# Background jobs and desktop workflows with approvals

> Heliox can plan multi-step work, run independent actions, recover durable tasks, and offer a next step. High-risk or irreversible steps stay behind your approval.

Status: **Implemented with bounded autonomy**

## What Heliox does

- Breaks a goal into registered actions and routes them to specialist agents.
- Runs independent work concurrently within configured resource and agent limits.
- Stores durable job state so supported tasks can recover after interruption.
- Limits a background job to what whoever started it could do directly. A trigger's stored steps obey whoever made the trigger, when it is made and at every fire.
- Uses narration, proactive suggestions, and learned risk as advisory companion signals.

## Worked examples

The sentences on the card are the ones v0.18.0 builds for these steps.

### Tell me when a file changes

You ask: "Watch report.docx and tell me when it changes."

Telling you something needs no approval, so there is no card. Heliox says it once each time the file changes.

### Run a build when a file changes

You ask: "When report.docx changes, run npm run build."

Heliox shows:

- Watch report.docx and run the command "npm run build" when it changes, without asking you each time.

The card adds: "A step of this trigger is one Heliox always asks about; approving the trigger approves it for every fire." Read that line twice before you approve.

### A daily command

You ask: "Every day at 9, run backup.cmd --full."

Heliox shows:

- Every day at 9:00, run backup.cmd --full, without asking you each time.

A system schedule always asks, and the card warns: "The system will run this command by itself on its schedule, in this computer's local time, outside Heliox, until the task is removed." A spoken request cannot create one.

## What a job may do alone

A background job may do only what whoever started it could do directly. By itself it may not run shell commands or scripts, write into start-up places, or read the screen, the clipboard or environment variables.

## System schedules

A schedule means the same on Windows, macOS and Linux: once, every so many minutes or hours, every day, chosen weekdays or one day of the month. One the system cannot run exactly is refused with what it can do. The command is one program with its arguments; pipes, redirects and several commands go in a script file.

## When a job is unsure or reaches a cost limit

Nobody is there to ask, so a job whose request fits several files stops before its first change and tells you why. A job that reaches the cost limit you set stops and says so.

## Jobs and restarts

A job can be paused, resumed and cancelled. After a restart, an interrupted job does not carry on by itself; you decide.

## Watching without acting

"Tell me when Chrome closes" starts a watcher. It only looks, tells you once and gives up after a day.

## Typical flow

1. State an outcome and relevant constraints.
2. Inspect the plan when supervision is required.
3. Approve only the steps on the card; an approval does not cover later ones.
4. Review verified outputs and optional next-step suggestions.

## Safety boundary

Autonomy is bounded by source policy, credentials, permission tiers, approvals, timeouts, and stop controls. Background jobs may not run shell commands or write into places the system runs by itself, such as start-up folders and shell profiles. Learned models may increase caution but cannot grant permission.

## Known limitations

Not every task can recover cleanly, and not every external effect is reversible. Model quality, provider latency, application support, and missing context can still cause a plan to fail.

## Related pages

Compare this with [scripts, macros and RPA](https://www.helioxos.dev/heliox-vs-traditional-automation.md) for work that never varies. See [approval and undo](https://www.helioxos.dev/ai-agent-approval-and-undo.md) for the card, [what is refused](https://www.helioxos.dev/whitepaper.html.md) for the limits, and [browser and app control](https://www.helioxos.dev/browser-app-control.md) for the steps a job can take.

## Verify the implementation

- [Machine-readable capability catalog](https://www.helioxos.dev/capabilities.json)
- [Evidence and limitations](https://www.helioxos.dev/proof.md)
- [Source repository](https://github.com/VyomKulshrestha/Heliox-OS)

Heliox OS is MIT-licensed. [Download the current release](https://github.com/VyomKulshrestha/Heliox-OS/releases).
