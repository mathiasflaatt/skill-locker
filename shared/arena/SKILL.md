---
name: arena
description: Race multiple candidate solutions and synthesize a winner when parallel alternatives are requested.
---

# Arena

Map pstack Cursor names via `~/.agents/pstack/claude-code.md` once/session. Start a todo per phase.

## A. Frame

1. Define one artifact prompt.
2. Reserve 3–6 task-specific, gradeable criteria for judging.
3. Choose runners by task per personal AGENTS.md "Model routing". Default to two independent runs. Vary design directions rather than forcing different models. Honor explicit counts and models. Report unavailable runners.

4. Isolate outputs in separate worktrees or `/tmp/arena-<slug>/candidate-<n>/` (**separate-before-serializing-shared-state**).

## B. Fan out

Launch together in one message (`run_in_background: true`): identical task, shared grounding path, individual destination, artifact plus brief rationale covering considered/rejected alternatives. Note missing outputs and continue without them.

## C. Cross-judge

Wait until every candidate has finished writing. Launch an independent read-only `gpt-6.1-sol` judge in parallel with your reading in D. If unavailable, disclose the missing judge and report only your assessment.

Provide rubric and path-labeled candidates; request criterion scores and justified base recommendation.

## D. Pick

Read every candidate fully; score independently per criterion. Compare verdicts. Agreement confirms the pick; disagreement can expose bias or an ambiguous rubric. Read both rationales before deciding. Favor maintainable extension preserving invariants; break ties by cleaner seam/smaller API (Laziness Protocol).

## E. Graft

Revisit each loser; hand-integrate standout ideas (usually one or two) coherently (**redesign-from-first-principles**). Ship convergence unchanged. Wild divergence requires reframing and rerunning.

## F. Verify

Apply **prove-it-works**. On failure revisit E for missed grafts, otherwise reframe and rerun.

Deliver one artifact plus short note: base and why, judge verdict/skip, graft sources, justified rejections, convergence, dropouts and verification result.
