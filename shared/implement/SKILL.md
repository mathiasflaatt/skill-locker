---
name: implement
description: "Implement features, tickets or specs."
disable-model-invocation: true
---

Implement the work described by the user in the spec or tickets.

For implementation, start [Ship](../mathito-mode/playbooks/ship.md) by default, respecting its scope exceptions. Use the steps below for its change step, then continue through its final report.

If the user passes a ticket reference, fetch it (and its spec, if any) from the issue tracker and state its title before starting. If the reference is ambiguous, ask.

Call the Skill tool with "tdd" where possible, at pre-agreed seams.

Run typechecking regularly, single test files regularly, and the full test suite once at the end.

Once done, commit your work to the task branch unless the user requested uncommitted changes.

Then call the Skill tool with "sol-loop" (or the repo's review skill) to review all commits made in this session. Commit any fixes on top.
