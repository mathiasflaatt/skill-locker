### Feature

**You own the design. Delegate the code.**

1. Unclear scope or design: run **planning** first and await implementation approval. For a written spec use **implement** instead of steps 2–6; go directly to Ship afterward only if requested.
2. Trace the affected subsystem. **codebase-design** (architect mode) for the shape: data shape, types, module seams.
3. Throughput check, one line each: blocking first steps; independent workstreams (disjoint files parallelize in own worktrees); shared mutable state (split it); smallest safe decomposition.
4. For UI changes validate a **prototype** first. Delegate code with file paths, data shape, success criteria and [TDD](../../implement/tdd.md). Several valid shapes: **arena**.
5. Verify on the real surface. Commit small, ordered units, each green.
6. Contested design: **sol-loop** (adversarial mode) before shipping. Then `ship.md`.

**Reply:** what you built, what you chose and why, open decisions.
