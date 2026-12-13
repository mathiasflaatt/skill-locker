---
name: domain-modeling
description: Build and sharpen a project's domain model. Use when discussing codebase terminology, writing or editing a GLOSSARY.md, or recording or editing an ADR.
---

# Domain Modeling

Use while shaping the model, not merely reading its vocabulary.

## Locate the context

Default to root `GLOSSARY.md` and `docs/adr/`. If root `GLOSSARY-MAP.md` exists, follow it to the relevant context's glossary and `docs/adr/`; reserve root ADRs for system-wide decisions. Create missing files and directories only when recording a resolved term or decision.

## Challenge language as you design

- Flag glossary conflicts immediately. Quote both meanings and ask which applies.
- Replace vague or overloaded terms with precise candidates: does “account” mean Customer or User?
- Stress-test relationships with concrete edge cases. Can a buyer cancel one item after another ships?
- Check claims against code. If code cancels only whole Orders but the user describes partial cancellation, surface the contradiction and ask which is right.

## Record resolutions immediately

Update `GLOSSARY.md` for each resolved term using [GLOSSARY-FORMAT.md](./GLOSSARY-FORMAT.md). Include domain vocabulary only: no implementation details, decisions, specifications or working notes.

Offer an ADR only when **all three** hold:

1. Reversing the choice would cost significantly.
2. Future readers would find it surprising without context.
3. Real alternatives involved a trade-off decided for specific reasons.

Use [ADR-FORMAT.md](./ADR-FORMAT.md) for qualifying decisions.
