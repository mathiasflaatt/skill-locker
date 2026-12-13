---
name: to-tickets
description: Break a plan, spec, or the current conversation into a set of tracer-bullet tickets, each declaring its blocking edges, published to the configured tracker (edges as text in one file per ticket locally, or native blocking links on a real tracker).
disable-model-invocation: true
---

## Gather context

Use the conversation. Fetch any supplied spec path, issue number or URL and read the full body and comments. Explore unfamiliar code, use glossary terms in titles and descriptions, and respect relevant ADRs.

For missing tracker or label conventions, read `docs/agents/issue-tracker.md` and `docs/agents/triage-labels.md`; ask if absent. Invoke the repo's `writing-github-issues` via Skill if available. Its format and rules override these templates.

## Slice and confirm

Identify prefactoring that simplifies implementation and schedule it first. Each **tracer bullet** must fit one fresh context window, cross all relevant layers (schema through API, UI and tests), and deliver independently demonstrable or verifiable behavior.

**Wide refactors:** When one mechanical change breaks callers across the codebase and no vertical slice can land green, use expand–contract:

1. Expand by supporting both forms.
2. Migrate callers in independently green batches sized by blast radius (package or directory). Each batch gets a ticket blocked by expansion.
3. Contract by deleting the old form once no callers remain. Every batch blocks this ticket.

If batches cannot stay green independently, keep the sequence on a shared integration branch. Require green only on a final integrate-and-verify ticket blocked by all batches.

Present a numbered list with each short **Title**, **Blocked by** (only genuine prerequisites) and **What it delivers** end to end. Ask about granularity, dependencies and possible merges or splits. Iterate until approved.

## Publish blockers first

Never modify or close the parent. Describe user-visible behavior, not implementation layers. Omit paths and code except essential, attributed prototype snippets that express decisions more precisely than prose.

**Local:** One file per ticket at `.scratch/<feature-slug>/issues/<NN>-<slug>.md`, starting at `01`:

```markdown
# <NN>: <Ticket title>

**What to build:** <behavior>
**Blocked by:** <numbers/titles or "None (can start immediately)">
**Status:** ready-for-agent

- [ ] <Acceptance criterion>
```

**Tracker:** One issue per ticket. Apply `ready-for-agent` unless instructed otherwise. Use native blocking/sub-issue links where available, otherwise list real issue references.

```markdown
## Parent
<Link only when sourced from an issue; otherwise omit section.>

## What to build
<behavior>

## Acceptance criteria
- [ ] <criterion>

## Blocked by
<blocking references or "None (can start immediately)">
```

Work the **frontier**: tickets with all blockers complete, including those with none.
