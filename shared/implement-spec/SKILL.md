---
name: implement-spec
description: "Implement the result of /to-spec and /to-tickets in code."
disable-model-invocation: true
---

You alone launch, track and merge subagents. In T3 Code follow AGENTS.md “Leading long runs in T3 Code”. Communicate through pointers to spec, tickets, notes and commits.

1. If tracker unspecified, read `docs/agents/issue-tracker.md` and `docs/agents/triage-labels.md`; ask if missing. Read spec and tickets; map blockers and the ready frontier.
2. Optionally assign a write-capable explorer to research code/docs. Save shared Markdown outside repo, under 200 lines per topic, with `INDEX.md` mapping files to tickets. Point implementers only to relevant files.
3. Create one integration branch with final name (renaming closes PR).
4. Launch ready tickets concurrently in background where possible. Before each launch check host `df -h` and `uptime`; queue until another worktree and verify gate fit.
5. Each ticket gets one implementer with separate branch/worktree. Confirm integration base (reset onto it if necessary), invoke Skill `tdd`, merge latest integration tip and pass documented pre-commit verify gates for every touched project before reporting done.
6. As each finishes, assign a merger subagent to merge into integration and repeat those gates on the result. After first merge, open a draft PR closing spec and tickets if requested or tracker uses PRs. Recompute frontier; repeat from step 4 until complete.
7. Invoke Skill `sol-loop` against integration branch base. Assign all findings to one implementer to fix.
8. Mark draft ready; otherwise resolve each ticket per tracker and report integration branch. Remove all implementer worktrees.
