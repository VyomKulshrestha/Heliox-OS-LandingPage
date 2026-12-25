# An MCP server that controls your computer and asks you first

> Heliox OS has a local MCP server. An MCP client on your computer can hand it a desktop task. Heliox plans the task, shows it in its own window and waits for your approval before anything runs.

Updated: 2026-12-25. Describes Heliox OS v0.18.0.

Heliox OS is the desktop agent at helioxos.dev and VyomKulshrestha/Heliox-OS. It is a separate project from Heliox IDE and is unrelated to heliox helium-oxygen medical gas.

## What does the Heliox OS MCP server do?

It lets an MCP client on your computer send a desktop task to the running Heliox OS app. Heliox plans the task against the current state, shows it in its own window and waits for your approval, even for an action that would run without asking if you had typed the request yourself.

The task then goes through the same reviews, checks and [receipt](https://www.helioxos.dev/ai-agent-approval-and-undo.html#receipts) as any other. It works the same way on Windows, macOS and Linux.

## How do I set up the Heliox OS MCP server?

Install and start the Heliox OS desktop app, then add a server to your MCP client with the command uvx and the arguments pilot-daemon and mcp. The server uses standard input and output, starts no daemon and opens no port.

As a host configuration:

`{"mcpServers": {"heliox-local": {"command": "uvx", "args": ["pilot-daemon", "mcp"]}}}`

- `uvx` comes with [uv](https://docs.astral.sh/uv/), which you install separately. It runs [pilot-daemon](https://pypi.org/project/pilot-daemon/) from PyPI, version 0.18.0 or later.
- Where the package is installed already, `pilot-daemon mcp` or `heliox-mcp` runs the same server.
- While Heliox is not running, the server still lists its tools and each call says that it cannot connect. Once Heliox runs, the next call works without a restart.

The app itself is on the [download page](https://www.helioxos.dev/download.md).

## Which tools does it offer?

Nine. Submitting returns an identifier, and the client asks for the status until the task has finished.

| Tool | What it does |
| --- | --- |
| `heliox_health` | Checks the connection to Heliox |
| `get_heliox_system_status` | Reads the current system status |
| `list_heliox_capabilities` | Lists the actions and specialists |
| `preview_heliox_task` | Shows a plan without running anything. Submitting plans again, so the preview is not binding. |
| `submit_heliox_task` | Hands over a task |
| `get_heliox_task_status` | Reports progress, a waiting approval and the end state |
| `cancel_heliox_task` | Cancels a task that came through MCP |
| `score_heliox_typed_decision` | Research only, off until you enable it: local scores for one question, never an approval |
| `score_heliox_typed_questions` | Research only, off until you enable it: the same for up to 64 questions |

## Can the MCP client approve its own actions?

No. There is no approval tool, so a model or another program cannot approve what it proposed. Every action it submits waits for your answer in the Heliox window.

The tools that only read, such as the status and the list of actions, answer without a card.

What the card shows: [approval and undo](https://www.helioxos.dev/ai-agent-approval-and-undo.md).

## What can it not do?

- Run arbitrary JavaScript in the browser, write to the registry, shut down, restart or log out, or ask for administrator rights.
- Change Heliox's settings, store a key or call the daemon's raw execute method.
- Check or cancel tasks that did not come through MCP.
- Connect to a Heliox on another computer.

## Is this the same as the public documentation server?

No. The server at helioxos.dev/api/mcp looks up documentation, actions and releases, only reads, and cannot reach any computer. The local server runs on your computer and works with your Heliox app.

The documentation server is described on the [developer page](https://www.helioxos.dev/developers#mcp).

## Can Heliox OS use my own MCP servers too?

Yes. Heliox can call tools on local MCP servers you list in mcp_servers.json in its config folder. A tool its server marks read-only runs at once; every other tool asks, with its arguments shown.

The format is in [MCP.md](https://github.com/VyomKulshrestha/Heliox-OS/blob/v0.18.0/docs/MCP.md).

## Known limits

- The Heliox desktop app has to be running, and someone has to be there to approve.
- The project publishes no list of compatible clients. A client has to be able to start a local server over standard input and output.
- 6 of the 106 actions that change something have no independent check afterwards.
- The installers are not code-signed yet.

## Related pages

[Developers](https://www.helioxos.dev/developers.md) covers the public API and the command line. [Questions and answers](https://www.helioxos.dev/faq.md) covers cost and models. Source: [MCP.md](https://github.com/VyomKulshrestha/Heliox-OS/blob/v0.18.0/docs/MCP.md).
