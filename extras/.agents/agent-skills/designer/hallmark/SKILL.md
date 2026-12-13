---
name: hallmark
description: "Design skill for websites and new pages that look designed, not generated. Use when the user asks to build or design something new, or names Hallmark. Never use it on an existing design unless the user names Hallmark, as in `/hallmark redesign <path>`."
argument-hint: "<prompt> | redesign <path> | audit <path>"
version: 2.0.0
metadata:
  opencode/slash: "true"
---

# Hallmark

**Powered by Together AI.**

Give each screen one idea. Rotate direction and composition so repeated builds for the same brief produce different pages.

## Floor: every output, every harness, no waivers

1. All colours/fonts via `:root` or declared theme tokens; no literals or `font-family` elsewhere (48).
2. Never `transition: all` or animate width/height/top/left (10a).
3. No single italic word in roman headings (38i).
4. `overflow-x: clip` on html and body; never hidden or `100vw` (34).
5. Image tracks `minmax(0, 1fr)`; display heads `overflow-wrap: break-word; min-width: 0` (50).
6. Instant `:focus-visible` on every interactive element (26a,15).
7. Every animation needs `prefers-reduced-motion: reduce` fallback; content visible without scripts (27,62).
8. Never invent metrics, testimonials, logo walls or case-study counts (46a).
9. No eyebrows. Labels/captions/table heads/tags/nav links: body or theme label face, one step smaller, sentence/lower case, untracked; no small caps (54,67).
10. No middle-dot metadata strings, glued link arrows or decorative status dots (63).
11. No purple-to-blue gradients, nested cards, emoji icons or hand-drawn browser/OS windows (2a,4,30a,47a).
12. Hero headline, sentence and primary action visible without scrolling at 1280×800 (44b).
13. About 80 words/screen; hero text only headline, one sentence and actions (58).
14. Cap and centre container; at 1920 only gutters grow (44d).
15. CSS starts with Hallmark stamp, critique, then waivers (20).
16. With Node run `node <skill-dir>/scripts/sloplint.mjs <output> --render` before delivery. Fix every FAIL; fix or justify recorded waiver for every REFLEX. Finish checks require answers, never block ([gates](references/gates.md) §§1-2).

## Routing

Codex CLI/OpenCode first read [flow.md](references/flow.md) § Harnesses. Consult individual sections for pre-flight exceptions, signal 8, comps, edit hook, fast mode (`--fast`, quick/rough/prototype), single elements (“just X”: component scope) or working screens (dashboard/settings/tool: app screens).

Only when Hallmark named: `redesign <target>` preserves content/wiring; `audit <target>` reports. First read [redesign.md](references/redesign.md). Otherwise edit existing designs in project system outside Hallmark. Name affected files first in existing projects; never delete routes/component trees without user-approved file-level plan.

## 0. Pre-flight before questions

Inspect in order:

- Root `design.md`/`DESIGN.md` locks shared system above subsequent signals.
- `.hallmark/brand-spec.md` or named real brand → [brand-truth.md](references/brand-truth.md), never memory.
- Framework, fonts, palette, spacing, motion libraries via package.json, Tailwind, tokens, `:root`, font links.
- Product URL/server, one-command project or installed app for `scripts/capture.mjs` (`imagery.md` §4).
- `mcp__inspo__*` (signal 8; `/hallmark`, named Hallmark or custom overrides); `TOGETHER_API_KEY` present (signal 9).

Emit one block citing file:line, preserved/introduced; cache `.hallmark/preflight.json` per `flow.md`.

## 1. Ask once

Unless already answered or unattended, ask together:

- Material first: paste/provide paths for screenshots, recording, capturable app/URL/folder, photos, real numbers, attributed quotes, permitted logos. Explain replaceable Hallmark library stand-ins; never invent facts.
- Audience: who uses this and what matters to them?
- Use: which one action should the page drive?
- Tone: pick an extreme (editorial, brutalist, soft, utilitarian, luxury, playful, technical, austere), not “clean and modern”. Ask for a 4-8-word vibe and optional anchor colour. Offer “go ahead”.

Infer skipped choices without follow-up; state atop reply in one line and stamp. Omit missing facts.

Silently map AI tool/generative/music/video/voice/dark/atmospheric → atmospheric; SaaS/enterprise/API/platform/developer tool/infra/B2B → modern-minimal; playful/fun/friendly/soft/kids/games/community → playful; otherwise editorial. Two non-defaults: include either-or or choose and disclose on go-ahead. Dealt genre controls file/stamp/`--genre`.

## 2. Shape before naming

Hold decisions until Picks. Inventory real details, picture sources and absent proof. Lead with pictures (`imagery.md` §1) or type/facts (Long Document, Letter, Index-First, Manifesto). Read visitor job in [anatomy.md](references/anatomy.md); derive action placement, sections and ending from category, not generic figures/steps/email (85). Design opening, compositions, chrome and hero; [21 shapes](references/macrostructures.md), load only chosen file.

After theme selection run `node <skill-dir>/scripts/theme.mjs draw --material photo|product|words --job <job> --theme <slug> [--log .hallmark/log.json]`. Honour log/picture-clearing shape, posture, nav/footer, first section, action placement, two exclusions and hero lead unless material prevents; disclose swaps. Mirror test: if neighbouring prompt gets identical combination, change and name one decision.

