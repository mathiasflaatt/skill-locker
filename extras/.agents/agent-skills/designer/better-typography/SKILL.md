---
name: better-typography
description: Sets and reviews how text renders, from the type scale and spacing to font features, wrapping, truncation and punctuation.
---

# Typography

Use project styling ([Tailwind equivalents](css-cheat-sheet.md)). Route words to `better-writing`, semantic headings and contrast requirements to `better-accessibility`, contrast measurement to `better-colors`, spatial RTL and access to full truncated text to `better-layout`.

## Measured, not preferred

Flag missing unitless line-height, minimum weight below `18px`, long-form measure, iOS input sizing or tabular changing numbers. Report tracking, pairing and scale ratios only for broken project conventions. Never propose another typeface unless asked.

## Faces and features

Rarely exceed three fonts; marketing allows more than apps. Pair contrasting faces, such as a serif headline over a sans body, rather than two near-identical sans faces. Limit sizes and weights to keep the hierarchy clear. See [choosing fonts](choosing-fonts.md) for Display and Text cuts, formats and fallback stacks.

Below `18px` require weight `400` or heavier. Reserve `100`–`300` for `28px` and above; check against the background even then.

Compare each declared weight and style to loaded `@font-face` files. Browsers can synthesize missing faces and distort the design. Load every used face or choose available weights. Verify fallbacks before disabling only unwanted [synthesis modes](variable-fonts-and-opentype.md#disable-synthesis-narrowly); avoid blanket `font-synthesis: none`.

Prefer properties to [raw tags](variable-fonts-and-opentype.md) for fallback support: `font-weight` over `"wght"`, `font-variant-numeric: tabular-nums` or `slashed-zero` over `"tnum"` or `"zero"`. Keep `font-optical-sizing: auto` unless deliberately decoupling `"opsz"` from size. Reserve raw settings for custom axes (`"GRAD"`) or features without properties (`"ss01"`).

Apply `-webkit-font-smoothing: antialiased` and `-moz-osx-font-smoothing: grayscale` once on the root (Tailwind `antialiased`).

## Scale and spacing

Pair each [scale step](spacing-and-sizing.md#type-scale) with line-height and weight. With a small scale, a role selects all three and rarely needs overrides. Name by role on teams (`text-body-sm`); solo defaults like `text-sm` work with clear usage rules.

Use `rem` to respect browser preferences. Start long-form body at `16px`; justify deviations with a specific constraint, such as a face that runs small, a narrow measure or a dense professional tool. Start menus and inputs at `14px`, captions at `13px`; rarely go below `12px`.

iOS Safari zooms below `16px` input text. Ask which [fix](details-and-accessibility.md#forms-and-editable-text) fits, or offer both in review: enlarge mobile inputs (`text-base sm:text-sm`) or keep `font-size: 16px` with `transform: scale()` for consistent appearance at higher maintenance cost.

[Headings](spacing-and-sizing.md#heading-hierarchy) descend by level, never smaller than body except deliberate overlines. When steps run out, distinguish shared sizes by weight or tracking.

Use unitless line-height: display `1.1`, headings `1.2–1.3`, body `1.5–1.6`. Replace fixed `px` or `rem` values so line-height scales with font size. Require at least `1.4` for [three or more lines](spacing-and-sizing.md#line-height-for-wrapping-text), even in constrained rows. Check `leading-none` and `leading-tight` on descriptions or cards that wrap as the viewport narrows.

Track headings ≥`24px` at `-0.01em` to `-0.02em`, uppercase labels ≤`14px` at `0.05em`, body at `0`. Use `em`, never disable kerning.

## Flow

Cap [long-form lines](wrapping-and-punctuation.md#measure-line-length) at 60–75 characters in any unit. Use `text-align: start` in UI; justify only for specific editorial layouts.

- `text-wrap: balance` for headings and short descriptions, never paragraphs. Chromium ignores it beyond six lines.
- `text-wrap: pretty` for paragraphs to avoid lone last words.
- `overflow-wrap: break-word` for long words, links or IDs; `white-space: nowrap` for indivisible labels and badges.
- `font-variant-numeric: tabular-nums` for timers, counters, prices and numeric columns. Equal digit widths prevent shifts when a value changes. Keep prose proportional.

Provide full-text access when truncating. Use `overflow: hidden` with:

- One line (`truncate`): `text-overflow: ellipsis` and `white-space: nowrap`.
- Multiple (`line-clamp-3`): `display: -webkit-box`, `-webkit-box-orient: vertical`, `-webkit-line-clamp: 3`.

Set [language and direction](wrapping-and-punctuation.md#internationalization) with `lang` for pronunciation, quotes and hyphenation, `dir` on the document and at direction changes. Isolate mixed-direction values with `<bdi>`; never reorder digits manually.

## Details

Store natural case; style with `text-transform`. Render [smart punctuation](wrapping-and-punctuation.md#smart-punctuation): curly quotes, `…`, em dashes, en dashes for ranges and nonbreaking spaces. Keep code quotes straight.

Set [underlines](details-and-accessibility.md#underlines) with `text-underline-position: from-font` and `text-decoration-thickness: from-font` or tune `text-underline-offset` and thickness. Keep ink skipping. Dots suggest extra information. Only color animates reliably; other underline animation needs a separate element and `better-motion`.

When reserved space above and below letters makes text sit low in buttons or badges, [trim the text box](spacing-and-sizing.md#text-trimming-with-text-box) with `text-box: trim-both cap alphabetic` as a progressive enhancement. Use CSS rather than images for [decorative text](details-and-accessibility.md#decorative-text) like drop caps, gradients, outlines and shadows to preserve search and selection.

Keep [selection](details-and-accessibility.md#selection) available and `::selection` legible. Limit `user-select: none` to drag or gesture surfaces where accidental selection interferes, never whole interfaces or merely selectable button labels.

## Reporting

Check declared heading sizes and weights for descending hierarchy within each semantic section. Check line-height, units, measure and truncation with realistic strings. In-browser compare computed values and resize with real content to catch wrapping, lone last words and truncation. Mark each skipped check `Not verified`. Standalone severity and format: [reporting.md](reporting.md).
