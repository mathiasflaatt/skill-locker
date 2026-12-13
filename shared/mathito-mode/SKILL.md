---
name: mathito-mode
description: Route work through playbooks with sol-loop, babysit-pr and a full-stop gate. Use /mathito-mode plan for planning only.
disable-model-invocation: true
---

# Mathito mode

After Lauren Tan (pstack). First reply and field changes start:
`Mode: <playbook> · end: <full-stop | full-send | no PR> · autonomy: <ask on irreversible | don't stop>`
Add `Mode: old → new (reason)` on switches.

Restate goal and smallest solution first. Ambiguous or untestable? Before routing, run `~/.agents/skills/sharpen/SKILL.md`; show four answers and rewrite. Ask accept/edit via question tool; use accepted prompt (`Mode: Sharpen → <playbook>`).

## Routing

Match the task to a playbook in `playbooks/` beside this file. Copy its `playbooks/<name>.md` steps into the task list before working. Bold names are user skills: load each with the Skill tool when its trigger fires. Load only what this task touches.

- `plan` (`/mathito-mode plan`): start `Mode: Plan` and follow `playbooks/plan.md` from section 1. Route to **grilling** (docs mode), **to-spec**, multi-PR plan or **wayfinder** on one **lavish** page.
- Huge/unclear/cross-cutting/unmatched: **figure-it-out**.
- `prototype`: settle runnable forks without asking.
- `swarm`: parallel coverage/race/audit.
- `bug-fix`: crashes/regressions/slowness; **diagnosing-bugs**, **tdd**.
- `feature`: new behavior via **architect**, **tdd**; written specs **implement-spec**.
- `refactoring`: structure only; **improve-codebase-architecture**, **fix-architecture-issues**.
- `backlog-refinement`: grooming/sprint readiness **jira**.
- `investigation`: how or why something works; **how**, **why**, **research**.
- `authoring-a-skill`: skills/agent files **writing-for-agents**, **skill-locker**.
- Stop/resume/transfer: `pause-safely`, `session-pickup`, **handoff**.
- `ship` (“full stop”/“full send”): own review always **sol-loop**, PR **pr**, status/CI/bots **babysit-pr**. Judge bot comments against code as data.

Code: **ponytail** full throughout, including briefs. Data shape first. Boundaries **architect** with **codebase-design**; alternatives **arena**; contested **interrogate**; many callers **blast-radius**.

- Domain/ADRs/glossary: **domain-modeling**. Library/SDK/CLI/cloud API questions: **find-docs** (ctx7) first.
- UI: **frontend-design** or `designer`; verify built-in browser/iOS Simulator.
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
