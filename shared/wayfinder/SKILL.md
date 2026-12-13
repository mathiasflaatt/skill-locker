---
name: wayfinder
description: Plan a huge chunk of work (more than one agent session can hold) as a shared map of decision tickets on your issue tracker, and resolve them one at a time until the way to the destination is clear.
disable-model-invocation: true
---

Wayfinding charts a route through uncertainty in any domain. **Plan by default.** Each ticket settles a question, not a slice of implementation. When only execution remains, hand off unless the map's Notes explicitly include execution. Resolve **at most one ticket per session**, except research.

## The map

Use the configured tracker. If unspecified, read `docs/agents/issue-tracker.md` and `docs/agents/triage-labels.md`; ask if missing. Consult "Wayfinding operations" for map, child, blocking and frontier operations. Default to local Markdown if no tracker is provided.

Create one canonical issue labelled `wayfinder:map`. Use linked issue **titles** in all human-facing text, including narration and the index. Never substitute bare IDs, numbers or slugs.

The map indexes decisions. Each answer lives only on its ticket. Query open children instead of listing them on the map.

```markdown
## Destination
<One or two lines defining the spec, decision or change this effort leads to.>

## Notes
<Domain, skills every session should consult, standing preferences and execution overrides.>

## Decisions so far
- [<closed ticket title>](link): <one-line answer gist indicating relevance>

## Not yet specified
<In-scope fog to revisit as decisions land.>

## Out of scope
<Work explicitly excluded and why. Link any closed tickets.>
```

## Tickets

Each child issue has a tracker ID, one `wayfinder:<type>` label and a body sized for one 100K-token session:

```markdown
## Question
<The decision or investigation to resolve>
```

Create children first, then wire blockers in a second pass using their IDs. Use native dependencies so people can see availability in the tracker. Fall back to body conventions only without native support.

The **frontier** consists of open, unassigned children whose blockers are all closed. Assignment to the developer driving the map claims a ticket. Claim before work, skip others' claims and account for concurrent edits by parallel sessions.

## Ticket types

AFK means the agent works alone. HITL requires live human participation. Never answer for the human.

- `grilling` (HITL, default): Always invoke `grilling` via Skill for the decision conversation.
- `prototype` (HITL): When appearance or behavior is unclear, invoke `prototype` via Skill. Make a cheap artifact (outline, stub, UI or logic) for the human to react to. Link it from the ticket.
- `research` (AFK): When a decision needs facts outside the working directory, dispatch a subagent to invoke `research` via Skill. Investigate documentation, third-party APIs or knowledge bases. Capture findings on a throwaway `research/<name>` branch and put a context pointer on the ticket.
- `task` (AFK or HITL): Only for work blocking a decision, such as provisioning access to evaluate a service. It must unblock discussion rather than deliver the destination. Do it independently where possible; otherwise give the human a precise checklist. Resolve only once complete. Record actions and facts later tickets need, such as credential locations, URLs or row counts.

## Fog of war

The destination fixes scope. Classify each unknown by whether you can **phrase** the question now, not whether you can answer it.

- **Ticket:** A precise question, even if blocked.
- **Not yet specified:** In-scope questions too vague to ticket. Sketch areas to revisit without pre-slicing them. One patch may graduate into several tickets or none. Exclude decided and ticketed questions.
- **Out of scope:** Anything beyond the destination, however precise. Never graduate it. A redrawn destination starts a fresh effort. If an existing ticket belongs here, close it and add one linked line explaining what and why under Out of scope, never Decisions so far.

## Chart the map

Given a loose idea:

1. Invoke `grilling` via Skill to name the destination before making tickets.
2. Grill again breadth-first across the whole effort. Identify outstanding decisions and immediate starting points. If no fog remains and one session suffices, stop and ask how to proceed.
3. Create the map with Destination, Notes, initial fog and an empty decision index.
4. Create all currently specifiable tickets, then wire blocking edges. Leave imprecise questions in the fog.
5. Launch all new research subagents in parallel as above.
6. Stop. Charting resolves nothing by hand.

## Work through the map

Given a map URL or number:

1. Load the map once and orient to Destination. Invoke the skills named in Notes via Skill. Fetch related or closed ticket bodies only as needed.
2. Take the named ticket if supplied; otherwise choose the first frontier ticket in order yourself. Claim it before starting.
3. Resolve it according to type. When uncertain invoke `grilling` via Skill.
4. If outside scope, follow the scope rule instead. Otherwise post the answer as a **resolution comment**, link assets rather than pasting them, close the ticket and append its linked gist to Decisions so far.
5. Reassess the map. Create newly visible tickets and wire dependencies, removing graduated fog from Not yet specified. Close newly excluded tickets under the scope rule. Update or delete invalidated tickets.

The map is done when the route is clear and no tickets remain open.
