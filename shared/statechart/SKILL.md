---
name: statechart
description: "Check a TLA+ model of a system that moves between states, such as a product flow, a protocol, or a service, and draw it as a Mermaid statechart. The report gives the shortest path to each state that breaks a rule. Use for /statechart, or to show a bug as a path through states."
disable-model-invocation: true
---

From pstack: read `~/.agents/pstack/claude-code.md` once per session to translate Cursor names. The reader judges behavior; use their words.

## Model and run

Write the TLA+ spec, config and view in scratch space outside the repo. Pass the view with `--view` so the chart and bug paths use the reader's language.

```sh
<skill dir>/scripts/statechart SPEC.tla [--config FILE] [--view FILE] [--out DIR]
```

`scripts/statechart.ts` requires a TypeScript runtime. First run needs network for mise to install Java and TLC.

- Encode every rule agreed with the reader as an INVARIANT. Add variables for screens, results, stored values or messages as needed. Never weaken a rule to make it hold.
- Define `Next` as an action disjunction (`YouPressPlay \/ YouPressStop`) or TLC labels everything `Next`.
- No exit violates `NoDeadlock` (`CHECK_DEADLOCK` if an INVARIANT/PROPERTY owns that name). Give legitimate endings a terminal-only self-loop in `Next`, e.g. `Done == phase \in {"paid", "failed"} /\ UNCHANGED vars`; label it in `step()`.
- TLC explores beyond bugs. Bound potentially infinite models with small constants or a CONSTRAINT.

## Write the `--view` module

Export `state(vars)` returning:

- string for flat states: `v.paid ? "Paid" : "Paying"`
- array for parent states: `v.main.split(".")`
- object for parallel regions: `({ Playback: v.playback, Volume: v.volume })`

Describe observable or meaningful states, not variables. Sequences are one-based keyed objects (`v.pc[1]`); sets are arrays.

Optional exports:

- `step(action, from, to)` receives TLC action and before/after values. Label what happens (“you press play”), not code. Give equivalent transitions identical labels to share arrows. Name outcomes decided by hidden values (“roster read fails”).
- End conditional labels with reader-facing guards `[while the file loads]`. For cross-region guards let automatic `[when Offline]` labels stand: custom brackets replace them and can obscure differences.
- `group(vars)` names a phase; `colors` maps phase names to color classes. Mixed-phase chart states stay uncolored. `title` is a string.

Keep functions pure: chart and report share answers computed at most once per state or step.

## Simplify without hiding bugs

Aim for ≤20 arrows. Merge behaviorally equivalent labels and omit irrelevant detail. Within-label steps disappear; split labels for important transitions. Preserve every bug-path state and mark. Never merge different rule failures or dilute `breaks` into `mayBreak`.

Still crowded? Return `null` from `step()` for redundant arrows like global resets. Hide whole arrows only; partial suppression narrows guards. Preserve reachability from starts and at least one exit wherever the model has one. Disclose omissions.

## Read the report

- `breaks`: all underlying states violate a rule; `mayBreak`: some do. Legend combines rule names; map failures to states explicitly. Regional marks indicate every combination containing that state can fail; failing combinations without marked states mark all constituents.
- VIEW/SYMMETRY collapse equivalent states. Counts and arrows use representatives; the report notes when an arrow leads to the representative instead of the actual destination.
- TLC checks rules beyond CONSTRAINT/ACTION_CONSTRAINT but neither explores nor deadlock-checks excluded states. Even excluded steps reaching otherwise reachable states get checked. Only shortest counterexample endpoints and steps beyond bounds appear.
- TLC runs original config single-worker, removing failing rules and rerunning until clear. After first failure, reruns cap at 100,000 distinct states. Errors or cap leave “Rules not checked” unmarked and undecided. Shrink model or remove failing rules from config to retry. The cap module reorders variables, potentially changing property counterexamples.
- Inspect `tlc.out` for original output, `tlc-RULE.out` for failures without chart paths. With `-XX:+UseParallelGC`, `tlc.out` can omit plain TLC's duplicate first warning; otherwise the initial GC advice appears once.

## Hand off

Show each chart and `chart.mmd` as a `mermaid` block. Above 500 original-config TLC states, only bug paths render; no failures means no chart file. Checks, count and paths remain in the report. Shrink model for full graph.

Render with Pele only unless asked otherwise. For image requests or oversized text charts follow `references/render.md`.

Give the decision-maker one line per bug: rule, reader's sentence and numbered report path. Include model omissions, hidden steps and reproduction command with fresh `--out`.

For modeled code, replay every path against real code via tests or live repro, one step per action. Treat nonreproduction as model error until proven otherwise.
