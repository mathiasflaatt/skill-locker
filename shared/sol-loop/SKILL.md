---
name: sol-loop
description: 'Review a change in a loop until approved, running two whole-diff reviewers in parallel: GPT 6.2 Sol (or GPT 6.1 Astra at <=medium effort only for important, significant UI changes) alongside Gemini 4 Neon. Use when the user says "sol loop", asks to review and fix their own branch, PR, or work in progress, or asks for a review report on local changes. For feedback on a PR without fixing it, use review-pr.'
---

# sol-loop

Review a change in rounds and fix between rounds, until both reviewers
approve. Each round runs two whole-diff seats in parallel: **Sol** (or
**Astra** only for important, significant UI changes) alongside **Neon**.
These are the only reviewers.

Make the smallest changes that satisfy the reviewers. Fight scope creep,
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
Budget) and tells the seats where to look hardest.

Report mode runs steps 1–2 once, fixes nothing, and replies in the report
format of `rubric.md`.

Seats and models (two per round, run in parallel):

- **Sol** (seat id `S`, `gpt-6.2-sol`, matching parent agent effort):
  default whole-diff seat. Use Sol for every diff unless it meets the
  Astra bar below — including backend-heavy diffs with small UI wiring,
  copy/label edits, minor style or spacing tweaks, and isolated
  single-component fixes.
- **Astra** (seat id `S`, `gpt-6.1-astra`, `reasoning_effort: "medium"`,
  never higher than `medium`): replaces Sol only when **both** hold:
  1. **Important UI change:** alters user-facing layout, navigation,
     interaction flows, visual design, or complex components/views/screens.
  2. **Significant amount:** UI changes make up a substantial part of the
     diff (multiple components/views or a major screen/flow rewrite, not a
     few small hunks).
  When in doubt, use Sol.
- **Neon** (seat id `N`, `gemini-4-neon`, matching parent agent effort):
  second whole-diff seat. Runs in parallel alongside Sol or Astra in both
  scenarios.

Use these exact model ids. If `gpt-6.1-astra` is absent from the tool's
model list, fall back to `gpt-6.2-astra` at `reasoning_effort: "medium"`
(never higher) and note the fallback in the report; if no Astra model is
available, fall back to Sol and say so. If Sol or Neon is missing, stop
and report it as a blocker.

## Budget

- Default: 3 rounds total. Round 1 is full. Later rounds check only
  changed code and open findings.
- Extend to 5 only for security, permissions, auth, data loss, or
  state/concurrency, while a blocker or should stays open with evidence. Or
  when the user asks.
- Stop early if a round returns only nits. Declined nits and comment,
  doc, or format-only fixes need no new round.
- Per round: two reviewer agents in parallel (`S` and `N`). Reviewers must not start subagents.
- Keep a ledger: id, seat, severity, outcome, usage if returned. Never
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
and failing checks. Reviewers get the current implementation. Run covering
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

## 2. Start reviewers

Start both seats (`S` and `N`) in one response with the `task` tool:
`agent_type: "code-review"`, `mode: "background"`, `model` set per seat.
For **Sol** and **Neon**, match the parent agent's reasoning effort (omit
`reasoning_effort` to inherit it, or pass the parent's effort capped at
what the model accepts). For **Astra**, always pass
`reasoning_effort: "medium"` (never higher than `medium`). Elsewhere
(Claude Code, Codex, an Orca terminal), use native subagents on the same
models. Save each `agent_id`. Record model and effort only if exposed.

Do not edit scoped files while reviewers run. Wait for each completion
notice, then read each result once (`read_agent`). Timeout, error, or no
reply is not approval. On a failed seat: cancel, verify stop, restart that
seat with the ledger.

Brief (use `<id>` = `S` for Sol/Astra, `N` for Neon):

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
Hold to the smallest change. Flag code, tests, or guards the intent does
not need. Other paths, rare cases, small perf, extra compat: nits.
blocker = intended case wrong. should = real bug callers will hit, in
intent. nit = rest.
Reply:
VERDICT: APPROVE or CHANGES
<id>1 [blocker|should|nit] [spec|standards|bug|risk|scale|test|speed|lean]
  <file>:<line> <claim>. Case: <input or situation -> wrong result>.
  Fix: <suggestion>
```

## 3. Answer findings

Drop any finding with no concrete case before it reaches the ledger. Merge
duplicates across seats under the first id and note the other. Then check
each finding and severity yourself. Another path, rare case, or small cost
is a nit, whatever label it came with. When seats disagree, decide with
evidence.

- Agree: smallest fix. Prefer delete or narrow over new lock, cache,
  helper, or option. Fix the case that happened. Add one focused test
  that fails without the fix, if intent needs it.
- Disagree: say why, with evidence (file:line, test, output).
- Out of scope or nit: decline in one line. List as follow-up.

Update the ledger. Re-run checks and `git diff --shortstat <base>`. When
the same check fails twice after fixes, run the Fable review from the
`mathito-mode` skill ("Two red runs") before a third fix. If
review grew the diff, cut first. Do not agree just to end the loop.

## 4. Next round

Start one only if budget remains and a blocker or should is open, behavior
code changed, or approval does not cover the current behavior diff.

Follow up each saved agent ID (`write_agent` in Copilot CLI), or start
fresh ones on the same models, in parallel. Re-run both seats whenever
behavior code changed; if only disputed items remain with no code change,
follow up only the seat(s) with open items. Send the brief, the ledger
(`fixed:` / `disagree:` / `declined:` + evidence), the same base diff, and
the change since last round. Ask for open ids and changed code only, with
each old id marked `resolved` or `still open: <reason>`.

## 5. Stop and ship

Agreed: both seats say APPROVE on the current behavior diff, no
blocker or should is open, and you have no concern of your own. Stuck: an
item stays disputed after two replies, or budget ends. Show both sides in
2-3 lines each. The user decides. Budget end is not approval.

Do not push during the loop. Push after agreement only if the user asked
to push, ship, or update the PR. If you push to a PR, add above the model
blurb in the PR description (never as a comment):

`Reviewed with sol-loop: <N> rounds with <models>. Verdict: approved`. Add
`on <effort>` only if verified.

Report to the user: mode, rounds, models, what review changed, diff size
before/after, fixed and declined findings with reasons, usage if exposed
(else say not), pushed or not. In report mode, use the report format in
`rubric.md`.
