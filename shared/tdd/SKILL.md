---
name: tdd
description: Test-driven development. Use when the user wants to build features or fix bugs test-first, mentions "red-green-refactor", or wants integration tests.
---

Apply these rules before and during every red → green cycle. Read `GLOSSARY.md` if present for test and interface vocabulary. Respect local ADRs.

## Agree the seams

A **seam** is a public boundary where behavior is observable. Ask: “What's the public interface, and which seams should we test?” Prioritize critical paths and complex logic. Write down the seams and confirm them with the user **before writing any tests**. Test only confirmed seams.

If interface shape, module depth or seam placement is uncertain, invoke `codebase-design` for shared design vocabulary, as a reference rather than a session.

## One tracer bullet per cycle

1. **Red:** At one seam, write one failing test describing a capability (“user can checkout with valid cart”). Observe through the public interface so refactoring preserves the test. Avoid private methods, mocked internal collaborators and side channels like direct database queries.
2. Check expectations independently against a known-good literal, worked example or spec. Recomputing production logic, even in a handmade snapshot, makes the assertion tautological.
3. **Green:** Implement only enough to pass. Let this cycle inform the next vertical slice. Batching tests ahead of implementation locks in imagined behavior; skip speculative features.

Leave refactoring to review (`sol-loop`), outside this loop.

See [tests.md](tests.md) for examples and [mocking.md](mocking.md) for mocking guidelines.
