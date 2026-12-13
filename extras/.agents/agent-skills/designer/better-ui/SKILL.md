---
name: better-ui
description: Polishes surfaces and icons with exact values for border radius, optical alignment, shadows and icon states.
---

# UI polish

Fix interactions before optional polish. Keep project components, tokens and density. Report inconsistent details, not deliberate conventions like shadowless surfaces. Values are exact except optical adjustments and the padding cutoff: judge those by eye.

Route text rendering, wrapping, spacing and numbers to `better-typography`; targets, keyboard, ARIA, focus and reduced-motion requirements to `better-accessibility`; grouping, spacing, breakpoints and spatial RTL to `better-layout`; tokens and contrast measurement to `better-colors`; all animation including icon swaps to `better-motion`.

## Surfaces

- [Concentric corners](surfaces.md): for visible, even insets, outer radius equals inner radius plus padding plus border width. Above `24px` padding or with intentional asymmetry, keep independent radius tokens.
- [Optical alignment](surfaces.md#optical-alignment): if centering looks wrong, reduce icon-side button padding by `2px`, shift play triangles toward their point or correct asymmetric glyphs in SVG.
- [Elevation](surfaces.md#shadow-recipes): replace depth-only borders with layered translucent shadows. Keep structural borders on separators, table cells, selection and inputs (3:1 non-text contrast). Add `border: 1px solid transparent` beneath shadow rings; forced colors remove shadows.
- [Content images](surfaces.md#image-outlines): inset a `1px` outline by `1px`. Use pure black `oklch(0 0 0 / 0.1)` in light mode, white `oklch(1 0 0 / 0.1)` in dark. Avoid tinted fringes. Skip transparent artwork.

## States and icons

Gate hover-only styles with `@media (hover: hover)` to prevent sticky touch states. A latched `:hover` after a tap can look like selection. Tailwind 4 wraps `hover:` automatically; in Tailwind 3 or plain CSS, add the query yourself. Only suppress tap flash (`-webkit-tap-highlight-color: transparent`) with custom pressed feedback.

Set `overscroll-behavior: contain` on scrollable dialogs, drawers, menus and side panels to prevent page scrolling beneath them.

Use one [icon library](icons.md) per surface. Match rendered stroke to adjacent text weight: `1.5px` at 400 through `2.5px` at 700. Reuse one `currentColor` SVG; style hover, selected and disabled via CSS color and opacity. Default to outline, fill when active. In [RTL](icons.md#icons-in-rtl), mirror only reading-direction meanings.

## Reporting

Inspect every defined state in code, including hover, pressed, selected, loading and empty. With a browser, exercise each in both themes. Mark each skipped check `Not verified`. For standalone reviews use [reporting.md](reporting.md) for severity and format.
