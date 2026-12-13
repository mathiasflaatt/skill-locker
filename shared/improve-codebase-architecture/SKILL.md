---
name: improve-codebase-architecture
description: Scan a codebase for deepening opportunities, present them as a visual HTML report, then grill through whichever one you pick.
disable-model-invocation: true
---

Find shallow modules worth deepening for testability and AI navigation. Invoke `codebase-design`; use its exact architecture vocabulary throughout: **module, interface, depth, seam, adapter, leverage, locality**. The interface is the test surface; one adapter implies a hypothetical seam, two a real one. Name domain concepts from `GLOSSARY.md`, not implementation identifiers.

## 1. Scope and explore

Follow the user's direction if given. Otherwise review substantial `git log --oneline` history for recurring hot spots: prioritize likely future changes, widening only if history is scattered. Read `GLOSSARY.md` and relevant `docs/adr/` decisions before scanning.

Spawn a sub-agent to explore organically. Where does one concept require jumping between modules? Which interfaces rival their implementations in complexity? Look for coupling across seams, untested or hard-to-test behavior, and pure functions extracted for testing while bugs hide in callers.

Apply the **deletion test** to each suspect: prefer opportunities where deletion concentrates complexity rather than merely moving it. Respect ADRs; surface conflicts only when actual friction warrants reopening, with a prominent warning naming the ADR and explaining why. For each candidate, explain what becomes easier to test and how a future agent would navigate the change.

## 2. Show candidates

Use [HTML-REPORT.md](HTML-REPORT.md) for scaffold, diagrams and styling. Write one self-contained `<tmpdir>/architecture-review-<timestamp>.html` outside the repo (`$TMPDIR`, fallback `/tmp`; Windows `%TEMP%`). Use Tailwind via CDN and Mermaid via CDN for graphs and sequences; handcraft CSS/SVG for editorial views like cross-sections.

Give each candidate a card:

- Files/modules, friction and plain-English change. **No interface proposal yet.**
- Custom side-by-side before/after diagrams showing deepening.
- Locality, leverage and test improvements.
- Badge: `Strong`, `Worth exploring` or `Speculative`.

End with **Top recommendation** and why. Open via Linux `xdg-open`, macOS `open` or Windows `start`. Give absolute path and ask: “Which of these would you like to explore?”

## 3. Grill the selection

Invoke `grilling` for constraints, dependencies, module shape, what hides behind the seam and surviving tests. For alternative interfaces invoke `codebase-design`'s parallel design-it-twice pattern.

Invoke `domain-modeling` as decisions settle:

- Add new concepts to `GLOSSARY.md` (create when needed); sharpen fuzzy terms immediately.
- For rejection with a durable, non-obvious reason future reviewers need, ask: “Want me to record this as an ADR so future architecture reviews don't re-suggest it?” Skip temporary objections.
