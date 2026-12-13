---
name: better-interface
description: Reviews a screen, flow or whole interface across accessibility, layout, writing, typography, color, UI polish and motion, and returns one ranked report.
---

# Interface

Orchestrate domain reviews into one evidence-based verdict. Stay read-only unless asked to implement findings. Then limit edits to the consolidated report and rerun relevant checks.

## Resolve scope

For branches, pull requests, commit ranges or uncommitted changes, ask the user to run `interface-review`. It's user-invoked; never start it or infer the diff yourself. On handoff, apply this review to its surfaces. Only `Introduced` and `Regression` count toward cap and verdict; `Pre-existing` alone means `Approve`.

Otherwise infer the screen, flow, feature or repository from request and workspace. State scope. Cover every domain throughout, including existing empty, loading, error and narrow-width states. If too large for credible inspection, choose one complete flow: the request's focus, otherwise the mandatory entry path. Name exclusions; never imply broader coverage.

## Reconnaissance

Identify framework, styling system, component library, tokens, supported viewports and preview/test commands. Use project idioms for fixes.

Read and name applicable `CONTRIBUTING.md`, `CODING_STANDARDS.md`, `AGENTS.md`, `CLAUDE.md`, design-system docs, Storybook and interface ADRs, or state none found. Respect deliberate choices of density, radius or voice. Conventions settle taste but never override triggers or domain rules. Report a faulty guideline or token once at its source with all affected locations.

## Use domain skills as the sources of truth

Load and complete each skill's principles, references and verification before consolidation. Replace standalone scales and formats with this review's.

1. `better-accessibility`
2. `better-layout`
3. `better-writing`
4. `better-typography`
5. `better-colors`
6. `better-ui`
7. `better-motion`

For unavailable skills, name each missing skill, mark its domain `Not reviewed` and continue without substitutes, reconstructed rules or holistic claims. Support coverage with files, components or checks; otherwise mark `Not reviewed` and explain.

## Verify

Run safe relevant project checks. Report exact commands or interactions and results. Every finding shows the current implementation at `path/to/file:line`. Source proves deterministic consequences (fixed `384px` panel at `320px`), but inspect rendered states for runtime or visual judgments. Screenshots alone cannot prove code findings. Mark unavailable checks `Not verified`, never findings.

## Rank by user impact

- `HIGH`: blocked task, misleading behavior, hidden content or controls, data-loss risk or repeated systemic failure.
- `MEDIUM`: meaningful harm to comprehension, efficiency, adaptability or consistency.
- `LOW`: isolated polish with limited task impact.

**Escalation triggers** determine severity, not rule applicability. Once confirmed by the owning skill, list every trigger first as `HIGH`, outside the cap, regardless of surface:

- Unnamed interactive control, invisible keyboard focus or pointer-only path.
- Motion or autoplay ignoring `prefers-reduced-motion`.
- Clipping, overlap or inaccessibility at 320px width or 200% zoom.
- Rendered body or control text below required contrast.
- Color alone conveying state or meaning.
- Destructive action lacking confirmation, undo or distinct treatment.
- Truncation with no access to full value.
- Content or controls hidden beyond a scroll edge or disclosure without visible cue.
- Error without recovery instructions.
- Semantic color contradicting meaning, e.g. danger for non-destructive actions.
- Motion-only state change without persistent color, icon or label.

## Consolidate and report

One row per root cause, all confirmed locations. Assign the underlying rule's owner; put secondary effects in **Why**. Within severity prioritize reach and leverage, shared fixes before leaf fixes. Cap ordinary findings at 15; never pad.

Propose the first effective fix:

1. Delete redundancy. If the change added it, report deletion as **After**.
2. Use native elements, controls or focus indicators.
3. Reuse existing tokens, spacing or curves.
4. Correct the value exactly as the owner specifies.
5. Add a token, wrapper, media query or necessary ARIA.

For example, remove a separator when spacing already groups the items. Restore the browser ring before designing a custom one. If several components inherit a failing contrast pair, show the shared token's current value and correction once, with evidence for each confirmed use. A short report or no findings is valid.

Finish in [review-format.md](review-format.md): scope, coverage, one ranked findings table, verification and verdict. `Approve` requires actual inspection of claimed coverage.
