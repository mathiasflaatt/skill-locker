---
name: babysit-pr
description: Monitor a pull request through review and CI. Use when the user asks to monitor, watch, or babysit a PR.
---

# Babysit PR

For T3 access errors follow [GitHub access](../mathito-mode/playbooks/ship.md#github-access) without starting Ship.

## Waiting

Never write your own polling or `sleep` loop. Use one watcher per PR:

- **In T3 Code:** Handle current checks and comments first, then call `watch_pull_request` and end your turn. Call `unwatch_pull_request` before handing off, blocking, or asking the user a question.
- **Outside T3 Code:** Run `scripts/pr-wait <pr> [--repo owner/name] [--until ready|green|any-change]` from this skill's directory (exit 0 = ready/merged, 1 = needs action, 2 = bad input). In Copilot CLI use async bash; in Claude Code use `Monitor`. Only the session that owns the PR waits on it.

If a wake needs no action, end your turn silently (never post "still waiting"). If watching fails on GitHub rate limits, check `gh api rate_limit --jq .resources.graphql` and use REST (`gh api repos/<owner>/<repo>/pulls/<n>` and `.../commits/<sha>/check-runs`) when GraphQL is low.

### Fine-grained tokens

A fine-grained PAT cannot get the Checks permission, so `gh pr checks`, plain `gh pr view`, and `check-runs` fail with "Resource not accessible by personal access token". `scripts/pr-wait` falls back to Actions jobs and commit statuses automatically. By hand, use `gh pr view <n> --json <fields>` without `statusCheckRollup`, `gh run list --commit <sha>`, and `gh api repos/<owner>/<repo>/actions/runs/<id>/jobs`. Do not ask for a new token for this error.

## Reviews and CI

- Act only on checks and comments newer than the latest push. Verify every bot finding against the code before changing anything, and separate real breaks from CI flakes.
- Read `.macroscope/check-run-agents/*.md` if present before replying to Macroscope findings.
- CodeRabbit is advisory: fix real bugs it catches, but never wait for it or hold a merge on it.
- Dismiss false positives or low-value asks with a written reason and resolve the thread (`leaving-pr-comments`).
- Keep the PR small: prove each fix before pushing, keep a permanent test only if it clears the repo's testing bar (never add a test by default for every review-round fix), and prefer deleting or narrowing code. If review fixes start growing the PR meaningfully, stop immediately and check with the user.

## Base branch and merge

- Run `git fetch` and check `main` before calling the PR ready or merging (`watch_pull_request` alerts on conflicts, not `BEHIND`). Rebase if `BEHIND`, `DIRTY`, or if new base commits touch this PR's files.
- If another PR makes this one obsolete, unwatch, report it, and ask before closing unless closure was authorized.
- Merge only if explicitly requested; otherwise unwatch and report that the PR is ready.
