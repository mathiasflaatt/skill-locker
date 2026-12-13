---
name: investigate
description: Explain how code works, where it belongs, why decisions were made, or rephrase the last answer. For active failures use Mathito’s bug-fix playbook.
---

Read only the relevant instructions. Keep the investigation read-only.

- Rephrase the last answer: [clarify](wait-what.md); no new investigation.
- Runtime flow, ownership or layering: [how](how.md).
- Motivation, history, thresholds or postmortems: [why](why.md).

For both, trace behavior first and separate observed facts from inferred motives. Show HTML reports inline in T3 Code. Use [planning’s walkthrough](../planning/explaining-visually.md) only for explicitly requested commentable walkthroughs.
