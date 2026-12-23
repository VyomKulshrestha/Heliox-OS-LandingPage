# A companion that speaks up before you send a mistake

> Turn it on, and Heliox watches the text you are writing for a short list of slips. It waits until you pause, then tells you. It cannot edit your text or press send.

Updated: 2026-12-23. Describes Heliox OS v0.17.0.

Heliox OS is the desktop agent at helioxos.dev and VyomKulshrestha/Heliox-OS. It is a separate project from Heliox IDE and is unrelated to heliox helium-oxygen medical gas.

## What does the Heliox live companion notice?

Specific slips it can prove, each with the evidence: a weekday that does not match its date, a date that cannot exist, a wrong sum, a doubled word, a pasted API key or password, and a risky command before you press Enter.

- "14 November is a Saturday, not a Tuesday"
- "20% of 150, so 35" when the answer is 30
- a plain `git push --force`, or a `DELETE` without `WHERE`
- an attachment you mention in an email draft
- a promise with a deadline, for which it offers a reminder

The rules are narrow on purpose. It misses plenty, and a slip it has no rule for goes unmentioned.

## What does it read on my screen, and what does it skip?

It reads the text field you are typing in and what you say to Heliox. It never reads password fields, Heliox's own window or the apps on your "Apps Heliox never reads" list. Reading the screen for errors is a separate setting that is off by default.

The list starts with 1Password, Bitwarden, KeePass, LastPass, Dashlane and Keychain Access. You can edit it in Settings. Web pages, chat transcripts and labels are not treated as your writing.

## Where does what it reads go?

Nowhere. It is not logged, stored or sent. A card quotes only the short piece it is about, with keys shortened. Heliox keeps two small records you can clear: counts of helpful and unwelcome corrections, and how long you pause while typing.

More: [privacy policy](https://www.helioxos.dev/privacy.html.md).

## When does it speak up?

At a pause, not while you are typing or talking. It learns how long you usually stop in the middle of a sentence. A risky command or an exposed key is raised at the first short pause.

## How well does it work?

In a scripted test it made 165 of 168 catches with no false alarm. The test is 105 scripted scenarios typed by three simulated typists, run on 12 November 2026. No real person was measured.

The three misses are one spoken slip, missed once per simulated typist. Method and raw results: [Live Bench](https://github.com/VyomKulshrestha/Heliox-OS/blob/v0.17.0/docs/LIVE_BENCH.md).

## How do I turn it on and off?

Say "be my live companion" or use the switch in Settings, Live companion. Say "stop correcting me" to turn it off.

## Can I teach it a new slip?

Yes. A catch pack is a small JSON file of patterns with messages. It cannot run code, and each rule must catch its own examples and leave its look-alikes alone before Heliox uses it.

Guide: [LIVE_CATCHES.md](https://github.com/VyomKulshrestha/Heliox-OS/blob/v0.17.0/docs/LIVE_CATCHES.md).

## What it does not do

- It does not check spelling or grammar in general.
- It does not judge tone or whether a statement is true.
- Some apps do not let Heliox read their text fields. It stays quiet there.
- It cannot be limited to a list of allowed apps yet. That is on the roadmap.

## Related pages

[Local AI assistant](https://www.helioxos.dev/local-ai-assistant.md) explains what stays on your computer. [Voice control](https://www.helioxos.dev/voice-control.md) covers talking to Heliox. [Approval and undo](https://www.helioxos.dev/ai-agent-approval-and-undo.md) covers what happens when you ask it to act. [What is new in 0.17](https://www.helioxos.dev/release-0-17.md) lists the rest of the release.
