---
name: retro
description: "Conduct a retrospective on a coding session."
disable-model-invocation: true
---

Suggest changes to the coding agent's **environment** that improve future runs.

1. Invoke `writing-for-agents` for writing guidance.
2. Read primary evidence for the specified session (default: current), searching local logs as needed.
3. Check the following opportunities against what happened.
4. Present candidates in severity order. For each, identify the session evidence and the smallest environmental change that would prevent a repeat.

## What slowed the agent down or let mistakes through?

- **Navigation:** Long searches or hidden dependencies? Suggest a pointer to the right file and when to read it.
- **Automated checks:** Inspect actual package/build scripts and CI first. Flag unwired or silently broken checks instead of reinventing them. Even without a mistake, flag missing guardrails: neither pre-commit nor CI runs lint, typechecks or tests.
- **Reviewer misses:** Classify each violation. Automate mechanical patterns (syntax, banned APIs, imports, file placement) with the cheapest deterministic guardrail: a native lint rule, hook or CI job. Add, clarify or retire reviewer rules in `CODING_STANDARDS.md` only for judgement calls like cross-file consistency or matching surrounding style.
- **Steering overload:** Inspect large repo and global instructions. Cut no-ops that leave behavior unchanged; move rules to checks or review.
- **Tool economy:** Streamline expensive calls, especially token-heavy CLI or MCP output.
- **Information access:** What crucial evidence was unavailable? Consider teeing dev-server logs or read-only service access.

## Where guidance belongs

Implementation spends context exploring, coding and debugging. Review starts with a diff and can afford to enforce standards.

Keep always-loaded `AGENTS.md`/`CLAUDE.md` sparse, mostly navigation pointers. Reviewers read `CODING_STANDARDS.md`; beyond 1,000 lines point into docs folders. Reuse existing docs as linked references first. Use skills for discoverable documentation (the description consumes context) or user-invoked commands.
