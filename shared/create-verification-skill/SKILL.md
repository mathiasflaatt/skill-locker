---
name: create-verification-skill
description: "Generate a project-local verification skill that drives your app the way a user does — any language, framework, or platform. Use for /create-verification-skill, \"make a control skill for this repo\", or when a project has no scripted way to prove UI/CLI/service behavior."
disable-model-invocation: true
---

# Create a verification skill

Map pstack's Cursor names via `~/.agents/pstack/claude-code.md` once per session.

## 1. Interview the repo

Ask only what code and docs cannot answer. Identify the primary user surface, note others, and find documented startup, ports, environment, seed data, auth, available evidence and isolation requirements (profiles, ports, data directories).

Prefer existing harnesses (Playwright, Cypress, expect, PTY helpers, debug ports); otherwise use browser/CDP for web or Electron, tmux/PTY for CLI/TUI, HTTP for services.

Fix build/startup blockers before generation or report them precisely and stop. Generated steps may create irrelevant missing assets only as labeled verification scaffolding removed during cleanup.

## 2. Generate

Write `.claude/skills/verify-<app>/SKILL.md` for an unfamiliar agent. Use YAML frontmatter with `name: verify-<app>` and `description` naming app, surface and triggers. Use real commands and paths throughout; replace placeholders.

- **Launch:** start from empty storage through migrations and seeding. Specify observable usability, not just process/database health. Document teardown and refuse concurrent drives where isolation fails. For short-lived CLI/TUI, build/install once and isolate each drive in its own PTY/tmux session.
- **Doctor:** one read-only check for running process, expected build, port ownership and valid auth. Run first on anomalies.
- **Drive:** give harness commands using stable ARIA labels, data attributes, prompts or routes rather than coordinates or tab order.
- **Evidence:** name durable paths for screenshots, transcripts, responses, logs or exit codes. Capture real user action and resulting state, including side effects (files, rows, messages). No internal setters or test-only endpoints; mock only at existing external production seams. Observe files, network, browser and git refs to verify dry-run/test behavior.
- **Cleanup:** remove only scratch state and instances started here, never by process name. Preserve evidence.
- **Helpers:** make scripts executable and show invocations.

## 3. Seed the feature map

Follow [the example](references/feature-map-example/): create `features/README.md` index and one file per identified feature, starting with 3–5 from routes, commands, menus or docs. Describe purpose, all entry points, harness actions and observable success under four H2s: `Sub-features`, `How to get to it (user POV)`, `Driving it with <harness>`, `Gotchas`.

The maintained map defines coverage; one convenient entry cannot stand for others. Missing seed prerequisites fail the journey: record why in `Gotchas`, never weaken it.

## 4. Prove and hand off

Follow generated instructions: launch, doctor, drive one mapped feature, capture evidence, clean up and confirm artifacts survived at named paths. Clean up every failed attempt too; fix and retry. List every setup step a stand-in supplied that remains unverified on the real target.

Recommend `/maintain-verification-skill`; suggest cadence only on request.
