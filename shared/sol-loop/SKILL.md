---
name: sol-loop
description: 'Review a change in a loop until approved, with one GPT 6.2 Sol reviewer. Use when the user says "sol loop", asks to review and fix their own branch, PR, or work in progress, or asks for a review report on local changes. For feedback on a PR without fixing it, use review-pr.'
---

# sol-loop

Review a change in rounds and fix between rounds, until the reviewer
approves. Each round runs one whole-diff seat: **Sol**. It is the only
reviewer.

Make the smallest changes that satisfy the reviewer. Fight scope creep,
and push back with evidence.

## Modes

| Mode | When |
| --- | --- |
| default | any review |
| report | user wants a review with no fixes |

A **one-way door** is a change that is hard to undo after it ships: a
schema or migration, deleting or rewriting stored data, auth, RLS or tenant
isolation, a public API contract or wire format that others read, or
infrastructure state (Terraform). A one-way door extends the budget (see
Budget) and tells the seat where to look hardest.

Report mode runs steps 1–2 once, fixes nothing, and replies in the report
format of `rubric.md`.

Seat and model (one per round):

- **Sol** (seat id `S`, `gpt-6.2-sol`, matching parent agent effort):
  whole-diff seat for every diff, UI included.

Use this exact model id. If Sol is missing, stop and report it as a
blocker.

## Budget

- Default: 3 rounds total. Round 1 is full. Later rounds check only
  changed code and open findings.
- Extend to 5 only for security, permissions, auth, data loss, or
  state/concurrency, while a blocker or should stays open with evidence. Or
  when the user asks.
- Stop early if a round returns only nits. Declined nits, comment/doc/format-only
  fixes, and deleting or trimming low-value tests need no new round.
- Per round: one reviewer agent (`S`). The reviewer must not start subagents.
- Keep a ledger: id, severity, outcome, usage if returned. Never
  guess it.

## 1. Scope

Run `git status --short`. Do not stash, discard, or include unrelated
changes. Limit review to the change paths if they separate cleanly.
Otherwise stop and ask.

Find the base after `git fetch origin`:

- PR: `gh pr view <n> --json baseRefName,headRefOid`. Check out the branch
  only if clean. Confirm `HEAD` is the PR head, or ahead only by this
  change. Base: `git merge-base HEAD origin/<baseRefName>`.
- Local: `git merge-base HEAD origin/<default-branch>`. No remote: a base
  the user names, or `HEAD` for uncommitted changes only.

The change is base to working tree in those paths, with untracked files.
Use one diff command all rounds. State intent and out-of-scope in 1-2
sentences.

Except in report mode, fix known issues before round 1: open PR comments
and failing checks. The reviewer gets the current implementation. Run covering
checks; note missing or pre-failing checks in the brief.

Gather for the brief:

- **Spec:** issue refs in commit messages or the PR (`#123`, `Closes #45`),
  a path the user gave, or a spec under `docs/`, `specs/` or `.scratch/`
  that matches the branch. If none, ask once; "none" is a valid answer.
- **Standards:** the files that document how code is written here
  (`AGENTS.md`, `CODING_STANDARDS.md`, `CONTRIBUTING.md`, and similar).
- **Load:** the expected load from the README or deploy config, such as
  one script run or many users at once.
- **Mode:** default or report, from the table above.

## 2. Start the reviewer

Start the Sol seat (`S`) with the `task` tool: `agent_type: "code-review"`,
`mode: "background"`, `model: "gpt-6.2-sol"`. Match the parent agent's
reasoning effort (omit `reasoning_effort` to inherit it, or pass the
parent's effort capped at what the model accepts). Elsewhere (Claude Code,
Codex), use a native subagent on the same model. Save the `agent_id`.
Record model and effort only if exposed.

Do not edit scoped files while the reviewer runs. Wait for the completion
notice, then read the result once (`read_agent`). Timeout, error, or no
reply is not approval. On a failed seat: cancel, verify stop, restart it
with the ledger.

Brief:

```
Review only. Do not edit, commit, push, comment on PRs, or start subagents.
Repo: <abs path> Base: <sha> Intent: <intent> Out of scope: <scope>
Checks: <results> Load: <expected load>
Spec: <path, URL, or "none"> Standards: <files>
Rubric: read <abs path to this skill>/rubric.md first.
See: git diff <base> [-- <paths>]; git status --short (read untracked).
Read the code the diff touches: callers of every changed function, the
functions it calls, the tests. Apply every lens in the rubric. Keep spec
and standards findings apart from the rest.
Hold to the smallest change. Flag unneeded code, guards, or low-value/redundant
tests the intent does not need (say whether to delete, trim, or fold). Do not ask
for permanent tests on rare cases, UI polish, or nits; ask for a test only when
you name the realistic future regression and why existing checks miss it. Other
paths, rare cases, small perf, extra compat: nits.
blocker = intended case wrong. should = real bug callers will hit, in
intent. nit = rest.
Reply:
VERDICT: APPROVE or CHANGES
S1 [blocker|should|nit] [spec|standards|bug|risk|scale|test|speed|lean]
  <file>:<line> <claim>. Case: <input or situation -> wrong result>.
  Fix: <suggestion>
```

## 3. Answer findings

Drop any finding with no concrete case before it reaches the ledger. Then
check each finding and severity yourself. Another path, rare case, small
cost, or a bare "add a test" ask that does not clear the repo's testing
bar is a nit, whatever label it came with.

- Agree: smallest fix. Prefer delete or narrow over new lock, cache,
  helper, or option. Fix the case that happened and prove the fix (repro,
  throwaway test, or runtime check). Commit a permanent test only if it clears
  the repo's testing bar; delete throwaway repro tests after verifying. Never
  add tests or helpers solely to satisfy optional nits.
- Disagree: say why, with evidence (file:line, test, output).
- Out of scope or nit: decline in one line. List as follow-up.

Update the ledger. Re-run checks and `git diff --shortstat <base>`. When
the same check fails twice after fixes, run the Fable review from the
`mathito-mode` skill ("Two red runs") before a third fix. If review fixes
start growing the diff meaningfully, stop immediately and check with the user
before doing more. Do not agree just to end the loop.

## 4. Next round

Start one only if budget remains and a blocker or should is open, behavior
code changed, or approval does not cover the current behavior diff.

Follow up the saved agent ID (`write_agent` in Copilot CLI), or start a
fresh one on the same model. Send the brief, the ledger (`fixed:` /
`disagree:` / `declined:` + evidence), the same base diff, and the change
since last round. Ask for open ids and changed code only, with each old id
marked `resolved` or `still open: <reason>`.

## 5. Stop and ship

Agreed: the seat says APPROVE on the current behavior diff, no
blocker or should is open, and you have no concern of your own. Stuck: an
item stays disputed after two replies, or budget ends. Show both sides in
2-3 lines each. The user decides. Budget end is not approval.

Do not push during the loop. Push after agreement only if the user asked
to push, ship, or update the PR. If you push to a PR, add above the model
blurb in the PR description (never as a comment):

`Reviewed with sol-loop: <N> rounds with <model>. Verdict: approved`. Add
`on <effort>` only if verified.

Report to the user: mode, rounds, model, what review changed, diff size
before/after, fixed and declined findings with reasons, usage if exposed
(else say not), pushed or not. In report mode, use the report format in
`rubric.md`.
