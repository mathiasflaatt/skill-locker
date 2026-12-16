### Bug fix

**You own the diagnosis and the verdict. Delegate the fix.**

1. Follow [diagnosis](diagnosing-bugs.md) phases 1–4 on the real surface. Use **investigate** (why) for regression history. For diagnosis only, remove probes and report without applying a fix.
2. For fixes, start [Ship](ship.md) by default, respecting its scope exceptions. For fixes crossing a function boundary use **codebase-design** (architect mode). Delegate a tightly scoped fix with the repro. Follow diagnosis phases 5–6 and [TDD](../../implement/tdd.md): fail before fixing, then rerun the original repro. For UI changes use **prototype** first.
3. Continue the same Ship run through its final report.

**Reply:** what broke, root cause, fix, failing-then-passing repro output.
