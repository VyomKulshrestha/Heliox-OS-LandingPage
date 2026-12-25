# What does Heliox OS cost?

> Nothing. Heliox OS is free, MIT-licensed open-source software. What can cost money is the AI model you choose to connect, and that bill comes from the model's provider.

Updated: 2026-12-25. Describes Heliox OS v0.18.0.

Heliox OS is the desktop agent at helioxos.dev and VyomKulshrestha/Heliox-OS. It is a separate project from Heliox IDE and is unrelated to heliox helium-oxygen medical gas.

## Is Heliox OS free?

Heliox OS is free and MIT-licensed, with no Heliox subscription. If you use your own model key, the provider bills you at its own price and Heliox adds nothing. A local model has no per-request charge and uses your computer's memory, storage and electricity.

The desktop app, the Python daemon, the action system, local records and the plugin framework are all under the MIT license.

## What does each choice cost?

Heliox adds no charge to any of these. What you supply differs.

| Choice | Heliox charges | What you supply |
| --- | --- | --- |
| Local model through Ollama or the built-in llama.cpp runner | Nothing | The model download, storage, memory, processor or graphics time, and electricity |
| Your own key: OpenAI, Gemini, Claude, OpenRouter or Meta | Nothing | The provider's usage charges at the provider's current price |
| Existing Codex or Claude subscription | Nothing | An eligible provider plan, sign-in through the official command-line tool, and that plan's quota |
| Kokoro or Pocket TTS voice | Nothing | The optional download, storage, processor time, and memory while it speaks |
| The operating system's own voice | Nothing | A compatible system voice |
| Voice, gesture or gaze input | Nothing | A compatible microphone or camera |
| EEG research | Nothing | Nothing extra for synthetic or recorded signals; a separately bought headset for live work |

## How much will a model key cost me?

That is your provider's price, and it depends on the model and on how much you use it. This page does not estimate it, because Heliox does not control provider prices.

- [OpenAI API pricing](https://openai.com/api/pricing/)
- [Anthropic pricing](https://www.anthropic.com/pricing)
- [Gemini API pricing](https://ai.google.dev/gemini-api/docs/pricing)
- [OpenRouter model catalog](https://openrouter.ai/models)

Settings has a monthly budget, and you can set a limit for one task.

## Can I see what a task has cost, and stop it at a limit?

Yes. The plan and approval cards show what the request has spent on model calls so far. With a cloud provider you can set a limit in dollars for one task or for every task. At the limit the task pauses before its next model call and goes on only when you answer in the window.

The card reads, for example, "Spent so far: $0.035. No estimate yet." Once 5 earlier tasks with the same models and the same number of steps that call a model have finished, it adds the range those cost. The result shows the measured cost, and "What did that task cost?" gives the same figures.

- The limit for every task is "Ask before a task costs more than (USD)" in Settings. It is off until you set it.
- A background job stops at the limit and says so.
- A local model has no charge to show, and a subscription counts against its own limits. For a model without a known price the card gives tokens.
- The line covers model calls only.

## How do I use Heliox OS without paying anyone?

Use a local model, a local or system voice, and no paid integrations. Electricity, internet, storage and hardware still cost what they cost.

Built-in commands such as reminders, to-dos and sums need no model at all.

## Is there a paid Heliox plan?

No paid hosted Heliox plan or price has been announced. If one is introduced, this page must state the price, what is included, where the data goes and how it relates to the free core.
