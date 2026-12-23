# Heliox OS vs scripts, macros, and RPA

> Traditional automation is often the right answer. Heliox adds language-driven planning and cross-tool coordination when a fixed script is too rigid, but it also adds model uncertainty that deterministic automation avoids.

Last fact-checked: **2026-12-23**. Product capabilities and availability change; follow the linked first-party sources for current details.

## Side-by-side

| Criterion | Heliox OS | Traditional automation |
| --- | --- | --- |
| Input | A request in plain language, typed or spoken. | Explicit code, selectors, rules, macros, or recorded steps. |
| Behavior | Writes a plan from 162 declared kinds of action and shows it before it runs. | Repeats a predefined procedure; behavior is predictable when inputs and environment stay stable. |
| Failure mode | Can misunderstand intent, select a poor plan, or hit model/provider latency in addition to ordinary tool failures. | Usually fails at a known step because an input, selector, dependency, or environment changed. |
| Verification | 85 of the 106 actions that change something have an independent check afterwards; the coverage of every action is published. | Uses whatever assertions, exit codes, tests, or human review the author designed. |
| Governance | Permission tiers, approval cards, undo for recorded changes, signed task receipts and audit records. | Governance varies from a personal script to enterprise RPA controls and change management. |
| Maintenance | Registry and integrations still require maintenance; language may absorb some variation but cannot eliminate drift. | Selectors, APIs, dependencies, and business rules must be updated explicitly. |
| Best fit | Variable, multi-application work where intent is easier to state than every step and supervision is acceptable. | High-volume, stable, well-specified processes where repeatability and low variance matter most. |

## Practical choice

Use deterministic automation for stable high-volume procedures. Use Heliox for variable tasks that benefit from planning, explanation, and human interruption. You can also ask Heliox to run a script you already trust; shell commands and scripts ask every time.

See also [background jobs and triggers in Heliox](https://www.helioxos.dev/autonomous-workflows.html), [browser and app control](https://www.helioxos.dev/browser-app-control.html), [approval and undo](https://www.helioxos.dev/ai-agent-approval-and-undo.html) and [other open-source agents](https://www.helioxos.dev/open-source-computer-use-agents.html).

## Sources

- [Heliox capability catalog](https://www.helioxos.dev/capabilities.json)
- [Heliox evidence and limitations](https://www.helioxos.dev/proof.md)
- [Heliox security overview](https://www.helioxos.dev/whitepaper.html.md)

This page compares documented product scope, not every possible configuration, extension, preview, or future feature. Corrections can be proposed in the [Heliox repository](https://github.com/VyomKulshrestha/Heliox-OS).
