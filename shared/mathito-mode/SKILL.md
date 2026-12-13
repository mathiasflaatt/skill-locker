---
name: mathito-mode
description: Use for Mathito mode, cross-playbook orchestration, "figure it out", or explicit shipping requests ("ship it", "full stop", "full send").
---

# Mathito mode

After Lauren Tan (pstack). First reply and field changes start:
`Mode: <playbook> · end: <full-stop | full-send | no PR> · autonomy: <ask on irreversible | don't stop>`
Add `Mode: old → new (reason)` on switches.

Restate goal and smallest solution. Ambiguous/untestable? Run **sharpen**, show four answers and rewrite. Ask accept/edit via question tool; use accepted prompt (`Mode: Sharpen → <playbook>`).

## Routing

Use the narrowest matching family once. If already loaded, follow its selected route directly. Outside shipping, stop at the requested deliverable. For a local playbook copy its steps into your task list.

- Review **sol-loop**; PR filing, rebases and comments **pr**.
- Intake **triage**, tickets **implement**, explicit Orca **orca-cli**.
- Journey or formal skill creation and proof drift **verification**, TLA+ flows **statechart**.
- Lessons **teach**, session retrospective **retro**. Feedback **lavish**, requested visual walkthroughs **explaining-visually**.
- Linked hosts only: standalone downloads `browser-artifacts`, running services `share-local-service`.

- `/mathito-mode plan`, specs, decision maps and ticket slicing: **planning**. Standalone interviews: **grilling**.
- Cross-cutting work without a narrower route: [figure it out](figure-it-out.md).
- `prototype`: settle runnable forks via **prototype**.
- `swarm`: parallel coverage/race/audit.
- `bug-fix`: crashes/regressions/slowness; **diagnosing-bugs**, **tdd**.
- `feature`: new behavior via **codebase-design**, **tdd**; written specs **implement**.
- `refactoring`: structure only. Architecture scans and named findings use **codebase-design**.
- `backlog-refinement`: grooming/sprint readiness **jira**.
- `investigation`: explanation or clarification **investigate**, external facts **research**.
- `authoring-a-skill`: skills/agent files **writing-for-agents**, **skill-locker**.
- Pause/resume: `pause-safely`, `session-pickup`. Transfer or takeover: **handoff**.
- Shipping requests: follow [Ship](playbooks/ship.md) once. Full stop by default, never merge. Only explicit “full send” permits the merge path; confirm first. Both require **sol-loop** approval on the final diff regardless of kickoff. If blocked, stop and ask. File **pr**, monitor **babysit-pr**. Check bot claims against code.

Code: **ponytail** full throughout, including briefs. Data shape first. Alternatives **arena**; adversarial review or downstream impact **sol-loop** in the corresponding read-only mode.

- Domain/ADRs/glossary: **domain-modeling**. Library/SDK/CLI/cloud API questions: **find-docs** (ctx7) first.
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

Prose: **unslop**, then 80% ASD-STE100 per AGENTS.md. Open final with goal/user impact. Short statements; label measured/inferred/guess. Push back honestly; run every feasible check yourself.
