---
name: arena
description: "Spawn N parallel candidates at the same task, pick a base, graft the strongest parts of the losers into it. Use for /arena, 'arena this', 'throw it in the arena', or when one attempt at a non-trivial artifact would lock in the wrong shape."
disable-model-invocation: true
---

# Arena

Map pstack Cursor names via `~/.agents/pstack/claude-code.md` once/session. Start a todo per phase.

## A. Frame

1. Define one artifact prompt.
2. Reserve 3–6 task-specific, gradeable criteria for judging.
3. Read `arena runners` and `arena cross-judge pool` from `~/.cursor/rules/pstack-models.mdc`; default each missing list to `claude-opus-5-5-xhigh`, `grok-4.7-xhigh-fast`. Families: `claude-*`; `grok-*` includes `cursor-grok-*` and `composer-*`.

   - `auto`/`inherit-parent`: omit `model`.
   - Rejected runner: try the family default (Composer → `grok-4.7-xhigh-fast`). If absent or rejected, take the closest valid same-family slug in Task's error message; otherwise drop the seat. Restore a minimum of two seats (one for single-entry lists) by repeating surviving models or omitting `model` if none remain. Report substitutions, drops and additions.
   - Add runners for multiple directions; repeat models for generation-heavy work. Set reasoning/speed per **poteto-mode** Subagents.

4. Isolate outputs in separate worktrees or `/tmp/arena-<slug>/candidate-<n>/` (**separate-before-serializing-shared-state**).

## B. Fan out

Launch together in one message (`run_in_background: true`): identical task, shared grounding path, individual destination, artifact plus brief rationale covering considered/rejected alternatives. Note missing outputs and continue without them.

## C. Cross-judge

Wait until every candidate has finished writing. Launch one readonly judge in parallel with your reading in D. Never use the parent's family: try eligible pool slugs in order, then eligible defaults; exclude aliases. With defaults, Claude parents get Grok; others try Claude first.

Unknown parent: try real slugs in order and disclose that the family check didn't run. On rejection try Task's closest valid same-model level/speed before advancing. Exhausted? Disclose skip and judge alone.

Provide rubric and path-labeled candidates; request criterion scores and justified base recommendation.

## D. Pick

Read every candidate fully; score independently per criterion. Compare verdicts. Agreement confirms the pick; disagreement can expose bias or an ambiguous rubric. Read both rationales before deciding. Favor maintainable extension preserving invariants; break ties by cleaner seam/smaller API (Laziness Protocol).

## E. Graft

Revisit each loser; hand-integrate standout ideas (usually one or two) coherently (**redesign-from-first-principles**). Ship convergence unchanged. Wild divergence requires reframing and rerunning.

## F. Verify

Apply **prove-it-works**. On failure revisit E for missed grafts, otherwise reframe and rerun.

Deliver one artifact plus short note: base and why, judge verdict/skip, graft sources, justified rejections, convergence, dropouts and verification result.
