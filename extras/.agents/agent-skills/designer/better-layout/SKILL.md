---
name: better-layout
description: Sets grouping, alignment, reading order, responsive structure and room for translated text, so a layout holds up when it is resized, translated or mirrored.
---

# Layout

Use project styling, spacing and density tokens before defaults below. Report demonstrated clipping, overlaps, broken mirrors or misread groups, not deviations alone.

Route targets and focus to `better-accessibility`, radius and shadows to `better-ui`, animation to `better-motion`, measure, text spacing and truncation mechanics to `better-typography`, copy to `better-writing`.

## Group and order

- [Group](grouping-and-alignment.md#group-with-space-not-lines) with space first, backgrounds second, separators only if needed. Between-group gaps ≥2× internal gaps (`8px` inside, `16px` between).
- Distinguish [controls](grouping-and-alignment.md#keep-controls-distinct-from-content) by shape, border, underline or consistent placement like a toolbar.
- Align content to a small set of [shared edges](grouping-and-alignment.md#align-to-shared-edges). Indent one step (`16px`) per nesting level.
- [Lead](grouping-and-alignment.md#order-by-importance) with important content near top and start. In rows, identity precedes metadata and actions. Match DOM order; never reorder via `order`, `row-reverse` or grid placement.
- Give each view one primary action (`better-colors` for emphasis). If there are more than three secondary actions, put them behind a menu. Prefer short views linking deeper.
- [Cue hidden content](spacing-and-adaptivity.md#hint-at-hidden-content) with established signals, `16–32px` previews or disclosure. Expose needed truncated values through expansion, details or keyboard-accessible tooltips.

## Space and mirror

[Separate controls](spacing-and-adaptivity.md#borderless-controls-need-more-clearance) by `12px` if bordered/filled, `24px` between borderless glyphs including padding. Compact spacing requires distinct controls and nonoverlapping targets.

[Bleed media and backgrounds](spacing-and-adaptivity.md#content-bleeds-controls-float), keeping text and controls within margins and safe areas. [Inset full-width buttons](spacing-and-adaptivity.md#inset-buttons-from-the-edges) around `16px` inline on mobile. Edge-to-edge actions must follow platform chrome, respect safe areas and remain distinct from system UI.

[Mirror](grouping-and-alignment.md#logical-properties-for-anything-that-mirrors) via logical properties: `margin-inline-start`, `padding-inline-end`, `inset-inline-start`, `text-align: start` and `float: inline-start`. Pair physical safe-area insets with matching physical sides, never a logical side. Set viewport meta `viewport-fit=cover` or `env(safe-area-inset-*)` resolves to zero. Override physical placement, `translateX` and background positions under `[dir="rtl"]`.

## Resize and translate

[Collapse](spacing-and-adaptivity.md#hold-structure-until-it-breaks) only when content stops fitting. Test supported extremes first. Prefer parent `@container` queries for components; give shrink-to-fit `container-type: inline-size` parents definite widths to prevent collapse.

[Allow growth](spacing-and-adaptivity.md#plan-for-growth-and-clipping), especially short labels. Wrap rows; use `max-width`, `min-height` or `max-height` with `overflow-y: auto`, never fixed text boxes. Test pseudo-localization and German or another long-string locale.

When long text or wide tables escape a track, replace grid `1fr` with `minmax(0, 1fr)` or set `min-width: 0` on the flex child. Use `width: 100%` instead of `100vw`, which includes desktop scrollbars.

Use `100dvh` instead of `100vh` for full-height mobile panes as toolbars change. Keyboards resize only the visual viewport; keep bottom actions in stable chrome. Never let resizing, zoom or scrolling clip critical actions. Keep them in flow or stable chrome. Scroll content beneath sticky headers with `scroll-padding-block-start` matching header height so anchors and focused elements remain visible.

## Reporting

Check logical properties, queries against supported widths and DOM versus visual order. In-browser test every supported width, 320px, 200% zoom and RTL. Mark skipped checks `Not verified`. Standalone severity and format: [reporting.md](reporting.md).
