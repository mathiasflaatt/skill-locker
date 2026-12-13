---
name: writing-for-agents
description: Use when creating or editing skills, AGENTS.md, CLAUDE.md or agent reference documents.
---

Write for a repeatable **process**, not identical output. For skills, read [SKILL-MECHANICS.md](SKILL-MECHANICS.md) for frontmatter, invocation and routing.

## Route by branch

A **context pointer** names material outside the current context and says when to read it. Examples: a skill description or an `AGENTS.md` line pointing to a guide. Its wording decides whether the agent reaches the material. If a required guide gets skipped, sharpen the pointer before inlining the guide.

Front-load the leading word. Name what the target provides and give one trigger per distinct branch (a case that changes the path through the document). Collapse synonyms. Cut identity already clear from the name. Check that every required branch has a route.

Balance two costs:

- **Context load:** always-loaded text consumes tokens and attention every turn, even when unused. Prune pointers harder than bodies.
- **Cognitive load:** people must remember what exists and when to invoke it. Material without a pointer relies entirely on human memory. Spend that effort where human judgment matters.

## Arrange steps and reference

1. **Steps** give actions in execution order.
2. **In-file reference** holds rules and facts needed across paths. A flat set of peer review rules can stand alone; don't invent a sequence.
3. **Disclosed reference** lives elsewhere, behind a conditional pointer. Keep common needs inline; move branch-specific detail to the branch that needs it.

Progressive disclosure protects the sequence. Too much inline reference buries actions; too much indirection hides essentials. Co-locate each concept's definition, rules and exceptions. Even unique, relevant text can sprawl: split by branch or sequence until each path carries only what it needs.

## Define done

End each step with an observable, exhaustive completion criterion. Check both:

- **Clarity:** can the agent distinguish done from not done? Visible later steps invite premature completion. Sharpen vague boundaries first. If a fuzzy boundary is unavoidable and runs actually rush it, hide subsequent steps across a real context boundary (handoff or subagent). An inline call doesn't clear context. Merging sequences can restore the distraction.
- **Demand:** does the criterion require the necessary digging? “Account for every modified model” requires more than “produce a change list.” Apply the same test to reference-only material: require every applicable rule to be checked.

Split by invocation when a distinct trigger or another skill needs independent access. Weigh discovery against the permanent cost of another description.

## Choose leading words

A **leading word** compresses a familiar concept into a reusable cue. Prefer terms the model already knows; define new ones clearly. Repeat the cue, not its definition. Match language across prompts, code, pointers and bodies so the same cue drives both invocation and execution.

For example, a *tight* feedback loop suggests fast, deterministic, low-overhead work. A loop that goes *red* on the bug gives a sharper gate than one “you believe in.”

State the desired behavior directly. Negation can prime the very behavior being discouraged. Reserve prohibitions for hard guardrails and pair each with the safe action.

## Prune

- Give each meaning one authoritative home. Duplicating rules inflates their apparent priority and lets copies drift.
- Treat configuration, directory layout, scripts and `--help` as sources of truth. Cache only expensive lookups. Keep unwritten conventions, reasons and surprising constraints.
- Check each line against the current task and environment. Remove stale instructions and exposition; disclose relevant but conditional detail.
- Delete no-ops rather than polishing them. Would the target model behave differently without this sentence? When uncertain, compare runs. Replace weak cues like “be thorough” with a precise demand, then check that it changes behavior.
