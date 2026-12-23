# Browser and application control by an AI agent

> Heliox can open websites and installed applications, inspect supported browser interfaces, choose a likely target, act, and report what actually happened instead of declaring success after dispatch alone.

Status: **Implemented with platform limits**

## What Heliox does

- Opens URLs, navigates pages, and performs supported element-level browser actions.
- Resolves installed applications using platform-aware discovery rather than assuming an executable name.
- Uses the active task and visible context to disambiguate commands such as ‘click Launch’.
- Returns an explicit failure when the target is missing or the observed result does not match the plan.

## Worked examples

The sentences on the card are the ones v0.17.0 builds for these steps.

### Look something up

You ask: "Go to Wikipedia's artificial-intelligence page and summarize the introduction."

Heliox shows:

- Go to en.wikipedia.org in the browser.

Opening a page in Heliox's own browser is a system-level step, so it waits for approval. Reading the page after that changes nothing and does not ask.

### Click and type on a page

You ask: "Type "hello there" in the search box, then click Download."

Heliox shows:

- Type 11 characters into #q.
- Click "Download" on the page.

Each click and each typed text is its own line on the card, and you can untick one. A form Heliox submits cannot be undone.

### Close an application

You ask: "Close Notepad."

Heliox shows:

- Close Notepad (unsaved work would be lost).

Closing a window is marked destructive, so it always waits for you. Afterwards Heliox checks that the window is gone.

## Two kinds of browsing

"Open this page" can use your normal browser, as if you had clicked a link. To read, click or fill in a page, Heliox uses its own Chromium, an optional part you choose at setup.

## Finding the right app

Heliox looks for an installed application by its display name. A missing or ambiguous name fails with a message. It does not open the closest guess.

## Addresses it will not follow

A password or token inside a web address is taken out and the request stops. An address on your own network is reached only when you named it, and the card shows it.

## Typical flow

1. Describe the outcome, not an implementation detail.
2. Heliox selects a registered browser or application action.
3. Risky or consequential actions pause for approval.
4. A verifier or executor result determines the final status.

## Safety boundary

Sending messages, making purchases, changing accounts, and other external effects can be irreversible. Heliox keeps these actions inside permission and approval gates. Its own browser goes through the same address check as its HTTP requests: a local network address is reached only when you asked for it, and the approval card names it.

## Known limitations

Heliox does not understand every third-party interface. Dynamic pages, anti-bot controls, inaccessible elements, missing credentials, and unsupported applications can block execution.

## Related pages

The [approval and undo page](https://www.helioxos.dev/ai-agent-approval-and-undo.md) explains the card. For repeated pages, compare with [scripts and RPA](https://www.helioxos.dev/heliox-vs-traditional-automation.md). You can also [ask by voice](https://www.helioxos.dev/voice-control.md), or leave a longer task to a [background job](https://www.helioxos.dev/autonomous-workflows.md).

## Verify the implementation

- [Machine-readable capability catalog](https://www.helioxos.dev/capabilities.json)
- [Evidence and limitations](https://www.helioxos.dev/proof.md)
- [Source repository](https://github.com/VyomKulshrestha/Heliox-OS)

Heliox OS is MIT-licensed. [Download the current release](https://github.com/VyomKulshrestha/Heliox-OS/releases).
