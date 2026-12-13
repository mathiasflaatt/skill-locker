---
name: orca-cli
description: >-
  Use for "$orca-cli", Orca worktrees (including child worktrees and spawning Codex/Claude), folder contexts,
  terminals (read/wait/send), repos, automations, artifacts, share skills, worktree comments and Orca browser.
---

Prefer CLI over raw git worktrees or PTYs. Reserve Computer Use for visible GUI tasks beyond CLI/filesystem/API. For conversation transfer use `handoff`; here only start its terminal.

Resolve once, first match:

1. `ORCA_CLI_COMMAND` environment value if set (Orca exports this in managed WSL sessions).
2. Dev checkout exposing `ORCA_DEV_REPO_ROOT`: `orca-dev`.
3. Linux outside managed terminals: `orca-ide`, never `orca` (GNOME screen reader).
4. Otherwise `orca`.

Substitute executable directly for `ORCA` in any shell; never run the placeholder literally or assign a shell variable. If unrunnable, report exact error and stop; never switch builds.

First load matching guide: `ORCA skills get orca-cli`. Prefer `--json`; consult `--help` for gaps.

- Not running: `ORCA open --json`, retry.
- `runtime_access_denied`: sandbox block; retry elevated, never open/restart.
- Unknown `skills get`: explain update restores guide; restrict discovery to read-only `--help`, never guess.
