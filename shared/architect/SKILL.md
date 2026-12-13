---
name: architect
description: "Sketch types, signatures, and module structure before code, then stay in the loop while implementation fills in. Use for /architect, 'architect this', 'design this', or non-trivial work where jumping to code would lock in the wrong shape."
disable-model-invocation: true
---

# Architect

Map pstack's Cursor names via `~/.agents/pstack/claude-code.md` once per session. Start a todo per phase.

## Phase A: Ground the problem

Run **how** on every affected subsystem and produce its architectural explanation. For ownership or layering changes, run **why** too; treat existing rationale as a constraint. Skip grounding only for isolated greenfield work.

## B. Sketch

Run **arena** with grounding artifacts and `references/runner-prompt.md` for each runner. Substitute `architect runners` from `pstack-models.mdc` for `arena runners`; default to `claude-opus-5-5-xhigh` and `grok-4.7-xhigh-fast` if absent. Apply arena A alias/rejection rules.

Write caller usage first; derive types, class shapes, module boundaries, signatures, `not implemented` bodies and pseudocode. Require at least two structurally distinct designs before synthesis, even if the first works. Vary the whole shape, not individual fixes (**exhaust-the-design-space**).

Screen each against [design red flags](references/design-red-flags.md). Assume the next agent sees only one file and copies the nearest compiling example. Prefer designs where that local choice is correct repo-wide. Compare viable candidates on depth: hide more complexity behind a smaller public surface. Concentrate capability where it shortens call chains.

Synthesize one file for small changes, module map plus types otherwise. Include usage and arena's “Synthesis decision” in `references/rationale-template.md` format.

## C. Agree

Proceed unless explicitly asked for a checkpoint; then show synthesis and await approval. For adversarial pressure run **interrogate**. Optional scaffold-first commit (**foundational-thinking**); planned, scoped breakage during fill-in is acceptable (**outcome-oriented-execution**). On pushback anytime, repeat A–B before coding further.

## D. Implement

Replace stubs and pseudocode against the sketch contract. Surface deviations, even a newly required parameter: wrong sketch, missed requirement or implementation overreach?

## E. Scrap

Look for patterns, not isolated complexity in data: recurring workarounds, unrelated special branches, casts or always-present optional fields, unexpected locking, callers knowing internals, or two independent deviations alike.

When friction persists, discard rather than patch (**fix-root-causes**). Rerun **how** on what's built. Treat new constraints as original assumptions (**redesign-from-first-principles**); shrink the sketch before growing it (**subtract-before-you-add**). Repeat B with arena.
