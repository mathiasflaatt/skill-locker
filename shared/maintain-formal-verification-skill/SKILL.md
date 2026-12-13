---
name: maintain-formal-verification-skill
description: "Use /maintain-formal-verification-skill for “is the model still true to the code?” or after unchecked merges/refactors. Resync formal checks with verified code and distinguish drift from bugs."
disable-model-invocation: true
---

# Maintain formal verification

From pstack: read `~/.agents/pstack/claude-code.md` once per session to map Cursor names. Catch changes that bypassed project verification. A passing check on a stale description proves nothing about today's code.

Edit only models, harnesses, properties and the verify skill. Keep verification updates separate from product fixes. Never edit product code unless requested, or weaken a property or model to obtain a pass.

## Pass

1. **Inventory.** Read the named project skill or find every skill running a model checker, prover or code-level verifier against named code, regardless of skill name. None? Stop and recommend `/create-formal-verification-skill`. For each check record property, covered code, bounds, assumptions, command and last confirmed sync commit. If missing, use the last commit touching verification files and disclose that fallback.

2. **Baseline.** Before edits, run every check once and record results. Defer judgment on failures until replay.

3. **Trace.** Diff covered code from sync to current commit. Read every intervening change and associated commit message. Follow renames, splits and moves; find new paths touching guarded state, including other writers. Classify each change:
   - **No effect:** confirm against the model or harness, not the message.
   - **Drift:** atomicity, branches, check order, reachable paths or value ranges changed. Update the description.
   - **Intentional contract change:** cite documentation, tests, changelog or commit message establishing intent. Only then change the property; record old and new wording.
   - **Possible breach:** absent evidence of changed intent, treat a resulting failure as a bug candidate.

4. **Resync from code.** Before rerunning, map every changed model or harness step to reviewable code. Match atomic steps one-for-one. Retain bounds unless invalidated; disclose any reduction.

5. **Rerun and challenge.**
   - **Pass:** guard against vacuous success. In an isolated disposable copy, introduce the violation the property should catch (remove a guard or reorder steps). Confirm the check fails, then discard the mutation. Investigate misses before claiming success.
   - **Fail:** replay each counterexample step against real code. An impossible step means drift: explain, repair verification and rerun. If every step is possible, report a product bug. Identify the introducing commit, narrate the sequence in code terms and state harm in one sentence. Include a cheap real-code reproduction or test when available; never commit it to the product.

6. **Refresh the skill.** Update coverage, commands, bounds and assumptions. Record the checked commit as sync point except for blocked checks; explicitly report unmoved markers. Follow the updated skill once as the next agent would to verify its instructions.

## Report per check

Lead with outcome:

- **in sync** — no relevant change; passes.
- **updated** — verification now matches changed code and passes, or **updated + bug** when alignment reveals a breach.
- **bug** — current code violates the verified promise.
- **blocked** — cannot align or run; explain exactly why.

List commits reviewed, verification changes and reasons (shape versus intentional promise, with evidence), baseline and rerun results, mutation evidence, bug details and remaining gaps including uncovered new code. Distinguish drift from bugs explicitly. If a former pass becomes a failure after synchronization, call out the stale pass.
