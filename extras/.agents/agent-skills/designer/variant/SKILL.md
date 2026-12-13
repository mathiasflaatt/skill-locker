---
name: variant
description: Builds multiple variants of a component you're working on and helps you iterate and pick one.
disable-model-invocation: true
---

# Variants

Build distinct answers to one brief behind a picker on the real page. Don't rank them. For review use `interface-review` and `better-interface`, stress testing `break`, product states `state-machine`.

## 1. Scope one piece

Explore the metric card, not the dashboard. If several pieces, list candidates and ask which. Restate piece, location and job in one sentence.

## 2. Learn the ground

Read styling, component and motion libraries; color, spacing, radius, type and easing tokens; product density and voice; host background, neighbors and widths. Keep directions shippable within those bounds. Without a project, disclose using neutral grays, one accent and system fonts.

## 3. Name the axis before writing code

Choose one primary axis as picker group heading. Vary secondary choices only as consequences:

- `better-layout`: structure (grouping, order, columns, collapse) or density (spacing, capacity).
- `better-colors`: emphasis (filled color versus recession).
- `better-typography`: type (scale steps, weight contrast, measure).
- `better-writing`: voice (labels, tone, copy length).

List three variants (five only on request), each with a descriptive name like Quiet or Editorial and a distinct position in one phrase. Move or cut cosmetic duplicates.

## 4. Build

Use real page chrome and neighbors, product copy, plausible names and actual item counts. Avoid lorem ipsum and artificially short lists that hide structural differences. Render one full-size variant at a time; thumbnails distort spacing and scale. Without a host, use one self-contained HTML file with the same picker.

Follow [picker.md](picker.md): shareable URL parameter (`?__variant=quiet`), independently scrolling grouped list beside piece, grouped select above when tight. Keep picker visibly outside project styling. Variants may import production components; only host imports variants; no other harness imports into production.

Before admission enforce all `better-interface` escalation checks equally. Explain and drop directions that require exceptions:

- Accessible control names, visible focus, keyboard parity with pointer.
- Motion and autoplay respect `prefers-reduced-motion`.
- No clipping, overlap or unreachable content at 320px or 200% zoom.
- Required body/control contrast; no color-only meaning/state or motion-only changes. Respect semantic colors.
- Destructive actions have confirmation, undo or distinct treatment.
- Full truncated values accessible; visible cues for scroll overflow and disclosures.
- Every error explains recovery.

## 5. Present and stop

Load once in an available browser; flip through all variants. Verify rendering, interactions and clean console. Otherwise disclose and give URL for user verification.

| Variant | Axis position | Right when | Costs |
| --- | --- | --- | --- |
| Quiet | Lowest visual weight | Daily use | Less memorable |
| Editorial | Largest type, most space | A moment deserves weight | Eats vertical space |

Give picker URL, switching key and evaluated width (375px and 1440px may differ). Never mark favorites. If asked directly, base advice on exposure frequency and product personality.

## 6. Promote or iterate

On selection implement winner in place per project conventions. Remove alternatives, picker and host variant imports. Search variant names and `__variant`; check diff for harness remnants.

For another round keep harness and repeat step 3 around the preferred direction.
