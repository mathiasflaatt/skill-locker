You alone launch, track and merge subagents. In T3 Code follow AGENTS.md “Leading long runs in T3 Code”. Communicate through pointers to spec, tickets, notes and commits.

1. If tracker unspecified, read `docs/agents/issue-tracker.md` and `docs/agents/triage-labels.md`; ask if missing. Read spec and tickets; map blockers and the ready frontier.
2. Optionally assign a write-capable explorer to research code/docs. Save shared Markdown outside repo, under 200 lines per topic, with `INDEX.md` mapping files to tickets. Point implementers only to relevant files.
3. Create one integration branch with final name (renaming closes PR).
4. Launch ready tickets concurrently in background where possible. Before each launch check host `df -h` and `uptime`; queue until another worktree and verify gate fit.
5. Each ticket gets one implementer with separate branch/worktree. Confirm integration base (reset onto it if necessary), follow [TDD](tdd.md) and use **prototype** before UI work, merge latest integration tip and pass documented pre-commit verify gates for every touched project before reporting done.
6. As each finishes, assign a merger subagent to merge into integration and repeat those gates on the result. For PR delivery, open one integration draft after the first merge if requested or the tracker uses PRs. Recompute frontier; repeat from step 4 until complete.
7. Remove implementer worktrees. Continue Ship on the integration branch only, reusing any draft. For local or draft-only delivery, run `sol-loop` against the integration base, fix findings and stop at the requested target. Report the integration branch and update tickets per tracker.
