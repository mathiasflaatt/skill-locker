---
name: diagnosing-bugs
description: Diagnosis loop for hard bugs and performance regressions. Use when the user says "diagnose"/"debug this", or reports something broken/throwing/failing/slow.
---

# Diagnosing Bugs

Justify any skipped phase explicitly. Read `GLOSSARY.md` if present and check relevant ADRs during exploration.

**Redact first.** Replace every secret in commands, output and artifacts with `<REDACTED>`. Keep credentials in environment variables. Captures may contain auth headers; quote only signal-bearing lines. If redaction obscures the diagnosis, say so and ask the user.

## 1. Build a tight feedback loop

Spend most effort here. No hypotheses until one runnable command can catch the user's exact symptom on the actual code path. Try roughly in order:

1. Failing test at the seam that reaches the bug (unit, integration or end-to-end).
2. Curl or HTTP script against a running dev server.
3. CLI fixture with stdout diffed against a known-good snapshot.
4. Headless Playwright/Puppeteer script asserting DOM, console or network behavior.
5. Replay a captured request, payload or event log through the isolated path.
6. Throwaway harness: minimal subsystem, mocked dependencies, single triggering call.
7. Property/fuzz loop over 1,000 random inputs for intermittent wrong output.
8. Bisection harness automating boot and check across commits (`git bisect run`), datasets or versions.
9. Differential loop comparing identical input across versions or configurations.
10. Last resort for unavoidable human actions: `scripts/hitl-loop.template.sh` to guide clicks and capture feedback.

Tighten until the command:

- Asserts the specific symptom, not merely absence of crashes.
- Runs unattended except through the human-loop template.
- Takes seconds, not minutes: cache setup, skip unrelated initialization, narrow scope.
- Returns consistent verdicts: pin time and randomness, isolate files and freeze network.

For flakes, target a stable high reproduction rate rather than perfection. Repeat 100 times, parallelize, stress, narrow timing windows or inject sleeps. Raise a 1% rate toward a debuggable 50%.

Run at least once; show the redacted invocation and output. If no loop is possible, **stop before hypothesizing**. List attempts and request reproducing environment access, a redacted artifact (HAR, logs, dump or timestamped recording), or permission for temporary production instrumentation.

## 2. Reproduce and minimize

Watch repeated runs go red on the reported bug, not a neighboring failure. Record exact error, incorrect output or slow timing and retain the original scenario. For flakes confirm the elevated rate.

Remove inputs, callers, configuration, data and steps one at a time. Rerun after each cut; keep reductions that stay red. Proceed only when removing any remaining element makes the repro green.

## 3. Hypothesize

Before testing, show the user 3–5 ranked, falsifiable hypotheses. For each: “If X causes this, changing Y will eliminate it or changing Z will worsen it.” Sharpen or discard anything without a prediction. Incorporate feedback; proceed without waiting if unavailable.

## 4. Instrument

Tie each probe to one prediction. Change one variable at a time. Prefer debugger or REPL inspection, then targeted logs only at distinguishing seams. Tag every debug log with a unique prefix like `[DEBUG-a4f2]`.

For regressions, measure a baseline first (timing harness, `performance.now()`, profiler or query plan), then bisect before fixing.

## 5. Fix and regression-test

Choose a seam reproducing the real call-site pattern, including multiple callers or chained behavior when necessary. Before fixing, turn the minimized repro into a test there and watch it fail. If no such seam exists, document the architectural gap instead of writing a misleading shallow test.

Apply the fix, watch the test pass where available and rerun the original unminimized loop.

## 6. Clean up

Finish only when the original symptom is gone, the regression test passes or its missing seam is documented, and grep confirms all tagged instrumentation removed. Delete prototypes or move them to a clearly marked debug location. State the confirmed cause in the commit or PR message.
