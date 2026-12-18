### Bug fix

**You own the diagnosis and the verdict. Delegate the fix.**

1. Load **diagnosing-bugs**. Reproduce it yourself on the real surface (app, simulator, browser, CLI). Ask the user only when no surface you control reaches it, and say why.
2. Binary-search the cause: list hypotheses, cut the most problem space per pass, get runtime evidence. Read `~/.agents/skills/why/SKILL.md` for regression history. Confirm the mechanism before you fix. For diagnosis only, remove probes and report without applying a fix.
3. For fixes, start [Ship](ship.md) by default, respecting its scope exceptions. Fix crosses a function boundary: read `~/.agents/skills/architect/SKILL.md` first. Delegate the fix with a tight scope.
4. Verify on the same surface: the original repro passes. Wrong surface or inconclusive is not a pass.
5. With a cheap test path, the failing test lands before the fix (**tdd**).
6. Continue the same Ship run through its final report.

**Reply:** what broke, root cause, fix, failing-then-passing repro output.
