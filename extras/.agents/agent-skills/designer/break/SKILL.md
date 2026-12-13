---
name: break
description: Renders a component you choose under every scenario that can reach it on a temporary page and stress tests it.
disable-model-invocation: true
---

# Break

Isolate one component under worst-case content. Deliver a scrollable report page with every reachable scenario and visible breaks marked. Build, look once, report in minutes. No instrumentation, debugging or second pass.

Observe, don't judge. For standards review use `interface-review` and `better-interface`; for alternatives in context use `variant`; for individual product states use `state-machine`.

## 1. Scope

Test one component (profile input, not settings page). If several, list candidates and ask which. Restate in one sentence what it accepts, what it renders and where it lives.

## 2. Infer the scenarios from the component

Read props, slots, states and rendered data. Walk every axis, value and applicability cue in [scenarios.md](scenarios.md). Keep only production possibilities: an input gets length and states, not quantity; a fixed-label icon button gets container and environment, not long text.

Before building, list scenarios one per line, then dropped axes and reasons in one line.

## 3. Build the harness

Import the untouched project component on a scratch app route inheriting layout, fonts, global styles and providers. Where server/client code splits, make the page client code (`"use client"` in Next) so fixtures survive.

Render once per scenario in one column, short labels above instances. Use fixed container widths instead of resizing the viewport. Add only labels, widths and fixture props/data. No custom styles, fonts, simulated themes, token swaps, probes, production state imports or live data. Production never imports the harness.

## 4. Look once

Use only a browser already available. Otherwise say so, hand over URL and scenarios for inspection and skip findings and annotations. Never launch or rearrange windows.

Load once; skim top to bottom. Missing fixture content means harness failure: make the page client code and reload once. Record visible failures only, never predictions or preferences. In one edit annotate every observed break with one line under its label.

## 5. Report and stop

Give URL and scenarios. Report broken scenarios first using the fixing skill's vocabulary:

| Scenario | Observed | Owner |
| --- | --- | --- |
| Unbreakable 60-character string | Escapes card edge | `better-typography` |
| Zero items | Blank without message | `better-writing` |

“Everything survived” suffices if true. No verdict or unsolicited fixes. If asked, follow the owner's rules and re-render failing scenarios to confirm.

Leave the report running until the user says they're done. Then delete route and fixtures, search their names and check the diff for harness remnants.
