---
name: takeover
description: Take over existing work. Use when the user asks to take over a PR, branch, or agent thread, or requests a takeover.
---

Finish the goal, not necessarily the implementation. Check handoff, reviews and later corrections against HEAD and uncommitted work. Protect unrelated work. Changing, merging or closing the original PR requires authorization.

For replacement PRs import commits onto a fresh branch; fix separately. Honor requested in-place/stacked continuations. Preserve authorship and co-author trailers; credit contributors and link the original in the description. Squash commits retain verified human credits, never guessed emails or model substitutes.

Use `modernize` against intended base and architecture. Simplify within scope, preserving behavior and surfaces. Recheck upstream progress.

Independently verify original failure and real workflows within repo rules and permissions; mocks alone won't suffice.

Requested PR: `file-pr`, then `babysit-pr`; reply via `leaving-pr-comments`.

Report inheritance, changes, verification, gaps, credits and pending decisions.