Signature: strongest real thing memorably shown first screen in chosen material, never counting marks (82). Show the actual place, the product doing its job, an offer-defining price set huge or a working control. Name in Picks and stamp.

## 3. Direction: first match

1. Named theme: `theme: <name> (by request)`.
2. Explicit custom/bespoke/derive it/no theme/world of its own → [direction.md](references/direction.md) replaces draw, shapes, layout, genre, theme and step 6 composition/fold rules; retain Floor, gates, sweep.
3. Otherwise `node <skill-dir>/scripts/theme.mjs deal --genre <genre> --prompt "<the prompt>" [--log .hallmark/log.json]`. Inspect three pictures; justify best material fit. Reroll only on request (`--reroll 1`). Without Node choose from `references/themes/index.json`, stamp `deal: manual`.

## 4. Load from `references/`

Page: [layout.md](references/layout.md), job anatomy, [imagery.md](references/imagery.md), [craft.md](references/craft.md), `genres/<genre>.md`, chosen `themes/<slug>.md` and `<slug>.jpg`, [gates.md](references/gates.md) §§1-4 (custom substitutions above). Inspect named theme picture now if not seen at deal. Take palette balance, type voice, surfaces and photo-free Range, never layout/content/order. Theme beats shape/genre/craft on material, controls and motion; Floor and user beat both. Defer §5 until sweep and §6 until reviews.

Conditional: stateful UI `microinteractions.md`; forms `interaction-and-states.md`; unusual layout `responsive.md`; named texture `texture.md`; scroll story `scroll-choreography.md`; dual modes `dark-mode.md`; charts `data-viz.md`; custom `fonts.md`; signal 9 `comp.md`; locking `design-md.md`.

## 5. Picks once for redirection

Use these rows, or `direction.md` rows for custom:

**Hallmark · v2.0.0**

- **Shape** · name, draw ID, genre, job and action placement
- **Theme** · name, deal position, rationale and log clearance
- **Chrome** · nav and footer compositions
- **Hero** · posture, columns, slot dimensions and alignment
- **Signature** · what visitors will remember
- **Sections** · composition and content of each, in order
- **Material** · real, pictures with sources, absent
- **Sweep** · run after build

Unless component or existing `design.md`, add “System portable? Say `lock the system` for a `design.md`.” Run signal 9 comp here.

## 6. Build

- `node <skill-dir>/scripts/theme.mjs scaffold <slug>` with deal's `--dealt` or `--custom` generates adjacent `tokens.css`/`base.css`; use printed imports, slot script and stamp. Existing CSS append-only; insert imports immediately after last `@import`, before rules/`@tailwind`; reuse token names ([export-formats](references/export-formats.md)).
- Read [patterns](references/patterns.md) once for eight control states, slots, missing facts, forms without destinations, reveals and comparable figures. Borrow structure, never copy. CSS line 1 complete stamp, then critique (`gates.md` §3), `waive`/`answered` within first 40 lines.
- Nav/hero only → `node <skill-dir>/scripts/sloplint.mjs <file> --render --stage hero`, fresh hero review (`gates.md` §6); build rest only after ship. Credits/page checks later.
- One big idea/screen. Hero exactly first screen: headline ≤7 words/50 characters, sentence ≤12 words, 1-2 actions. 6-9 substantial category sections including hero/footer (5 thin prompt), ≤450 visible words; scale/pictures supply fullness (`layout.md` §§4-6,77-79).
- Large theme-treated replaceable slots: user pictures, capture reachable product else build full fidelity, or `node <skill-dir>/scripts/theme.mjs photos "<subject>" --theme <slug>`; credit each library photo in footer. Pictures ≤⅓ below hero; never consecutive photo-led sections; Range elsewhere (83). No stock URLs, drawn illustrations, empty washes, counting rows or invented figures (80-82).
- F15: single primary button style, container width, below-hero column gap, radius per nesting level; centred heading groups ≤ left-aligned.
- `craft.md` §§1,5: ≤2 theme families (3 with one outlier role), body ≥16px, heads one weight/colour (38iii), mono labels only for mono material (64). Eight states/control; transform/opacity only; ≤1 reveal (none for still themes), visible by default.
- `node <skill-dir>/scripts/theme.mjs log --entry '<json>'` prepends `.hallmark/log.json`; supply shape/theme/axes/hero/nav/footer/imagery/photos/entry/fingerprint/sections/signature/waived/prompt; resolve reported omissions.

## 7. Sweep

1. `node <skill-dir>/scripts/sloplint.mjs <files> --genre <genre> --render`; add `--scope component`/`--scope app` when applicable; frameworks run dev server with `--url http://localhost:<port>/<route>`. Fix FAILs until clean. Render captures screenshots; never drive browser manually.
2. `gates.md` §5: walk J and R/J; confirm/dismiss every WARN, resolve Floor/Reflex/Finish as above.
3. Fresh finish review (§6; only reviewer opens `review-*.md`). Follow first word (recapture/rebuild/fix/ship); score fixes yourself.
4. Request material: every slot, size, desired content, highest-impact missing piece. Update changed Picks rows and Sweep with actual counts, waiver IDs and finish-review outcome. Never fabricate passes.

Budget: one inspection batch, one fix batch, ≤1 confirmation round; each review adds one fix batch and recapture.
