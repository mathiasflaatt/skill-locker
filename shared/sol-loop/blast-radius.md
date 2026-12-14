# Blast radius

Map pstack's Cursor names using `~/.agents/pstack/claude-code.md` once per session. Beyond `~/.agents/skills/investigate/how.md` and `~/.agents/skills/investigate/why.md`, find downstream breakage a caller search misses.

## Investigate

For wide changes run `arena` with independent `gpt-6.1-sol` reviewers and synthesize findings.

1. Read the diff and all added, changed or deleted symbols. Pull PR and commits via `~/.agents/skills/investigate/why.md` step 2. Identify implicit behavior changes.
2. Isolate the one or two facts that would clear most risks. Does eviction really touch only dead entries, with no side effects?
3. Inspect pinned library source and local patches. Trace timing (microtasks, unmount, teardown, framework differences), flags and distant consumers across JSON, database columns, wire formats and languages.
4. Follow `~/.agents/skills/investigate/why.md` evidence rules: cite actual `file:line`, report empty searches, never invent callers or APIs. Separate confirmed risks from cleared cases.
5. Prove each pivotal fact. Write and run a test or script calling the exact shipped function with a loud assertion. Paste actual output.

## Evidence ladder

Climb as high as cheap per fact; report where you stopped:

1. Assertion alone (worthless).
2. Source citation, including library code.
3. Step-by-step demonstration that the failure is unreachable.
4. Executed real-code check.
5. Running-app reproduction.

## Reply

Apply [Unslop](../mathito-mode/unslop.md); strip private details before public sharing.

- **What changed**, including nonobvious effects.
- **Safety fact**, evidence level and proof; explicitly mark unproven claims.
- **Risks**: failure path, `file:line`, realistic likelihood and cost, how to check, proof for consequential risks.
- **Cleared**: what you checked and why it's safe.
- **Before merge**: cheapest test or repro catching actual breakage, including your script.
