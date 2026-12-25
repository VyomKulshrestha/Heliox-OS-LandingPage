# Is Heliox OS safe?

Version 1.3, 25 December 2026, for Heliox OS v0.18.0.

Heliox can change files, run code and control applications, so it shows the plan before anything runs and risky steps wait for you to press Approve. No software that acts on your computer is free of risk: read the approval card, keep backups, and do not run Heliox as administrator or root for ordinary work.

## What checks a plan

Each step gets a permission tier and a risk score in code. Three reviewers can then look at the plan:

- a second model checks the plan against your words, before it runs whenever a step could do harm;
- a safety reviewer reads the plans the risk score marks as dangerous;
- an optional local model, Gnomon, can ask for one more check.

A reviewer can stop a plan or ask for your approval. None can remove an approval a step needs. The approval card says in one sentence what each step will do and marks it "Can undo" or "Can't undo". A step that cannot be done, such as one on a protected folder, is named on the card with the reason. Only the other steps run, and the receipt counts the ones left out as not done.

## Execution controls

- Actions are classified from read-only through root-level risk, and higher-risk actions require confirmation.
- Interactive, autonomous, voice, gesture, background and specialist sources have enforced permission floors and deny lists. Per-task overrides can narrow authority and cannot widen it.
- Plans are schema-validated. Risky plans can receive a critic review, a simulation report, a learned-risk warning and explicit confirmation.
- Undo puts back recorded file, clipboard, environment-variable, volume and brightness changes, leaves alone what you changed since, and names what it could not put back.
- Snapshots are used where a supported backend exists. A required snapshot fails closed when unavailable.

## What always asks, and what is refused

- Asks every time: shell commands, scripts, code outside the isolating container, and any write into a place the system runs by itself, such as start-up folders, the task scheduler, shell profiles and LaunchAgents.
- Spoken requests: a spoken "yes" approves nothing and a spoken "no" denies. You approve in the window, with a click or the keyboard, or with a thumbs-up in front of a visible card when camera gestures are on. Administrator steps, system schedules and local network addresses stay refused for spoken requests.
- Background jobs and triggers may do only what whoever started or made them could do directly.
- System schedules: a scheduled command is one program with its arguments, obeys the commands you blocked in Settings and is refused when it asks for administrator rights. A task Heliox does not recognise as its own is never replaced.
- A password or token inside a web address is taken out and the request stops. A local network address is reached only when you asked for it, and the card names it.
- Every task that ran actions leaves a signed receipt you can check.

The rules are published in [SECURITY_DESIGN.md](https://github.com/VyomKulshrestha/Heliox-OS/blob/v0.18.0/docs/SECURITY_DESIGN.md).

## What Heliox may read by itself

You choose: "Every app except these", "Only these apps" or "None for now". A new install reads no app by itself before you answer. The choice is checked on every read, every change is recorded and shown in Settings, Your data, and a change that lets Heliox read more waits for your approval in the window. Password fields, password managers and what is in Heliox's own window are never read.

Once your choice allows it, the name and title of the window in front go with your request to the model you chose: to the provider with a cloud model. With a model on your computer they stay there, unless a cloud provider you also set answers in its place. Details: [privacy policy](https://www.helioxos.dev/privacy.html.md).

## Credential storage

Heliox stores API credentials through Windows Credential Manager, macOS Keychain, or a Secret Service-compatible Linux keyring. It does not fall back to a machine-derived application vault when secure credential storage is unavailable. Secrets are redacted from application logs, but users remain responsible for their operating-system account and third-party providers.

## External communication

When a user configures an external model or integration, the desktop daemon connects directly to that provider over its HTTPS API rather than through a Heliox-operated prompt proxy. The selected provider also governs transport, retention, authentication, regional processing and availability. Local-only operation is available for supported models and tasks.

## Auditing

Heliox maintains local execution records and separate HMAC-SHA256 hash-chained audit stores for security-sensitive gateway and permission decisions. These records improve tamper detection but cannot make a compromised computer trustworthy.

## Known boundaries

The installers are not code-signed or notarised yet. 6 of the 106 actions that change something have no independent check afterwards. Messages, web form submissions, shell commands and package changes can never be undone.

Heliox is security-sensitive automation software, not a formally verified security boundary. Platform protections differ. The optional syscall guard is Linux-specific, desktop permissions require operating-system consent, external effects can be irreversible, and hardware-dependent features require testing on the user's device. Learned models can add caution but cannot remove deterministic warnings or grant authority.

## Reporting

Report vulnerabilities privately at https://github.com/VyomKulshrestha/Heliox-OS/security/advisories/new. Do not disclose an unpatched vulnerability in a public issue.

Related pages: [approval and undo in detail](https://www.helioxos.dev/ai-agent-approval-and-undo.md), [what a background job may do](https://www.helioxos.dev/autonomous-workflows.md), [why the installer shows a warning](https://www.helioxos.dev/download.md) and [what stays on your computer](https://www.helioxos.dev/privacy.html.md).
