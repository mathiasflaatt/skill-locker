---
name: why
description: "Use for 'why does X work this way', 'why we picked Y', design rationale, regressions, postmortems, or data-backed thresholds. Discovers available MCPs and queries each evidence category (source control, issue tracker, long-form docs, real-time chat, infrastructure observability, error tracking, product analytics warehouse) in parallel, then returns a cited read on decisions and tradeoffs. Use how for runtime behavior."
disable-model-invocation: true
---

For pstack, read `~/.agents/pstack/claude-code.md` once per session and map Cursor names. Read `references/epistemics.md` for confidence and phrasing. Separate evidence from inference. Trace earlier decisions rather than trusting the latest commit.

## Agent settings

Use `generalPurpose`, `readonly: false` for every spawn. Ask/readonly mode disables MCP investigation and citation checks. Investigators must not write.

Set `model` from the named `pstack-models.mdc` role, defaulting if absent. Omit it for `auto` or `inherit-parent`. If Task rejects the slug, disclose fallback to the default. If rejected again, choose the closest valid same-family slug from the error. Choose reasoning and fast/standard speed per **poteto-mode**, Subagents.

## Step 1. Understand the target and question

Identify the target and motivation sought. If vague, infer from discussion, open files, cursor or edits. State your interpretation and proceed.

## Step 2. Establish the code anchor

Build the anchor inline before dispatch: paths, line ranges, symbols, recent commits, PR numbers (`(#1234)`) and linked ticket IDs. Trace renames and patches. Fetch PR bodies and discussion for substantive commits.

```sh
git blame -L <start>,<end> <file>
git log --follow -p -- <file>
git log --oneline -20 -- <file>
git log -1 --format=%B <commit>
gh pr view <number> --json title,body,author,createdAt,mergedAt,labels,closingIssuesReferences,comments,reviews
```

## Step 3. Investigate in parallel

Discover MCPs via Cursor's available-tools map or exposed `mcps/` directory. Classify each by primary evidence using server names, instructions, tools and resource descriptions. Record ambiguities in the coverage map.

1. Source control: always investigate git history, `gh` reviews, comments and tests for implementation rationale.
2. Issue tracker: business and product requirements.
3. Long-form documents: original design reasoning.
4. Real-time team chat: undocumented deliberation.
5. Infrastructure observability: runtime pressures behind timeouts, retries or limits.
6. Error tracking: exception histories behind defensive code.
7. Product analytics warehouse: experiments, flags, migrations and thresholds.

Search all seven by default. Document null results. Justify every skip in Sources Consulted: missing MCP (coverage gap) or demonstrable irrelevance only. Answer inline only for a trivial single-commit target fully explained by its PR after explicitly confirming redundancy across all seven categories.

In one message spawn one investigator per available category, each owning one tool or MCP. Role `why investigators`, default `grok-4.7-xhigh-fast`. Supply:

- Filled `references/investigator-prompt.md`, code anchor and original question.
- `references/sources/<source>.md` for that source, adapted per `references/source-playbook.md`.
- For defensive code (guards, retries, flags, limits, OOM handling), also `references/sources/incident-postmortem.md`.

For example, a build-only script with no runtime path can justify skipping exception tracking. A thin PR discussion cannot justify skipping team chat.

## Step 4. Synthesize

Spawn one `why synthesizer`, default `claude-opus-5-5-xhigh`. Supply all findings, nulls and justified skips, anchor, original question, mandatory `references/epistemics.md` framework and `references/synthesizer-prompt.md`. Require citation spot-checks.

## Step 5. Present

Present its cited response with only light clarity edits or conversational context. Preserve confidence language and separate:

- The Question
- The Code in Question
- What We Found
- What We Can Reasonably Infer
- Competing Hypotheses
- What We Don't Know
- Sources Consulted (one line per investigator, including empty searches and skips with reasons)
- Confidence Summary

When planning a change, insert Preserve / Change / Avoid / Risk constraints derived from the history immediately after Sources Consulted.
