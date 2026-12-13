---
name: interrogate
description: "Use for \"interrogate\", \"adversarial review\", \"multi-model review\", \"challenge this\", \"stress test this code\", \"find blind spots\", or \"tear this apart\". Adversaries try to break a change or design, and only findings proven by a run survive."
disable-model-invocation: true
---

Map Cursor names via `~/.agents/pstack/claude-code.md` once/session. No fixes.

1. Use named scope or base-branch merge base through working tree. From the request, commits and PR, restate the user's goals and underlying problem in your own words. Clarify uncertainty.
2. Run **arena** A3–4 and B using `interrogate reviewers` instead of `arena runners`. Copy scoped uncommitted changes into each worktree. Give `generalPurpose` adversaries scope, intent and this replacement task/rationale:

   > Break it. Run real code (designs or plans: prototype or probe current tree). Keep repros in your worktree. Report only demonstrated failures: title, exact command, actual vs required output. Exclude style opinions and risks requiring future changes. No findings is valid.

3. Skip C–E. In F rerun every command. Retain all reproduced intent violations across reviewers; deduplicate root causes.
4. Report **Intent**, **Findings** (command, output, violation, discoverers; otherwise “no verified findings”), **Dropped** (counts/reasons per adversary).
