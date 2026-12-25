# Heliox OS Privacy Policy

Effective December 25, 2026.

## Local-first execution

The Heliox daemon, action execution, permission checks, audit records, settings, learned preferences, and supported local speech or vision components run on the user's device. Heliox does not operate a central prompt or telemetry service.

Local-first does not mean every configured feature is offline. Network actions, integrations, model downloads, and cloud model providers communicate with their respective external services when the user enables or invokes them.

## External model providers

Users can configure providers such as Anthropic Claude, OpenAI, Google Gemini, OpenRouter, or Meta. OpenRouter can route a request to the exact catalog model ID the user selects, including current DeepSeek IDs. Prompts and the context needed for a requested task are sent directly from the device to the selected provider. Depending on the feature, that context can include user instructions, the name and title of the window in front, extracted screen text, screenshots, files, or action results. Heliox does not proxy those requests through a Heliox-operated server. The provider's privacy, retention, account, routing, and billing terms apply.

Heliox can also invoke an officially authenticated Codex or Claude Code CLI as a text-only planning helper. Heliox checks CLI status but does not read or copy provider OAuth files. Prompt context is still sent to the selected provider under that provider's account, retention, model-access, quota, and privacy terms. Provider tools are disabled or rejected; Heliox retains plan validation, policy, approvals, execution, and verification.

## Which apps Heliox may read by itself

