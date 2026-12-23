# Plugins for Heliox OS, and what to check first

> Plugins add actions and integrations through declared manifests. The public marketplace is repository-governed so a submission can be reviewed, tested, and distributed without rebuilding the desktop application for every listing change.

Status: **Implemented with moderated catalog**

## What Heliox does

- Lists approved marketplace packages from a versioned public catalog.
- Verifies package files against approved SHA-256 metadata during installation.
- Shows requested capabilities before the plugin becomes active.
- Allows contributors to propose marketplace entries through a reviewed pull request.

## Worked examples

The sentences on the card are the ones v0.17.0 builds for these steps.

### Weather

You ask: "What's the weather in Lisbon?"

Heliox shows:

- Run the plugin tool get_weather. I can't tell in advance what it changes.

The weather plugin declares two tools, one network domain and no credentials. Heliox cannot know what a plugin's code does, so the card says so.

### Turn off a light

You ask: "Turn off the kitchen light."

Heliox shows:

- Run the plugin tool ha_set_light. I can't tell in advance what it changes.

The Home Assistant plugin declares your server's address and token as credentials, and marks itself as able to change things. It therefore cannot run straight from the marketplace page; it goes through a plan and a card.

## What the card warns about

A plugin runs "in a process of its own with your own access: the limits its plugin declares are checked inside that process and do not stop every file, network or program it could reach." Install plugins you would trust as programs.

## What happens at install

Heliox shows the declared capabilities, downloads only the files in the reviewed catalog, checks each one's SHA-256 and signs the installed copy so a later change is noticed.

## Publish your own

Send a pull request with the plugin folder and its catalog entry. A maintainer reviews it, and merging publishes it without a new app release. A plugin only for yourself can be created in the app.

## Typical flow

1. Author a plugin and its manifest.
2. Submit the package metadata through the marketplace contribution path.
3. Pass automated validation and maintainer review.
4. Users install the approved, integrity-checked package from the app.

## Safety boundary

Marketplace approval does not make arbitrary plugin code harmless. Plugins remain constrained by declared capabilities and Heliox's runtime policy, and sensitive integrations still require user credentials.

## Known limitations

Platform dependencies, external API changes, revoked credentials, and plugin-specific bugs can prevent a listed integration from working. Availability is not a guarantee of every third-party service.

## Related pages

To connect tools from other MCP servers instead, see the [developer page](https://www.helioxos.dev/developers.md). The [security page](https://www.helioxos.dev/whitepaper.html.md) covers what always asks, [approval and undo](https://www.helioxos.dev/ai-agent-approval-and-undo.md) covers the card, and [voice control](https://www.helioxos.dev/voice-control.md) covers asking for a plugin out loud.

## Verify the implementation

- [Machine-readable capability catalog](https://www.helioxos.dev/capabilities.json)
- [Evidence and limitations](https://www.helioxos.dev/proof.md)
- [Source repository](https://github.com/VyomKulshrestha/Heliox-OS)

Heliox OS is MIT-licensed. [Download the current release](https://github.com/VyomKulshrestha/Heliox-OS/releases).
