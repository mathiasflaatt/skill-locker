---
name: sol-loop
description: Review a PR or local diff, assess blast radius, challenge a design, or review and fix in a sol loop.
---

## Modes

For PRs apply `~/.agents/skills/pr/linus-review.md` once per review. Choose one mode:

- Adversarial challenge: [interrogate](interrogate.md) only.
- Downstream impact: [blast radius](blast-radius.md) only.
- PR feedback without edits: [PR review](review-pr.md) only. Post only on request.
- Local review without edits: steps 1–2 once, then `rubric.md` report.
- Explicit sol loop, review-and-fix or Ship gate: fix minimally between rounds until approved.

Default to feedback without edits. The following reviewer rules apply to PR feedback, local review and fix loops.

Run two independent whole-diff reviews (A and B, including UI), both `gpt-6.1-sol`. Each applies every lens before seeing the other verdict. Missing Sol blocks approval. Match parent effort (inherit or cap). Assign fixes separately per personal AGENTS.md "Model routing".

Focus on **one-way doors**: schema/migrations, stored-data deletion/rewrites, auth/RLS/tenant isolation, public contracts/wire formats, Terraform state.

Budget: three rounds; five only by request or while evidenced blockers/shoulds remain on security, permissions, auth, data loss or state/concurrency. Stop on nits alone; declined nits, comments/docs/format require no rerun.

## 1. Scope

`git status --short`: isolate relevant paths or stop and ask. Never stash/discard unrelated work. `git fetch origin`; base `git merge-base HEAD origin/<default-branch>`.

- PR: `gh pr view <n> --json baseRefName,headRefOid`; use baseRefName instead. Checkout only when clean; verify HEAD matches or adds only this change.
- Offline: user-specified base or HEAD for uncommitted-only.

Reuse one base-to-worktree diff including untracked. State intent/exclusions briefly. Unless reporting, fix open PR comments and failing checks first. Run covering checks; note missing/preexisting failures.

Gather spec (commit/PR issues, supplied path, branch matches in `docs/`, `specs/`, `.scratch/`; otherwise ask once, accepting none), standards (`AGENTS.md`, `CODING_STANDARDS.md`, `CONTRIBUTING.md`), README/deploy load and mode.

## 2. Start reviewers

Dispatch together: `task` (agent_type `code-review`, mode `background`, exact models) or native equivalents. Save IDs. Freeze scoped files until completion notices; `read_agent` once each. Error/timeout/silence isn't approval: cancel, confirm stopped, restart failed seat with ledger.

```
Review only: no edits, commits, pushes, PR comments or subagents.
Repo: <absolute> Base: <sha> Intent: <goal> Exclusions: <scope>
Checks: <results> Load: <expected> Spec: <source/none> Standards: <files>
Read <absolute skill directory>/rubric.md first. Apply every lens.
git diff <base> [-- <paths>]; git status --short; read untracked,
every changed function's callers, callees and tests.
Separate spec and standards. Flag unnecessary code/tests/guards.
Blocker: intended case wrong. Should: likely in-scope bug.
Nit: rest including other paths, rare cases, minor costs, extra compatibility.
VERDICT: APPROVE or CHANGES
<A|B>1 [blocker|should|nit] [spec|standards|bug|risk|scale|test|speed|lean]
file:line claim. Case: input -> wrong result. Fix: suggestion.
```

## 3. Answer findings

Discard caseless findings. Merge duplicates under first ID, noting others. Verify severity and claims personally; settle disagreements with evidence. Ledger IDs, seats, severity, outcomes; record model/effort/usage only when exposed.

- `fixed:` prefer deletion/narrowing; add one failing regression test if needed.
- `disagree:` cite file:line, test or output.
- `declined:` explain nits/exclusions briefly as follow-ups.

Rerun checks and `git diff --shortstat <base>`; trim growth first. Same check red twice after fixes: use `mathito-mode` “Two red runs” for complex diagnosis before the third fix. Only Sol can approve.

## 4. Next round

Within budget, rerun both concurrently for changed/unapproved behavior or open blockers/shoulds. If only disputes remain and code hasn't changed, contact only seats with open findings. `write_agent` saved IDs or restart same models. Send brief, evidenced ledger, same diff and round delta. Review only changes/open IDs; mark each `resolved` or `still open: <reason>`.

## 5. Stop and ship

Agreement requires both approving current behavior, no open blocker/should or personal concern. After two disputed replies or budget exhaustion, present both sides (2–3 lines each) for user decision, never assume approval.

Push only after agreement and requested push/ship/PR update. For PR pushes insert above description’s model blurb, never comment:

`Reviewed with sol-loop: <N> rounds with <models>. Verdict: approved`

Add `on <effort>` only if verified.

Report mode, rounds, models, changes, before/after diff size, fixes/declines with reasons, usage or unavailable, push status.