Setup asks "Which apps may Heliox read?" with nothing preselected. Settings, Live companion changes the answer. The short version is on the page about [choosing which apps an assistant may read](https://www.helioxos.dev/choose-which-apps-ai-can-read.md); the [live companion](https://www.helioxos.dev/live-companion.md) page says what that feature does with it.

- "Every app except these": Heliox may read any app in front, except the ones you list. The list starts with 1Password, Bitwarden, KeePass, LastPass, Dashlane and Keychain Access.
- "Only these apps": Heliox reads nothing from an app that is not on your list.
- "None for now": Heliox reads no app by itself.

On a new install Heliox reads no app by itself before you answer: not the name or title of the window in front, not the screen and not the clipboard. An install updated from an earlier version keeps "Every app except these", with the list it had.

Reading means that Heliox looks by itself, every few seconds, at the name and title of the window in front. It also compares a small picture of the screen with the one before, to see that something changed; that picture is not saved or sent. The live companion, clipboard history and supervision are off until you turn them on. They also read the text in the field you are typing in, what you copy, or the text on the screen.

Where it goes: once your choice allows it, the name and title of the window in front go with your request to the model you chose: to the provider with a cloud model. With a model on your computer they stay there, unless a cloud provider you also set answers in its place. The names of the last few apps in front go with it, as far as your choice allows them.

- Never read, whatever you answer: password fields, password managers and what is in Heliox's own window. Heliox also reads nothing from an app it cannot name.
- The choice is checked on every read. It holds for the live companion, screen awareness, the activity timeline, clipboard history, supervision, app reminders, focus heads-ups and what the model is told about the app in front.
- Every change is written to a record on your computer, shown in Settings, Your data, where you can export or clear it. A change that lets Heliox read more waits for your approval in the window.
- Choosing to read less deletes nothing. Names recorded earlier stay until you clear "Activity timeline" and "Apps and windows Heliox noted" in Your data.
- Heliox still does what you ask. "Close this window" and "what app am I in?" work after any answer, because it looks once, for that request alone. A step you ask for in an app is not governed by the choice, and a screenshot or screen reading you ask for shows whatever is on the screen.

## Telemetry and local records

The current release contains no first-party analytics or automatic crash-reporting service. Local logs and audit databases exist for inspection and diagnosis and remain on the device unless the user exports or shares them. Operating systems, providers, integrations, registries, and dependencies can have separate telemetry policies outside Heliox's control.

## Credentials and sensors

Credentials are stored through Windows Credential Manager, macOS Keychain, or a Secret Service-compatible Linux keyring. Heliox fails closed when secure credential storage is unavailable.

Camera, microphone, gaze, gesture, screen-supervision, and neural-research features are opt-in. They can create local runtime state or consented recordings as described by their settings. Users should review those controls before enabling always-on sensors.

## Undo copies, task receipts, and your day

Since v0.15.0, Heliox keeps the following personal stores on the user's computer. None of them is sent to a Heliox server, and no model reads the activity timeline, task receipts, or undo history to answer questions about your day.

- Undo copies: before Heliox writes, moves, copies or deletes a file, replaces the clipboard, sets an environment variable, or changes the volume or brightness, it keeps what it needs to reverse that change. Copies are pruned after 7 days by default and when they pass 2048 MB. Clipboard text and earlier environment-variable values are kept in memory only and are gone after a restart.
- Task receipts: an Ed25519-signed, hash-chained record of each task that ran actions. Parameters and outputs are stored only as SHA-256 hashes. The signing key is kept in the operating-system credential store, or in Heliox's private configuration folder where no credential store exists.
- Activity timeline (off by default): which app and window title were in front, and when, only for apps you let Heliox read. It never stores pixels or screen text, and it skips password managers and private or incognito windows. Data is deleted after 7 days by default. The daily brief and usage nudges, also off by default, read from it.
- Apps Heliox noted: the names of apps, without window titles, that suggestions are based on. "Apps and windows Heliox noted" in Your data clears them.
- Notes, reminders, voice shortcuts, saved app setups (app names only, without window titles or file names), usage nudges, and quiet hours.

Undo copies, receipts, and the timeline live in folders that Heliox actions may not read or change. Settings → Your data shows each store with its size and a Clear button, and "forget my activity from the last hour" removes that stretch of the timeline. Backups go to the Downloads folder and never include settings, the daemon token, API keys, the receipt signing key, or undo copies; the timeline is included only when the user ticks it.

Requests from a paired Air Handoff phone are off by default. A request waits on the computer for Run, the phone receives only the task's short encrypted result, and the phone can never approve or deny anything.

## To-dos, habits, clipboard history, and generated passwords

Since v0.16.0, Heliox also keeps the following stores on the user's computer. None of them is sent to a Heliox server. Each appears in Settings → Your data with its size and a Clear button, and each is included in backups.

- To-do list: the things on your list, done or not.
- Habits: when you logged each habit.
- Focus history: when each focus session started and ended.
- Snippets: named text you saved to copy again. Text that looks like a password, key, token or card number is never saved as a snippet.
- App reminders: reminders that wait for an app or site to come to the front. Heliox compares the front app name and window title with the waiting reminders every ten seconds and records nothing.
- Focus distractions: the apps or sites you asked to hear about during focus. The window in front is compared with that list and then forgotten; nothing is blocked or recorded.

Clipboard history is off by default. When turned on, it keeps the last 25 pieces of text you copied for up to eight hours, in memory only: it is never written to disk or included in a backup, and a restart or turning it off forgets it. Nothing is kept while a password manager, a private browsing window or an app you do not let Heliox read is in front, and text that looks like a password, API key, token, private key or card number is never kept, saved as a snippet or read aloud. On Windows, Heliox opens the clipboard only after the system reports a change.

A generated password goes to the clipboard and nowhere else. It is not spoken, shown in the reply or chat, written to disk or kept in clipboard history.

Watchers, the computer health check, the file finder and focus heads-ups only read. Watchers look at process, battery, processor and Downloads-folder state, live in memory and give up after a day. The file finder reads folder listings and file dates in your own folders, skips the inside of code repositories and opens nothing.

## The live companion

The live companion is off until you turn it on. When on, it checks the text field you are typing in and what you say to Heliox, and shows a card when it notices a slip.

- It reads only in the apps your choice covers, and never password fields, password managers or Heliox's own window.
- What it reads is not logged, stored or sent. The name and title of the window in front are separate and go with your requests, as described above. A notification carries only the short piece of text it is about, with keys shortened.
- With a model on this computer, the end of the field you are typing in can go to it with a question you ask Heliox. A cloud model gets only the app's name, unless you set `share_screen_text` to "on" in the settings file.
- It keeps two things, both listed in Settings, Your data with a Clear button: a count of helpful and unwelcome corrections, and how long you pause while typing. Neither contains text.
- Reading the screen for errors is a separate setting, off by default. On Windows and macOS it covers only the window in front. On Linux with X11 it reads the screen only while every window on it is one Heliox may read, and not at all with "Only these apps". On Wayland the screen is not read.

## Verification

The MIT-licensed source can be inspected at https://github.com/VyomKulshrestha/Heliox-OS. Implementation-specific security and data boundaries are documented in the repository's `SECURITY.md` and `docs/ARCHITECTURE.md` files.
