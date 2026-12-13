---
name: better-accessibility
description: Reviews and fixes keyboard and focus behavior, ARIA, accessible names, forms, screen-reader announcements, motion and zoom against WCAG 2.2.
---

# Accessibility

Complete every flow keyboard-only, then with a screen reader checking each control's name, role and state. Fix in project styles. Prefer platform defaults and less ARIA.

Findings require a numbered WCAG 2.2 A/AA criterion, concrete blocked assistive-technology task or [reporting.md](reporting.md) escalation trigger. Otherwise recommend, never `HIGH`: AAA, APG conventions, one `<h1>` without skipped levels, submit validation and larger targets.

## Structure and names

Use descriptive heading outlines and one visible primary `<main>`. Before repeated chrome, make “Skip to content” first focusable.

Use `<button>` for actions and `<a href>` for navigation supporting Cmd/Ctrl/middle-click, never clickable divs/spans. Start accessible names with visible labels; describe icon buttons via `aria-label`. Hide decorations via `aria-hidden="true"`, never focusable elements or ancestors.

Use native `disabled` for unavailable controls; explain beside them, not by tooltip. If focus must remain, style `aria-disabled="true"` and block pointer, keyboard and form behavior in code. See [semantics-and-aria.md](semantics-and-aria.md).

## Keyboard and focus

Provide keyboard equivalents for every pointer path. Implement APG keys: Escape closes overlays, Tab between widgets, arrows within composites, Enter/Space activate buttons. Fix DOM order; only `tabindex="0"` for natural order, `-1` for programmatic focus. Rove `0` among otherwise `-1` items; use `aria-activedescendant` when focus stays in input.

Prefer browser `:focus-visible`. Never remove outlines without verified replacements. Custom rings need explicit token/color (check `currentColor` too), 3:1 against every adjacent color crossed (1.4.11). AAA 2.4.13 targets `2px` solid perimeter with 3:1 contrast change. Preserve forced system colors. Prevent full sticky obstruction (2.4.11): `better-layout` pads scrollers by chrome height.

Trap modal focus via `<dialog>.showModal()` or custom `role="dialog"` with `aria-modal="true"` and background `inert`. Focus inside, restore trigger on close. Client navigation updates `document.title` and focuses new `<h1>` or `<main>`. See [focus-and-keyboard.md](focus-and-keyboard.md).

## Targets and forms

2.5.8 AA: 24×24 CSS pixels or [exceptions](hit-areas.md). Aim for 44×44px touch, 40×40px desktop where density permits. Extend via nonoverlapping pseudo-elements; decorative layers need `pointer-events: none`. Provide single-pointer drag alternatives (2.5.7).

Bind `<label for>` or wrap inputs; no placeholder substitutes or checkbox-label dead zones. Set descriptive `name`, appropriate `type` and `inputmode`, valid `autocomplete` for user details. Allow paste.

Keep submit enabled and validate on submit except destructive confirmations stating one explicit prerequisite. Set `aria-invalid="true"`, associate inline errors via `aria-describedby`, focus first invalid field. See [forms.md](forms.md) for pending requests.

## Announcements

For untied updates use polite `role="status"` (toasts, counts); mount stable empty regions before repeated updates. Reserve `role="alert"` for urgent untied errors; test dynamic alerts on target readers. Images: decorative `alt=""`, informative meaning, functional action. See [screen-readers.md](screen-readers.md).

## Color

Pair status colors with icons, text or underlines (1.4.1). AA thresholds excluding inactive controls and logos:

- 1.4.3 text 4.5:1; 3:1 from `24px` or `18.67px` bold.
- 1.4.11 UI boundaries, states and meaningful graphics 3:1.

Use `better-colors` to measure rendered pairs. Report failing pair and criterion; change colors only if asked.

## Motion and zoom

Gate movement, scale and blur with `@media (prefers-reduced-motion: no-preference)` except brief press scale and loading spinners. Allow fades and instant changes. Under reduced motion cross-fade slides/scales and stop autoplay and parallax.

2.2.2: visible pause for moving/blinking/scrolling content exceeding 5 seconds; auto-updates always need pause or frequency control. Keep action/error toasts until dismissed.

Support 200% text resize (1.4.4), `320px` reflow without horizontal scrolling (1.4.10) and `min-height` over fixed heights. Remove `maximum-scale=1` and `user-scalable=no`. See [motion-and-zoom.md](motion-and-zoom.md).

Route sizing, language metadata and iOS input zoom (`16px`) to `better-typography`; reflow, target spacing and spatial RTL to `better-layout`; label/error/alt wording to `better-writing`; animation recipes to `better-motion`; hover styling and scroll containment to `better-ui`.

## Check common failures

- If `aria-hidden` hides an interactive descendant, remove it or make the subtree inert.
- A custom `role="button"` or `role="tab"` without keyboard handling needs a native replacement or the full APG key map.
- For drag libraries or `onDragStart`, verify that buttons or a menu can move or reorder the same item without dragging.
- A success toast must not interrupt speech with `aria-live="assertive"`. Update an existing polite region instead.
- Distinguish ordinary `disabled={!isValid}` from deliberate confirmation gates such as typing the object's name. Explain that single requirement in the label.

## Verify

Inspect names, non-native keyboard handlers, focus styles, motion guards and label bindings. In browser verify tab order, visible focus at every stop, computed accessibility-tree names and roles; run automated audit. Mark each unavailable check `Not verified`. Use [reporting.md](reporting.md) for standalone severity and format.
