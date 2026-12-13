---
name: babysit-pr
description: Monitor a pull request through review and CI. Use when the user asks to monitor, watch, or babysit a PR.
---

# Babysit PR

## Review first

Handle checks/comments newer than the latest push only. Verify bot findings against source; read `.macroscope/check-run-agents/*.md` if present before Macroscope replies. CodeRabbit is advisory: review without waiting or blocking merge.

Fix in-scope bugs and CI failures; distinguish infrastructure flakes. Prefer deleting/narrowing code. Explain dismissals in writing, resolve declined bot comments and list scope expansion as follow-ups (unneeded tests, irrelevant edge cases, extra compatibility or minor performance costs). Use `~/.agents/skills/pr/leaving-pr-comments.md` for every posted comment; include visual evidence when available.

## Wait

Only the owning session waits; delegates still review. Shared account limits: one watcher per PR, never custom polling/sleep. Invoke this skill's `scripts/pr-wait` by absolute path:

```bash
pr-wait <pr> [--repo owner/name] [--until ready|green|any-change]
```

Default `ready`: required checks green, Greptile or Macroscope reviewed HEAD, no unresolved threads. Without either bot use `green` (required checks only). `any-change` returns on first event.

Copilot CLI: bash `mode: "async"`, then `read_bash` once on completion; `stop_bash` before questions/handoff. Claude Code: Monitor (`timeout_ms: 3600000`). Otherwise one long command.

Exit 2: bad input. Exit 1: handle failed requirements, conflicts, unresolved threads or closure. Restart after handling active failures, pushing or resuming; events persist. Replace existing watcher PID only if events cannot reach you. Rewait silently on nonactionable events.

## Access fallback

`gh pr create`, `gh pr view` and `gh pr checks` share GraphQL limits. When exhausted, use the separate REST allowance: `gh api` under `repos/<owner>/<repo>/` with `pulls/<n>` or `commits/<sha>/check-runs`.

Private Checks inaccessible with fine-grained PAT? Watcher uses Actions/statuses automatically. Instead of requesting credentials use `gh pr view <n> --json <fields>` excluding `statusCheckRollup`, `gh run list --commit <sha>` and `gh api repos/<owner>/<repo>/actions/runs/<id>/jobs`.

## Merge gate

Watch `main` and rebase as needed. `pr-wait` flags new base commits touching PR files and BEHIND/DIRTY transitions. Superseded by another PR? Stop, report and obtain permission before closing.

Exit 0 ends waiting (condition met or merged), never authorizes merging. Check readiness yourself; report status unless explicitly asked to merge. Immediately beforehand `git fetch` and recheck. BEHIND, DIRTY or overlapping base commits since last green forbid merging: rebase, push and await green again.
