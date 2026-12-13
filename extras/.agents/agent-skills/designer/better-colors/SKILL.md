---
name: better-colors
description: Builds and checks color systems by generating palettes, naming semantic tokens, converting between formats and measuring contrast.
---

# Colors

Compute colors rather than estimate. Never report unmeasured contrast. Flag broken role mappings, failing pairs and out-of-gamut steps, not notation, tinted neutrals or gradient interpolation choices. `better-accessibility` decides which pairs must pass and when non-color cues are required. `better-ui` owns surfaces, shadows and icon color.

## Build only what renders

Keep project tokens and [notation](color-formats.md) unless migrating. Default new systems to `oklch()`. Use a color library to build ramps and convert to project notation.

Start with one neutral, one accent and only rendered status ramps. Add another accent hue only for distinctions needed at a glance; otherwise use accent steps. Map every [step](palette-structure.md) (Tailwind `50`–`950` or Radix `1`–`12`) to a role like background, hover, border, fill or text. Omit unused steps.

[Generate](palette-generation.md) with constant perceived hue, not lightness-only HSL shifts. Peak chroma mid-ramp. Match proportions of each hue’s maximum, not absolute chroma or saturation. Tighten `50`–`200` steps to about `0.04`–`0.05` in OKLCH lightness (`L`, `0`–`1`), finer than mid-ramp.

For chroma beyond sRGB, declare an sRGB fallback before the vivid value inside `@media (color-gamut: p3)`.

## Map tokens to roles

[Name primitives](token-naming.md) by hue (`--blue-600`); point semantic tokens at them by role (`--color-text-secondary`), never hue or component. Call brand `accent` to distinguish it from primary text. Components reference only matching semantic tokens, never literals or primitives. Add missing roles rather than borrow a separator for text.

For example, replace `bg-blue-600` in a component with the semantic fill mapped to that primitive. Prefer `--color-accent-solid` over `--color-blue-button`. A theme can then change the mapping without changing components.

Use one theme switch throughout: `prefers-color-scheme` or `.dark`. Instead of reversing light steps for dark, lower accent chroma, widen dark steps and remeasure every pair. Give each appearance separate `prefers-contrast: more` overrides.

## Apply consistently

Give each [color](color-usage.md) one meaning throughout. Treat hues within `15°` in OKLCH as identical. Separate status and accent by at least `15°` or distinguish destructive actions another way. Always supply a label or icon alongside meaningful color.

When fills signal emphasis, fill exactly one primary action per view; color its background, not label. Keep peers neutral. Preserve other established hierarchies and distinct state or category fills.

Default [gradients](color-usage.md) to `in oklab`; try `in oklch` for two hues with a gray midpoint.

## Measure and report

Check [contrast](contrast.md) against actual backing, not page color. Measure white on Tailwind fills: most `500` and several `600` hues fail 4.5:1. Report failing pair, measured ratio and missed threshold. Change colors only on request; adjust lightness rather than hue, then remeasure.

Without a browser, check token values, the gamut of every declared color, both theme blocks and contrast computed from declared token pairs. With a browser, measure rendered pairs in both themes, including opacity, transparent mixes and underlying images.

Watch for `/50`, `rgba()` or `color-mix()` with `transparent`: a declared foreground and page background alone cannot establish contrast on a translucent surface. Measure the composite or use a solid token when redesigning.

Mark each skipped check `Not verified`. For standalone reviews use [reporting.md](reporting.md) for severity and format.
