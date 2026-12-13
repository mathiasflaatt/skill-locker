---
name: grilling
description: Use for any "grill" request or to stress-test a plan, design or idea. Docs mode records decisions.
---

Map decisions and dependencies as a **design tree**. In docs mode (planning or requested documentation), invoke `domain-modeling` first and record settled glossary terms and ADRs as you go. Interview in rounds:

1. Dispatch sub-agents for discoverable facts; never ask the user. Pending research blocks only dependent questions. Ask the rest now rather than waiting for exploration to finish.
2. Ask the entire **frontier** now: every decision with settled prerequisites. Defer anything depending on another open question. Before asking about terminology, naming or ADRs, invoke `domain-modeling`.
3. Number questions, separating them with `---`. Recommend an answer for each:

```
❓ **Q1** - **<title>**: <question and options>

➡️ <recommendation>
```

Wait for user decisions. Reshape the tree after answers; recompute the frontier as facts arrive. Repeat until every branch is settled, no research pending or assumptions left. Act only after the user confirms shared understanding.
