---
name: codebase-design
description: Design software module boundaries and interfaces, scan for deepening opportunities or implement named architecture findings.
---

# Codebase Design

Use the vocabulary below for seam questions. Load one additional workflow only when requested:

- Sketch types and boundaries: [architect](architect.md).
- Find deepening opportunities: [scan](improve-codebase-architecture.md).
- Implement existing architecture findings: [fix issues](fix-architecture-issues.md). Never start from a scan alone.

Design **deep modules**: lots of behaviour behind a small interface, testable at a clean seam. Use these terms exactly when designing or restructuring code.

## Vocabulary

- **Module**: anything with one interface and an implementation, from a function or class to a package or tier-spanning slice. Avoid “unit”, “component” and “service”.
- **Interface**: everything callers and tests must know: signatures, invariants, ordering, errors, configuration and performance. Broader than “API”, public methods or TypeScript's `interface`.
- **Implementation**: code inside the module.
- **Depth**: behaviour available per unit of interface learned. A shallow module exposes nearly as much complexity as it implements. Measure leverage, not Ousterhout's implementation-to-interface line ratio: padding adds no value.
- **Seam** (Michael Feathers): location of the interface, where behaviour can change without editing that location. Decide placement separately from what goes behind it. Avoid “boundary” (DDD ambiguity).
- **Adapter**: concrete provider satisfying an interface at a seam. Role, not substance: a Postgres adapter and an in-memory fake can fill the same slot with very different implementations.
- **Leverage**: callers and tests gain more capability for less learning across many uses.
- **Locality**: maintainers concentrate knowledge, changes, bugs and verification in one place. Fix once for all callers.

## Design tests

1. **Deletion**: would removing the module erase complexity (pass-through) or scatter it across callers (valuable)?
2. **Variation**: one adapter suggests a hypothetical seam; two demonstrate real variation. Introduce seams only for actual variation.
3. **Test surface**: tests and callers cross the same external seam. Needing to reach past it suggests reshaping. Internal seams can still support private tests and swappable parts without enlarging the interface.
4. **Simplify**: hide complexity, reduce methods and simplify parameters. Accept dependencies (`processOrder(order, gateway)`) instead of constructing them. Return results (`calculateDiscount(cart)`) instead of mutating caller state.

For dependency-driven deepening, seam discipline and replace-don't-layer testing, read [DEEPENING.md](DEEPENING.md). For radically different parallel interface designs compared on depth, locality and seam placement, read [DESIGN-IT-TWICE.md](DESIGN-IT-TWICE.md).
