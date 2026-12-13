---
name: figure-it-out
description: "Design an auditable playbook when no narrower one fits: a large migration, an ambitious multi-part change, or work a human reviews after stepping away. Scales rigor to the task, runs a hypothesis loop, and logs decisions. Use for /figure-it-out or 'figure it out'."
disable-model-invocation: true
---

Map Cursor names via `~/.agents/pstack/claude-code.md` once/session. First todo: read **poteto-mode** Principles. Add phases A–E.

## A. Frame

Ground the task. Define falsifiable success (**prove-it-works**), estimate units/effort, list blockers. Bias toward stronger gates and artifacts for irreversible or high-impact decisions. Present framing and tradeoffs before long runs; checkpoint once for multi-hour work. Proceed on reversible steps (**never-block-on-the-human**).

## B. Design before coding

Write a reviewable playbook of independently landable units, riskiest unknown first. Scaffold and build verification before features; capture pre-change baseline for comparison (**foundational-thinking**).

- Irreversible designs: invoke **architect** (runs **arena**). Skip mechanical work and settled designs (**laziness-protocol**).
- Parallelize sparingly across seams only; isolate workers by worktree or branch (**separate-before-serializing-shared-state**). Choose reasoning and speed per **poteto-mode** Subagents.

Insert concrete steps between C and D todos.

## C. Experiment per unit

State the hypothesis, make the smallest change, then measure the actual artifact against the predicate before starting another unit (**sequence-verifiable-units**). Keep progress; revert otherwise. Never rely on self-reports. If a check passes too easily, inspect the observation method first.

Pair workers with judges. Reset gamed attempts and harden contracts. Fix faulty gates separately; never bypass. Record VERIFIED, NOT VERIFIED or INCONCLUSIVE; only VERIFIED passes.

## D. Audit continuously

Use **show-me-your-work** as each step lands, one row per decision. Usually commit the trail for PR review.

## E. Hand back

Verify the whole predicate on the real product. Automate recurring corrections (**encode-lessons-in-structure**). Report playbook, rigor and rationale, decision-trail path, verified outcomes and open items.
