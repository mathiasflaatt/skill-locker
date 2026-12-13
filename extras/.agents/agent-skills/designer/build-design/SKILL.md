---
name: build-design
description: Builds UI from a Figma file or a design image so it matches the design, using the project's existing tokens and components.
---

# Build design

The design decides, not taste. Only the user can authorize deviations. Even when a domain rule conflicts, build as designed and report the conflict with its owner:

- `better-accessibility`: contrast requirement, focus, semantics. `better-colors`: contrast measurement, palette.
- `better-typography`: type. `better-layout`: spacing and structure. `better-writing`: copy.
- `better-ui`: surfaces and icons. `better-motion`: motion.

For finished reviews use `interface-review`, alternatives `variant`, component stress tests `break`.

## 1. Read the design at its source

For Figma links use Figma MCP. Search available and deferred tools for `figma` before declaring it unavailable. Authentication-only means connected but signed out: ask the user to authenticate. No tools: ask them to connect one. Wait rather than guess. Follow [figma.md](figma.md) for calls and results; read exact values from design context, not screenshots.

For screenshots or exports, ask for a Figma link if available. Otherwise state assumed scale and estimate all measurements as ratios to the capture.

Scope to named frames; treat widths of the same piece as breakpoints. Collect every frame's screenshot, spacing, sizes, radii, colors, type and components before proceeding.

## 2. Map the design onto the project

Read project tokens and component library. Map every value:

- Bound variable/style → token matching name or value.
- Raw value → equal token, otherwise nearest existing token; report rounding.
- Component instance → same project component and shown variant. Without equivalent, use inline markup, report deviation and ask whether a component should exist.
- One-off group → inline markup, not a component.

Never add tokens, variants or arbitrary values to hit numbers. Stop and ask before visible rounding: more than 2px in spacing or size, or a different color step.

Identify data needs and connect existing sources. Where backend support is missing, feed UI via props and report it as unwired.

## 3. Build only what's shown

Implement only specified frames, breakpoints and drawn states (hover, empty, error). Keep existing component defaults for undrawn states; list them as missing. Check the diff and undo unrelated changes, including neighboring copy edits and icon swaps.

## 4. Compare

Screenshot the build at every frame width. Compare side by side with the design, element by element, checking all collected properties. Quantify differences (“12px gap instead of 16px”). Fix every mismatch you caused and repeat until only roundings or open questions remain.

Without a browser, supply local URL and widths to check. Mark comparison unverified; never claim unseen matches.

## 5. Report and stop

| Element | Design | Built | Status |
| --- | --- | --- | --- |
| Card padding | 20px | `p-5` | Matches |
| Title | 15px | `text-sm`, 14px | Rounded to token |
| Badge | Filled pill | Text | Deviates; asked about missing component |

List each applicable item on one line; omit empty groups:

- **Unwired:** props awaiting backend, including sample data.
- **Missing states:** undrawn states.
- **Domain conflicts:** broken rule and owning skill.

Close with running URL and widths compared.
