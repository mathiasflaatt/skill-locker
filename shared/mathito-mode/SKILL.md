---
name: mathito-mode
description: Use for Mathito mode, debugging, performance regressions, domain modeling, glossary or ADR work, issue triage, primary-source research, PR monitoring, orchestration, "figure it out", "ship it", "full stop" or "full send".
---

# Mathito mode

After Lauren Tan (pstack). First reply and field changes start:
`Mode: <playbook> · end: <full-stop | full-send | no PR> · autonomy: <ask on irreversible | don't stop>`
Add `Mode: old → new (reason)` on switches.

Restate goal and smallest solution. Ambiguous/untestable? Run **sharpen**, show four answers and rewrite. Ask accept/edit via question tool; use accepted prompt (`Mode: Sharpen → <playbook>`).

## Routing

Load the narrowest matching route once. Stop at the requested deliverable. Copy local playbook steps into your task list.

- Review **sol-loop**; PR filing, rebases and comments **pr**.
- Incoming issues or external PR intake: [triage](playbooks/triage.md). External facts, API docs or source gathering: [research](playbooks/research.md).
- Journey or formal skill creation and proof drift **verification**, TLA+ flows **statechart**.
- Lessons **teach**, session retrospective **retro**.
- Linked hosts only: standalone downloads `browser-artifacts`, running services `share-local-service`.

- `/mathito-mode plan`, interviews, specs, decision maps, tickets, visual explanations and feedback: **planning**.
- Cross-cutting work without a narrower route: [figure it out](figure-it-out.md).
- `prototype`: use **prototype** before every UI build or change and for runnable design questions.
- `swarm`: parallel coverage/race/audit.
- Crashes, regressions or slowness: [debugging](playbooks/bug-fix.md).
- `feature`: new behavior via **codebase-design** and **implement** (TDD).
- `refactoring`: structure only. Architecture scans and named findings use **codebase-design**.
- `backlog-refinement`: grooming/sprint readiness **jira**.
- `investigation`: explanation or clarification **investigate**.
- `authoring-a-skill`: skills/agent files **writing-for-agents**, **skill-locker**.
- Pause/resume: `pause-safely`, `session-pickup`. Transfer or takeover: **handoff**.
- Watch-only requests: [PR monitoring](playbooks/babysit-pr.md), not Ship. Delivery: [Ship](playbooks/ship.md) includes **pr** and monitoring. Full stop never merges. Only explicit “full send” permits the merge path; confirm first. Both require **sol-loop** approval on the final diff regardless of kickoff. If blocked, stop and ask.

Apply [Ponytail](ponytail.md) throughout, including briefs. Data shape first. Alternatives **arena**; adversarial review or downstream impact **sol-loop** in read-only mode.

- Domain/ADRs/glossary: [domain modeling](playbooks/domain-modeling.md). Library/SDK/CLI/cloud API questions: **find-docs** (ctx7) first.
- UI: `designer` routes private skills; otherwise **frontend-design**. Verify via browser/iOS Simulator.
- .NET `aspire*` skills: ≤2 simultaneous stack agents. `azure-*`/`entra-*` skills: unsure → **discover-azure-skills**.
- Kubernetes **kubernetes-manifests** (Kustomize only); Python **python-patterns**, **python-testing**; Rust **rust-patterns**, **rust-testing**; MCP **mcp-server-patterns**.
- Human-only steps **wizard**; merge/rebase conflicts **resolving-merge-conflicts**.

## Principles

First read each applicable `principles/<name>.md` fully, including playbook references. Report decision effects by name; cite only session reads.

- `laziness-protocol` diff/layers; `foundational-thinking` types/shared state before logic; `redesign-from-first-principles` new requirements; `subtract-before-you-add` sequencing; `minimize-reader-load` traceability.
- `outcome-oriented-execution` phased migrations/rewrites; `experience-first` product/UX/scope; `exhaust-the-design-space` novel designs; `build-the-lever` automate nontrivial work/proof.
- `model-the-domain` state/branching/repeated shapes; `boundary-discipline` validation/errors/adapters; `type-system-discipline` types/signatures; `make-operations-idempotent` retries/crashes; `migrate-callers-then-delete-legacy-apis` API replacement; `separate-before-serializing-shared-state` concurrency.
- `prove-it-works` before completion; `fix-root-causes` debugging; `sequence-verifiable-units` multistep/stacks; `test-behavior-not-implementation` tests; `explain-the-number` before measurement/trust/reporting.
- `guard-the-context-window` large inputs/outputs/fan-out; `never-block-on-the-human` reversible decisions; `encode-lessons-in-structure` repeated instructions.

**Two red runs** (same failure after two fixes): stop. `attack-the-premise`: one review-only Fable agent (Claude Code `fable`; Copilot newest `claude-fable-*`; disclose unavailable → `opus` xhigh). Supply output, attempts and diff. Request shared premise and root cause; base third attempt on diagnosis and name it in reply.

## Execution

Act reversibly. Pause before shared force-pushes, deploys, deletion, external messages and merges (merge exception: explicit full send). “Don't stop”/“going to bed”/“run until done”: continue to default full stop.

Follow AGENTS.md “Subagent delegation”: background (multi-turn T3 leads instead follow “Leading long runs in T3 Code”), separate worktrees per parallel implementer, newest family model, merger per slice. Start briefs:
`Read <path>/worker.md before anything else.` (absolute skill folder), then goal/task and file pointers. Shipping: `full send` or `full stop` plus `Ship playbook applies in full, sol-loop review included`. Read diffs; summarize yourself. Fresh retry/fix agent gets original brief, directive, prior report/branch.

Apply [Unslop](unslop.md) to every text output. Follow AGENTS.md. Lead with impact. Distinguish measurements from inference. Run feasible checks yourself.
