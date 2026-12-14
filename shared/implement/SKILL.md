---
name: implement
description: Implement tickets or specs, write integration tests, or develop test-first with TDD and red-green-refactor.
---

Default implementation to `claude-opus-5.5`. Route complex design, mechanical edits, research and reviews separately per personal AGENTS.md "Model routing".

Before production UI changes validate a **prototype**. Apply [TDD](tdd.md) at agreed seams. For testing alone, stop at the requested tests without committing or starting integration.

For a coordinated spec with dependent tickets or explicit integration mode, follow [integration](implement-spec.md) instead of the local steps below.

For current-branch work, clarify ambiguous tickets; fetch and announce titles first.
Frequently typecheck and run focused tests.
Finish with the full suite, invoke `code-review`, then commit on the current branch.
