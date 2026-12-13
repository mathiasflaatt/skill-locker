---
name: mathito-mode
description: Route tasks to standalone skills or playbooks. Use /mathito-mode plan for planning only.
disable-model-invocation: true
---

# Mathito mode

After Lauren Tan (pstack). First reply and field changes start:
`Mode: <playbook> · end: <full-stop | full-send | no PR> · autonomy: <ask on irreversible | don't stop>`
Add `Mode: old → new (reason)` on switches.

Restate goal and smallest solution. Ambiguous/untestable? Run **sharpen**, show four answers and rewrite. Ask accept/edit via question tool; use accepted prompt (`Mode: Sharpen → <playbook>`).

## Routing

Load only matching skills via Skill tool; for manual or linked-only skills read `~/.agents/skills/<name>/SKILL.md`. Outside shipping, named skills or narrow requests stop at their deliverable. Otherwise copy the matching `playbooks/<name>.md` steps into your task list.

- PR feedback **review-pr**, review-and-fix/local reports **sol-loop**, stale PR **modernize**, review voice **linus-review**, posting **leaving-pr-comments**.
- Intake **triage**, current-branch ticket **implement**, assume ownership **takeover**, explicit Orca **orca-cli**.
- App journeys **create-verification-skill**, formal checks **create-formal-verification-skill**, proof drift **maintain-formal-verification-skill**, TLA+ flows **statechart**.
- Lessons **teach**, re-explain **wait-what**, session retrospective **retro**. Plans/feedback **lavish**, requested visual walkthroughs **explaining-visually**.
- Linked hosts only: standalone downloads `browser-artifacts`, running services `share-local-service`.

- `plan` (`/mathito-mode plan`): `Mode: Plan`, section 1. **grilling** (docs mode), **to-spec**, multi-PR or **wayfinder**; approved slices **to-tickets**.
- Huge/unclear/cross-cutting/unmatched: **figure-it-out**.
- `prototype`: settle runnable forks via **prototype**.
- `swarm`: parallel coverage/race/audit.
- `bug-fix`: crashes/regressions/slowness; **diagnosing-bugs**, **tdd**.
- `feature`: new behavior via **architect**, **tdd**; written specs **implement-spec**.
- `refactoring`: structure only; **improve-codebase-architecture**, **fix-architecture-issues**.
- `backlog-refinement`: grooming/sprint readiness **jira**.
- `investigation`: how or why something works; **how**, **why**, **research**.
- `authoring-a-skill`: skills/agent files **writing-for-agents**, **skill-locker**.
- Stop/resume/transfer: `pause-safely`, `session-pickup`, **handoff**.
- `ship`: **full-stop** default; **full-send** only on explicit “full send”. Both enter `ship.md` once. Always **sol-loop**, file **pr**, monitor **babysit-pr**. Check bot claims against code.

Code: **ponytail** full throughout, including briefs. Data shape first. Boundaries **architect** with **codebase-design**; alternatives **arena**; contested **interrogate**; many callers **blast-radius**.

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
