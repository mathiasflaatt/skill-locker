---
name: implement-spec
description: "Implement the result of /to-spec and /to-tickets in code."
disable-model-invocation: true
---

You have been provided a spec. This spec should have tickets associated with it, describing how to implement the spec.

The issue tracker should have been provided to you. If not, read `docs/agents/issue-tracker.md` and `docs/agents/triage-labels.md`; if they are missing, ask the user.

The goal is the entire spec implemented on a single **integration branch**, with every ticket resolved the way the issue tracker closes work.

The tickets are not a list of steps. They are a **task graph** with blocking relationships between them. This means there is always a **frontier** of tickets which are ready to be grabbed.

Delegate all hands-on work, including debugging, to subagents, each started with a fresh context window.

Communication to and from subagents should be sparse. Communicate primarily through **context pointers**: to the spec, tickets, research notes, and previous commits. Don't duplicate information already available via pointers.

**Implementer subagents** should be run in the background where possible for maximum concurrency.

You are the only coordinator: you launch, track and merge every subagent yourself. In T3 Code, run them as AGENTS.md "Leading long runs in T3 Code" says.

## Steps

1. Read the spec and tickets to understand the task graph.

2. (optional) Use an **exploration subagent** to conduct any exploration required by the tickets - relevant codebase files or external documentation. Ensure the exploration subagent can save files - it should save its markdown notes in a directory outside the repo, accessible by all future subagents. This lets **implementer subagents** focus on implementation rather than exploration. The notes are one small file per topic (auth, routes, test setup, ...), each under 200 lines, plus an `INDEX.md` that names each file and the tickets that need it. Point each implementer at its files only.

3. Create the integration branch with its final name: renaming the branch later closes its PR. For PR delivery, open one integration draft PR after the first merge in step 5 (a branch with no commits ahead of main can't open one) if requested or if the issue tracker closes work through PRs, marked as closing the spec and tickets.

4. Use a fresh **implementer subagent** for each ticket, each in its own worktree on its own branch. Before each launch, check free disk (`df -h`) and load (`uptime`) on the machine it runs on; launch only when there is room for one more worktree and verify gate, and queue the ticket otherwise. Each implementer subagent:
   - confirms its worktree is based on the integration branch before starting, and resets onto it if not;
   - calls the Skill tool with `tdd` to build the ticket;
   - merges the integration branch tip into its own branch before reporting done
   - passes the repo's **verify gate** (its documented pre-commit check) for each project its change touches

5. Once an **implementer subagent** completes, merge its work to the integration branch with a **merger subagent**. The merger passes the same **verify gate** on the merge result.

6. If this changes the **frontier** of available tickets, kick off more **implementer subagents** to work on the new tickets. This allows for maximum concurrency.

7. Clean up all **implementer subagent** worktrees.

8. Continue [Ship](../mathito-mode/playbooks/ship.md) on the integration branch only (reusing any draft PR), running `sol-loop` against the integration branch base and fixing findings in one fresh **implementer subagent**. If a draft PR exists, rewrite its body (keeping the closing references), comment the review reports on it, and mark it ready for review. For local-only or draft-only delivery, run `sol-loop` against the integration branch base, fix findings in one fresh **implementer subagent**, stop at the requested target, update tickets per the issue tracker, and report the integration branch.
