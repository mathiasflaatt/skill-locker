---
name: create-formal-verification-skill
description: "Generate a project-local skill that formally verifies the code where a bug costs the most and tests reach the least, in any language, with whichever verification tool fits. Use for /create-formal-verification-skill, \"model-check this race\", \"prove this invariant\", or when concurrency, retries, state machines, parsers, or unsafe code need more than tests."
disable-model-invocation: true
---

# Create a formal verification skill

Map pstack's Cursor names via `~/.agents/pstack/claude-code.md` once per session.

## Choose one property

Start with the named bug or area. Inspect code; ask only about unobservable facts. Choose the promise whose violation most harms users where tests rarely reach, not the easiest proof. State the property and harm in one plain sentence each.

Pick the cheapest adequate tool developers can install and run. Explain why:

- Event ordering: model-check a small design model, defaulting to TLA+ across languages.
- Input-dependent properties (overflow, memory safety, data structures): prefer a verifier operating on actual code, e.g. SMT-backed. If unavailable, disclose this and test generated inputs on real code, not a hand model. Distinguish testing from proof.
- All sizes when bounds cannot suffice: consider a proof assistant.

## Verify

Use repository names. Link every model or proof element to reviewable code; model only truly atomic steps as indivisible. Specify bounds, assumptions and exclusions. A pass covers only the stated scope.

Show each property failing on a broken variant, such as reordered steps. If existing code violates it, preserve the finding. Describe the counterexample as short steps in code terms. Never weaken checks for green or fix product code without request.

## Generate a reusable skill

Write a project-local skill with YAML frontmatter naming the area and invocation conditions. Give an unfamiliar agent real paths, commands and terminology, no placeholders:

- Map each check to covered files/functions and last confirmed sync commit. Compare changes since then; advance only after confirming fidelity at the new commit.
- Pin tool version and provide one fast command. Explain distinguishing modeling mistakes from product bugs and updating verification for intentional changes.
- For TLA+, require pstack [`/statechart`](../statechart/SKILL.md) for every result: shortest plain-language violation paths or passing state chart. In generated instructions and scripts use only its name; never copy paths, commands or options.

## Prove and hand off

Follow generated instructions on a scratch change breaking real code. Require detection; repair missed checks or broken instructions, not the mutation. Revert scratch edits and rerun to baseline: passing or only reported findings.

Report property, tool rationale, scope, limits, plain findings and rerun command. Suggest another target only if closely ranked. Recommend `/maintain-formal-verification-skill` after unchecked changes.
