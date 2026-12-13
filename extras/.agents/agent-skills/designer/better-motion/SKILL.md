---
name: better-motion
description: Decides what should animate and builds it, with exact values for duration, easing, scale and distance and recipes for enters, exits, icon swaps, shared layout animation and drag.
---

# Motion

Animate only when requested or justified below. Removal is a fix. Keep project libraries, tokens, curves and deliberate consistent conventions (even a uniform `0.95` press); flag inconsistent treatments. Otherwise press, icon cross-fade, stagger and spring bounce values are exact. Tune desktop duration, distance and scale defaults by size and travel; full-screen mobile transitions run longer and farther.

`better-accessibility` owns reduced motion, pause controls and single-pointer drag alternatives; `better-ui` owns surfaces, icon weight/color and hover gating; `better-layout` owns endpoint layouts.

## Decide by frequency

[Frequent interactions](transitions.md#high-frequency-motion): keystrokes, row hovers and tab content or icon swaps change instantly or within `150ms` using only `opacity` or `background-color`. Tab indicators may travel. Frequently opened context and command menus animate only on close, unlike occasional settings menus. Reserve expressive motion for first loads, success and empty states. Always leave static state feedback: color, icon or label.

## Choose transitions

Use retargetable CSS [transitions](transitions.md) or library springs for interactive changes, including hover and toggled classes. Reserve keyframes for one-shot sequences. Put hidden opacity in the `from` keyframe with `animation-fill-mode: both`, not base styles.

- Enter small elements/tooltips in `150ms`, menus/dropdowns in `250ms`, modals/drawers/panels in `350ms`–`450ms`. Exit faster (`150ms` for dropdowns).
- Use `ease-out` for enters, exits and state changes; `linear` for continuous loops. Spring physical movement (sheets, morphs, drag settling, slider thumbs), never color or opacity alone. CSS substitute: `cubic-bezier(0.2, 0, 0, 1)` at matching duration.
- Write `{ type: "spring", duration: 0.3, bounce: 0 }`. Always zero bounce. Use `0.3` for small swaps, `0.4` for tab indicators, `0.45` for drawers. Define a [shared spring](transitions.md#one-transition-for-the-surface) once on `MotionConfig`, omitting child `transition`.

## Scale and travel

Tooltips/dropdowns enter from `0.96` or `0.97`. Modals/panels enter from `0.98` or `0.99`, exit toward `0.99`. Set [transform-origin](enter-exit.md#origin-from-the-trigger) toward the trigger via Base UI/Radix variables; anchor corner badges to their corner and centered dialogs centrally.

Show direction with minimal travel: text swaps `4px`, pages `8px`, dropdowns/tooltips and most elements `8px`–`32px`, sheets and side panels up to `70%` of own width or height. Move dropdowns away from triggers, panels from opening side and indicators between tabs.

## Apply recipes

- [Button press](transitions.md#scale-on-press): `0.96`, `150ms`, `ease-out`. Exclude disabled controls (`:not(:disabled):active`, or `enabled:active:` for non-links). Offer an existing variant or `static` opt-out for distractions.
- [Stagger](enter-exit.md) only infrequent hierarchical entrances. Separate semantic chunks (title, description, actions) by `100ms`. Each enters with opacity, `4px` blur and `12px` translateY over `300ms` `ease-out`.
- [Exit](enter-exit.md#exit-animations) shorter and smaller: opacity, `4px` blur, fixed `-12px` translateY over `150ms` `ease-out`. Slide fully out only toward meaningful destinations (closing drawer). Remove instantly if movement adds nothing.
- [Skip initial animation](transitions.md#skip-animation-on-page-load) on state swaps with `initial={false}` on `AnimatePresence`, never around intentional entrances.
- [Infrequent icon swaps](icon-transitions.md) like play/pause: cross-fade scale `0.25` to `1`, opacity `0` to `1`, blur `4px` to `0px` with the `0.3` spring. Without a library keep both mounted and use `300ms` `cubic-bezier(0.2, 0, 0, 1)`.

## Layout and gestures

Give each [shared pair](layout-animation.md) a unique `layoutId` derived from its key; unrelated rows or tab groups must not animate together. Motion bridges different positions and sizes. When the origin stays mounted, Motion cross-fades; wrap the destination in `AnimatePresence` for return. Omit `initial` and `exit` on shared elements. Pass differing values like `borderRadius` through `animate`, not classes.

[Presence modes](layout-animation.md#presence-modes): default `sync` for simultaneous movement in different places, `wait` for exit before entry, `popLayout` for same-place cross-fades. Key swapped children by state; single mounting/unmounting children need none.

[Changing height](layout-animation.md#animated-height): `height: auto` snaps. Measure an inner wrapper with `ResizeObserver`, never attach the measuring ref to the animated outer container. Animate outer height to the measurement. Fix initial height since measurement starts at zero. Skip per-keystroke changes.

For [snapping drag](drag.md), set `dragMomentum={false}`, `dragConstraints` at outermost points and `dragElastic` to `0.05`. On release spring to nearest point; commit halfway. Prefer [gesture props](drag.md#gesture-props) over pointer handlers: `whileTap` includes Enter, `whileHover` ignores touch.

## Guard every recipe

Run movement, blur and entrance/exit scale only under `prefers-reduced-motion: no-preference` or `motion-safe:`. Keep brief press scale. Under reduced motion use [opacity cross-fades](transitions.md#reduced-motion-fallback), not instant removal. Global resets cover CSS only. For `motion.*` and `m.*` use `MotionConfig reducedMotion="user"` or `useReducedMotion()`; Motion filters require explicit hook branching.

On [theme switch](transitions.md#suppress-transitions-on-theme-switch), use `disableTransitionOnChange` or disable all transitions, flush styles and restore after the next frame.

## Performance

[Name changing properties](performance.md), never `all`. Prefer `transform`, `opacity`, `filter` and `clip-path`; measured height is the only layout exception.

Use [will-change](performance.md#use-will-change-sparingly) only for observed first-frame stutter or `1px`–`2px` start/settle shifts (especially iOS Safari). Specify the exact animated property (`scale` versus `transform`); allow only transform properties, `opacity` and `filter`, never `all`.

Under [LazyMotion](performance.md#lazy-motion) use `m` components from `motion/react-m`. Check loaded features: shared layout and drag require `domMax`, not `domAnimation`.

## Check common failures

| Signal | What to check |
| --- | --- |
| `active:scale-95`, `scale-90` or a low `whileTap` scale | Compare other buttons first. Keep a deliberate project press value; otherwise use `0.96`. |
| `animation:` on `:hover` or `.open` | Reverse the interaction before it finishes. A fixed timeline cannot retarget like a transition. |
| Large dialog entering from `0.95` | Start at `0.98` instead. The same scale change displaces more pixels on a larger surface. |
| Popup using `origin-center` | Confirm that it is centered on screen rather than anchored to a trigger. |
| An icon swap on a row | Check whether a hover reveals the action. Frequent hover feedback takes precedence over the contextual icon recipe. |
| `layoutId` on a card and dialog | If the card remains behind the dialog, check the cross-fade and the return to that specific card. |
| `motion.*` or `m.*` with animated blur | A stylesheet reset cannot reach Motion, and `MotionConfig` alone will not suppress the filter. |
| Seed opacity of zero | Disable animation and confirm the content remains visible. |
| `transition-all` or `will-change: all` | Name only the changing properties. Delete `will-change` entirely unless a visible jump warrants it. |

## Verify and report

Inspect every animated state's properties, durations, easing and origin in source. In browser walk each state and reverse mid-flight. [Replay](slow-motion.md) every built or changed animation at one-tenth speed, step through, fix flaws and recheck at full speed. Mark each unavailable check `Not verified`. Use [reporting.md](reporting.md) for standalone severity and format.
