### Plan

**You own the plan, not the code. The plan is the deliverable. Do not implement.** The `planning` skill and mathito-mode both run this file.

## 1. Route

One or two files with an obvious approach: skip the plan, say so, go to Feature or Bug fix.

Otherwise size the scope, then ask the user to pick the route as the first `.question` form on the Lavish page (section 2), not with the harness's question tool. Your recommendation is the `rec` option, and each option has one line on why it fits or not:

| Route | Scope | Output |
|---|---|---|
| `grill-with-docs` (`~/.agents/skills/grill-with-docs/SKILL.md`) | An idea or design still loose. The user's thinking needs a stress test before anything is written. | Settled decisions, glossary terms, ADRs |
| `to-spec` (`~/.agents/skills/to-spec/SKILL.md`) | One PR's worth, already discussed. | One spec on the issue tracker |
| Multi-PR plan (section 3) | Several PRs or phases, one session can hold it. | A plan page with PRs, dependencies, verification |
| `wayfinder` (`~/.agents/skills/wayfinder/SKILL.md`) | Bigger than one session, wrapped in fog. | A map of decision tickets on the issue tracker |

Load each route skill by reading its `~/.agents/skills/<name>/SKILL.md` file directly (these skills set `disable-model-invocation: true`, so the Skill tool hides or refuses them). Routes chain: a loose idea runs grill-with-docs first, then the route its result fits. Put the chosen route in the mode line: `Mode: Plan (grill-with-docs → to-spec)`.

## 2. Rules for every route

- **Lavish.** Load **lavish** and follow AGENTS.md "Feedback loops use Lavish": one artifact file per topic (`.lavish/<topic>.html`), styled with `paper.css`, laid out by `~/.agents/lavish/GUIDE.md` (Plan mode; grill rounds use the Grill mode). Give the session link. Each route shows its work there, not in chat:
  - grill-with-docs: each grill question is a `.question` form, recommended answer marked `rec`; decisions and new glossary terms move into **Settled so far** as they settle.
  - to-spec: the spec as a page (what changes and why, today versus after, steps, where in the code) before you publish it.
  - Multi-PR plan: section 3.
  - wayfinder: the map (destination, decision tickets, which waits on which) as a drawing that links each ticket.

  Collect answers with `lavish-axi poll`, and announce each new round with `--agent-reply`. Loop until every `.question` is answered.
- **Planner model.** Subagents that plan, design, research for the plan, or review it run one tier above normal work: in Claude Code `model: "fable"`; if the schema or the account rejects it, `model: "opus"` with `effort: "xhigh"`. In Copilot, the newest top-tier model. Name the model in the brief and the report. Implementation after approval goes back to AGENTS.md's normal choice.
- **Settle by running.** A question a prototype can answer goes to `prototype.md`, not to the user. Ask only product or preference calls.
- **Approve.** Wait for a clear go from the Lavish poll or in chat. Then publish (spec, tickets, map) or hand to the playbook that builds it. Execution starts only on the user's go.

## 3. Multi-PR plan

1. Open with what changes, the PR ids in landing order, and the dependency graph: which PRs branch from trunk, which wait for which, and the files each may touch.
2. One section per PR. One PR is one change with its own evidence (`sequence-verifiable-units`). Each has a checkbox list for what it depends on, the files it edits, the one change it builds, the result you see, and its verification.
3. Tests alone are not verification. A PR is verified when its unit, live and (for perf work) perf boxes are all checked. A live box drives the real surface with a scenario and a pass predicate. A perf box names the metric, the probe, the trunk baseline measured first, and the number that fails.
4. After approval: read `~/.agents/skills/to-tickets/SKILL.md` for the PRs, or `~/.agents/skills/implement-spec/SKILL.md` to build them.

**Reply:** the route, the page URL, what was published or approved, what stays unproven.
