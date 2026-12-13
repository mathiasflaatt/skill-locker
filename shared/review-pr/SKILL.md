---
name: review-pr
description: 'Review of a GitHub pull request (the sol-loop seats: GPT 6.2 Sol plus Gemini 4 Neon) in the PR-body format of the `pr` skill (Summary, Evidence, Merge Danger, linked issues) plus MoSCoW findings, shown in the session and optionally posted as a PR review. Use when the user says "review PR", gives a PR number or URL to review, or wants feedback on a PR without fixing it.'
---

Review only. Use `~/.agents/skills/sol-loop/SKILL.md` Modes and steps 1–2, its `rubric.md` lenses/evidence/format, and repo `.claude/skills/pr/SKILL.md` (fallback `~/.agents/skills/pr/SKILL.md`) for reporting.

## 1. Scope

```bash
gh pr view <n> --json number,url,title,body,author,baseRefName,headRefOid,files,closingIssuesReferences
gh pr view <n> --comments
gh pr checks <n>
git fetch origin pull/<n>/head <baseRefName>
git worktree add --detach /tmp/review-pr-<n> <headRefOid>
base=$(git merge-base <headRefOid> origin/<baseRefName>)
```

Leave user's tree untouched. Gather brief title/body intent, standards, load and one line per open comment. For every Closes/Fixes/Part of reference and closingIssuesReferences entry, run `gh issue view <i> --json number,title,body,state`. Extract checklist, must/should or stated problem as acceptance criteria. Copy Evidence and Merge Danger claims (missing = none).

## 2. Rate independently

From diff, announce door (one-way per sol-loop, otherwise two-way), blast and cumulative depth in one line before dispatch:

- Always: both sol-loop seats (Sol and Neon); highlight risks.
- One-way: identify and prove decisive safety fact by execution (blast-radius steps 2,5).
- Contained (internal single module): no extra seat. Wide (shared, many callers, cross-project/data consumers) or public (external contract, wire format, deployed infra, customer-visible): add `gpt-6.2-sol` blast seat matching parent effort.

## 3. Verify

Run named evidence in worktree, otherwise covering tests. When cheap, demonstrate new/changed tests fail on base. Record command/result per claim: reproduced, not reproduced (actual outcome), not run (reason).

## 4. Dispatch together

Use sol-loop step 2 brief with worktree, `git diff <base> <headRefOid>`, criteria as Spec, already-raised list to exclude, and claimed door/blast to challenge.

Blast brief:

```
Review only; no tracked edits, commits, pushes or subagents.
Proof scripts: /tmp/review-pr-<n>-blast/
Repo: <worktree> Base: <sha> Intent: <goal>
Follow ~/.agents/skills/blast-radius/SKILL.md steps 1–5 for git diff <base> <headRefOid>.
Trace cross-project callers, DB columns, wire formats, API consumers, flags, deploy config.
Return safety fact proven/unproven, file:line risks with likelihood/impact, and clearances.
```

Await completion notices; read each once. Report failures; never substitute models.

## 5. Triage

Drop caseless claims, deduplicate under first ID, personally verify against code and classify:

- **Must:** wrong intended behavior, security hole, data loss, expected-load failure, mishandled/misrepresented one-way door, missing Closes criterion.
- **Should:** likely caller bug, untested risky logic, partial criterion, missing/unreproduced evidence, understated blast.
- **Could:** simplifications, minor speedups, standards/smell nits, resolved unlinked issues.
- **Won't:** rejected/out-of-scope; explain each ID briefly.

## 6. Session report

Title, PR number, depth and verdict (Must → Request changes; otherwise Should → Comment; otherwise Approve). Mirror `pr`:

- **Summary:** one prescribed visual; note discrepancies.
- **Evidence:** claimed versus verified commands/results.
- **Merge Danger:** claimed → assessed door and blast, reasons, consequences and required safety proof.
- **Linked issues:** table issue, criterion, done/partial/missing, file:line.
- **Findings:** nonempty groups, continuous numbering, short title, file:line and rubric’s What this is / Problem / Fix / If we skip it.
- **Seats:** actual verdicts and blast proof status; note unchecked items.

## 7. Optional posting

`ask_user` single choice: Session only (default), Post Must + Should, Post all (include Could), Pick numbers. Won't stays private.

Apply `leaving-pr-comments` to every body. Send one `gh api repos/<owner>/<repo>/pulls/<n>/reviews --input review.json`:

- `commit_id`: headRefOid; `event`: COMMENT unless explicitly asked for APPROVE/REQUEST_CHANGES.
- `body`: report minus Findings plus selected off-diff findings.
- `comments`: selected inline `[{path,line,side:"RIGHT",body}]`, bold group first.

## 8. Cleanup

`git worktree remove /tmp/review-pr-<n>`; delete this run's `/tmp/review-pr-<n>-*` and `/tmp/sol-loop-*` proof directories. Confirm returned review URL or “session only”, depth, failed seats and exposed usage.
