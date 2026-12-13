---
name: to-spec
description: "Turn the current conversation into a spec and publish it to the project issue tracker: no interview, just synthesis of what you've already discussed."
disable-model-invocation: true
---

Synthesize the conversation and codebase without interviewing the user. Explore unfamiliar areas, use the domain glossary and respect relevant ADRs.

For missing tracker or label conventions, read `docs/agents/issue-tracker.md` and `docs/agents/triage-labels.md`; ask if absent. If available, invoke `writing-github-issues` via Skill. Its rules and format override this template.

1. Sketch test seams and confirm them with the user. Prefer existing seams at the highest possible level. Propose new ones only where needed, equally high. Aim for one seam overall.
2. Draft the sections below and publish the issue with `ready-for-agent`. Skip further triage.

## Problem Statement

Describe the problem from the user's perspective.

## Solution

Describe what changes for the user.

## User Stories

Number an exhaustive list covering every aspect of the feature:

1. As an <actor>, I want a <feature>, so that <benefit>.

## Implementation Decisions

List agreed modules, interface changes, developer clarifications, architecture, schema changes, API contracts and interactions. Omit paths and code. Only where prototype code expresses a decision more precisely than prose, inline the essential fragment alongside that decision and credit the prototype.

## Testing Decisions

Explain how tests exercise external behavior rather than internals. Name modules under test and similar existing tests.

## Out of Scope

List exclusions.

## Further Notes

Add remaining feature context.
