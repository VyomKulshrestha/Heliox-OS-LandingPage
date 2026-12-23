# Background jobs and desktop workflows with approvals

> Heliox can plan multi-step work, run independent actions, recover durable tasks, and offer a next step. High-risk or irreversible steps stay behind your approval.

Status: **Implemented with bounded autonomy**

## What Heliox does

- Breaks a goal into registered actions and routes them to specialist agents.
- Runs independent work concurrently within configured resource and agent limits.
- Stores durable job state so supported tasks can recover after interruption.
- Limits a background job to what whoever started it could do directly. A trigger's stored steps obey whoever made the trigger, when it is made and at every fire.
- Uses narration, proactive suggestions, and learned risk as advisory companion signals.

## Typical flow

1. State an outcome and relevant constraints.
2. Inspect the plan when supervision is required.
3. Approve only the steps on the card; an approval does not cover later ones.
4. Review verified outputs and optional next-step suggestions.

## Safety boundary

Autonomy is bounded by source policy, credentials, permission tiers, approvals, timeouts, and stop controls. Background jobs may not run shell commands or write into places the system runs by itself, such as start-up folders and shell profiles. Learned models may increase caution but cannot grant permission.

## Known limitations

Not every task can recover cleanly, and not every external effect is reversible. Model quality, provider latency, application support, and missing context can still cause a plan to fail.

## Verify the implementation

- [Machine-readable capability catalog](https://www.helioxos.dev/capabilities.json)
- [Evidence and limitations](https://www.helioxos.dev/proof.md)
- [Source repository](https://github.com/VyomKulshrestha/Heliox-OS)

Heliox OS is MIT-licensed. [Download the current release](https://github.com/VyomKulshrestha/Heliox-OS/releases).
