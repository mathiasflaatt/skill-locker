---
name: how
description: "Use for \"how does X work\", code walkthroughs before changing something, and placement / ownership / layering questions (\"where should this live\", \"which package owns this\", \"is this the right layer\"). Explains subsystem architecture, runtime flow, onboarding mental models. Use why for motivation."
disable-model-invocation: true
---

Map Cursor names via `~/.agents/pstack/claude-code.md` once/session. Aim for senior onboarding, not annotated source. State ambiguous interpretations and proceed.

Spawn every Task subagent with `subagent_type: generalPurpose` and `readonly: true`. Choose reasoning and fast or standard speed per **poteto-mode** Subagents. Set `model` from `pstack-models.mdc`: `how explorer` (default `grok-4.7-xhigh-fast`), `how explainer` (default `claude-opus-5-5-xhigh`). Missing rule or line → default; `auto`/`inherit-parent` → unset. Report rejected slugs, retry default, then closest same-family suggestion from error.

1. Cross-cutting, multi-file/service subsystem or architecture overview: launch 2–4 distinct angles together using `references/explorer-prompt.md`. Await all.
2. Always launch one explainer using `references/explainer-prompt.md` with all findings. For narrow or uncertain scope skip explorers, omit findings section and have it explore directly.
3. Present its output with only light clarity/context edits. Keep applicable sections: Overview, Key Concepts, How It Works, Where Things Live, Gotchas.
