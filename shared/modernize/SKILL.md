---
name: modernize
description: >-
  Update old PRs when asked to rebase a PR or "modernize".
disable-model-invocation: true
---

# Modernize

Reassess the idea before rebasing. A conflict-free rebase can still restore obsolete behavior. Authorization covers rebasing and updating the PR branch only: no merge, closure, base change or scope expansion. Comment only on request via `leaving-pr-comments`.

## Recover intent

Refresh all related branches from origin first, including main, your branch, actual PR base and remote head. Preserve user changes; use a disposable worktree if dirty or busy.

Record PR URL, state, author, reviews, checks, base, head repository/branch/SHA and merge base. Read title, body, linked issues, commits, threads and full diff. State the smallest coherent original goal.

Inspect base commits and diffs since divergence. Search open and merged PRs for suspected replacements by title, paths or behavior. Check changed APIs, types, schemas, dependencies and boundaries; moved, deleted or simplified code; duplicated ownership, regressions and competing invariants. Weigh remaining benefit against maintenance cost, not age, sunk effort or clean Git status.

## Decide before pushing

- **CLOSE**: superseded, obsolete, misguided or too costly. Cite evidence and stop without rebasing or closing.
- **REWORK**: worthwhile goal, wrong implementation. Describe smallest credible rewrite and stop unless requested.
- **MODERNIZE**: goal and approach still fit. Proceed below.

## Rebase

1. Start a safe branch or disposable worktree at recorded head. Rebase onto fetched base.
2. Preserve intent and newer invariants through conflicts. Stop and reassess product or architecture disagreements.
3. Compare old/new series with `git range-diff`; inspect final diff for lost intent or reintroduced work.
4. Run focused repository checks. Separate regressions, baseline and infrastructure failures.
5. Push only with `--force-with-lease=refs/heads/<branch>:<recorded-head-SHA>`. If rejected, fetch and reassess; never overwrite concurrent work.

Lead with disposition and reason. Link PR; summarize base changes, conceptual conflicts (or none), rebase/push results, checks and remaining decisions. Separate observations, judgment and unknowns.
