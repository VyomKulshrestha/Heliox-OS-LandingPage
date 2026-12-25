# A local AI assistant for your computer

> Heliox OS is a Jarvis-style assistant you can type or talk to. With a model running on your own computer, your words, the conversation and your profile stay there. This page says what that covers and where it stops.

Updated: 2026-12-25. Describes Heliox OS v0.18.0.

Heliox OS is the desktop agent at helioxos.dev and VyomKulshrestha/Heliox-OS. It is a separate project from Heliox IDE and is unrelated to heliox helium-oxygen medical gas.

## What stays on my computer?

With a model on this computer, your words, the earlier turns of the conversation, your profile and the plan all stay on it. If you also set a cloud provider, a request the local model does not answer goes there. Speech recognition and Heliox's own voices always run on your computer.

| Part | Model on this computer | Cloud model |
| --- | --- | --- |
| What you type or say | Stays | Sent to the provider you chose |
| Earlier turns of the conversation | Stay | Sent |
| Your profile | Stays | Your name and answer style go with each turn, and other lines when they bear on your words. You can turn this off. |
| The name and title of the window in front | Stay | Sent with your request, once you have let Heliox read that app |
| Speech recognition and Heliox's voices | On this computer | On this computer |
| Logs, receipts and undo copies | On this computer | On this computer |

Source: [what leaves the machine](https://github.com/VyomKulshrestha/Heliox-OS/blob/v0.18.0/docs/INTERACTION_MODEL.md).

## Is Heliox OS a local AI operating system?

No. Heliox OS is an application that runs on Windows, macOS or Linux. With a local model through Ollama or the built-in llama.cpp runner, planning runs on your computer, and so do speech recognition and Heliox's own voices. Downloading Heliox and the models needs a network.

## Which apps may Heliox read by itself?

You choose. Setup asks "Which apps may Heliox read?" with nothing preselected: "Every app except these", "Only these apps" or "None for now". On a new install Heliox reads no app by itself before you answer. Once your choice allows it, the name and title of the window in front go with your request to the model you chose: to the provider with a cloud model. With a model on your computer they stay there, unless a cloud provider you also set answers in its place.

After any answer, Heliox never reads password fields, password managers or what is in its own window. It reads nothing from an app it cannot name. More: [which apps an assistant may read](https://www.helioxos.dev/choose-which-apps-ai-can-read.md).

## Does an Ollama server on another machine count as local?

No. Heliox treats a model as local only when the request cannot leave this computer. An Ollama server at another address, even on your home network, is handled like a cloud model, and Settings tells you so.

## What still needs an internet connection?

Downloading Heliox, its parts, the voices and the model. After that, anything online by nature: web pages, mail, calendars on a server and other connected services.

Heliox's voice model is fetched the first time it speaks: about 225 MB for Pocket TTS or 330 MB for Kokoro. Without a network at that moment it answers in the system's voice.

## How do I set up Heliox OS with Ollama?

Install Ollama and download a model with it, install Heliox OS, then choose Ollama and that model on the first-run screen or in Settings.

- Install [Ollama](https://ollama.com/) and pull a model that fits your memory.
- [Download Heliox OS](https://www.helioxos.dev/download.md) and press "Set up Heliox". Tick Voice if you want to talk to it.
- Choose the local model. Heliox's sample configuration uses `llama3.1:8b`.
- Try a request that only reads, such as "Show me my system information."

## What works without any model?

Built-in commands: reminders, timers, notes, a to-do list, sums, unit conversions, the time in about 60 cities, "what did I download today" and "why is my computer slow". They are answered in code.

The [live companion](https://www.helioxos.dev/live-companion.md) also finds its slips in code, without a model call.

## How fast is it with a local model?

Not published. The response times Heliox publishes, 1.48 to 2.10 s median and up to 4.33 s, were measured on 24 November 2026 with a cloud talk model on one laptop, so they do not describe a local model.

A local model's speed and quality depend on the model and on your memory, processor and graphics card.

## Is it a voice assistant like Jarvis?

It listens, answers out loud and carries out requests on your computer. It has 162 declared kinds of action, asks before risky ones, and a spoken yes never approves a step.

See [voice control](https://www.helioxos.dev/voice-control.md) for what to say and [approval and undo](https://www.helioxos.dev/ai-agent-approval-and-undo.md) for how it asks.
