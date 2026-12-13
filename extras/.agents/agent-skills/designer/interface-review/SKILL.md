---
name: interface-review
disable-model-invocation: true
description: Reviews a branch, pull request or uncommitted change for the interface problems it introduced or regressed, across accessibility, layout, writing, typography, color, UI and motion.
---

# Interface review

Review what the change caused, not everything it touched. Own scope, classification and change reporting. Mention correctness, tests, security or performance concerns once and refer them to general code review.

## Protect the checkout

Stay read-only. `git fetch` into `.git` is permitted. Fetch PR refs and inspect with `git show`; never use `gh pr checkout`, `git checkout`, `git switch` or `git stash`. Cite lines against the named head; verify with `git show <head-ref>:path`.

## 1. Resolve scope

Treat the entire argument as target (`/interface-review pr 482`). Follow [scope-resolution.md](scope-resolution.md). Without arguments, stop at the first match:

1. `HEAD` ahead of `git merge-base origin/<default-branch> HEAD`: review that range **plus** uncommitted work. Count commits and uncommitted files separately.
2. Dirty tree: review uncommitted work.
3. Otherwise follow **No change**.

Record the range's base commit as `$BASE` for every command and reference. Name and exclude lockfiles, snapshots, generated output, vendored code and binaries per [Excluded paths](scope-resolution.md#excluded-paths). If nothing remains, follow **No change**.

### No change

Never approve an empty scope or default to the last commit. Gather and state [the facts](scope-resolution.md#nothing-to-review), including excluded files. Offer these options and wait:

- Current branch's open PR first, if available, even if commits landed.
- Last commit (`HEAD~1..HEAD`), showing short SHA and subject.
- Explicit `pr <n>`, branch, ref or range.
- Repository audit via `better-interface`, without change scope block, statuses or pre-existing section.

## 2. Inspect affected surfaces

Read the entire diff, both sides, before judging. Review surfaces rendering changed files. Expand to direct importers and callers; take a second hop only for design tokens, theme values and shared primitives. Review at most five consumers total across hops in [priority order](scope-resolution.md#expanding-to-consumers). Name expanded surfaces and count skipped consumers.

Check every removed line against [Removed signals](removed-signals.md), including `aria-label`, `outline` and `prefers-reduced-motion`. Look throughout the diff for [equivalent replacements](removed-signals.md#equivalent-replacements). Route every unmatched signal to its domain skill. Report only confirmed losses as `Regression`; removal alone is a lead.

## 3. Hold the change to its stated intent

Compare PR title and body, linked issue and commit messages with delivered behavior. Look for omissions:

- Variant, size or theme missing hover, focus, active, disabled, loading or selected states.
- New user-facing string absent from the project's translation catalogue.
- New component missing empty, loading, error, disabled or narrow-width states.
- New control missing from sibling surfaces carrying its peers.

Don't report scope creep.

## 4. Hand off and classify

Give `better-interface` the scope block and affected surfaces. It coordinates `better-*` domain rules, severity, consolidation, coverage, cap and verdict. If unavailable, report scope and files, name the missing skill and stop without inventing ratings or verdict.

Override its rendering default: mark runtime and visual claims `Not verified` unless a cheap project preview exists or the user requests rendering. Render `working` and `branch` in place. For other targets, create an isolated worktree at the target and remove it afterward. Confirmed unreplaced removals need no render.

Assign each returned finding one status by cause, not proximity:

- `Introduced`: change created the issue.
- `Regression`: change weakened previously correct behavior.
- `Pre-existing`: already present and not worsened.

Trace causes even in untouched consumers of changed tokens. Check provenance with:

```bash
git blame -L <line>,<line> "$BASE"..<head-ref> -- path/to/file
```

`^` indicates unchanged since base. For uncommitted work omit the range. `Not Committed Yet` or a commit inside `$BASE..HEAD` identifies changed lines.

For example, removing an icon-only close button's sole accessible name is a regression. If the same change supplies equivalent visible text, the deleted `aria-label` is not a loss. Name the causing edit for findings outside hunks.

## 5. Review output format

Open with this scope block:

| Field | Value |
| --- | --- |
| Target | `branch`, `working`, `staged`, `pr 482` or entered range |
| Base ref | Ref and SHA |
| Head ref | Ref and SHA |
| Commits | Committed count and uncommitted file count |
| Files in scope | Count after exclusions |
| Excluded | Paths and reasons |
| Surfaces expanded | Names and skipped consumer counts |

Follow with:

1. `better-interface` coverage table. Use `Not reviewed: no evidence in the change scope` where applicable; this isn't a gap.
2. Actionable findings table: Severity, Domain, Status, Location, Before, After, Why. Only `Introduced` and `Regression` affect cap and verdict. If neither exists, replace table with “No actionable interface findings in this change.”
3. Separate `Pre-existing` table if needed: Severity, Domain, Location, Issue. Explicitly outside this change's responsibility. Show at most three, highest severity first, and count the rest.
4. Verification and verdict in `better-interface` format.
