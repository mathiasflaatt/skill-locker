---
name: explaining-visually
description: Use when about to present a plan, design proposal or implementation approach, or when asked to explain, walk through or review how something works - architecture, a flow, a subsystem, code as built - even when nothing visual was asked for. Also when the user wants it skimmable rather than a wall of text, or wants to comment on parts and send that back to the agent - "explain this", "walk me through", "make a plan", "show me the plan".
---

## Ask first

Unless requested explicitly, answer directly if about ten lines suffice. Otherwise first reply only, in conversation language: “Do you want this as a visual explainer you can comment on in the browser?” If declined, answer in chat; never re-ask on that topic.

`SERVE` means `node ~/.claude/skills/explaining-visually/scripts/serve.mjs`, run from repo root for code links. **First** handle unanswered comments on your topic from `SERVE --pending`. Exit 2 here or watching means missing folder/page: pass `--dir` (worktrees have distinct names).

## Write for this reader

Write only `~/.claude/explainers/<repo-dir-name>/<YYYY-MM-DD>-<topic>.body.html` (`misc` outside repos; slug excludes `.body.html`), never publish as Artifact. `scripts/shell.html` supplies layout, TOC, theme, side sheet and comments. No `<html>`, `<style>` or scripts outside live figures. Localize prose, preserve identifiers.

Start `<h1 data-mode="…">` (short localized label; proposals **always** `plan` for approval), one-sentence `<p class="lede">`, optionally `<ul class="tldr">` with 3–4 labelled points.

In plans put user-only decisions affecting the plan immediately after lede:

```html
<div class="q" id="q-mobile"><b>Include mobile?</b><small>Impact</small>
<ol><li class="rec">Yes<small>Cost</small></li><li>No<small>Consequence</small></li></ol></div>
```

Omit `<ol>` for open questions. Recommend at most one option; assume recommendations. Questions appear sequentially with free text; plan stays draft until answered. Preserve answered `.q` unchanged for log; follow-ups get new IDs.

Order `<section id="…">` by reader needs; one claim per `<h2>`, one heading per section. Limit prose/callouts to ~60 words each section excluding labels/tables/captions. Put depth in Info immediately. Announce and split beyond ~8 sections.

- Plans: why, changes vs today, one commit per step, open issues, code locations.
- Otherwise: draw the whole first, then parts, pitfalls and code locations.

## Markup

Consult `example.body.html` for plans and `showcase.body.html` for unfamiliar techniques; borrow techniques, not templates.

- `<div class="box"><b>Name</b><small>≤8 words</small><code>identifier · file:line</code></div>`. Code tab links use shortest unique path suffix in `<code>`: `file`, `file:line`, `file:a-b`.
- Pipeline: `div.flow` alternating boxes and `div.arrow` labels; omit arrows for grid. Vertical `.flow.v` accepts grouped `div.col` with `h4` and nested `.flow`. Compare via `div.cols` containing `.col` with `h4`.
- `ol.steps > li.step` with `b` and `small`. Use `new|changed|removed` for actual differences on steps/boxes/nodes, `focus` for subject; legend automatic.
- `div.callout` plus `trap|decision|question` and `b` label. `table.files` widens for comparisons.
- `data-check="name"` requires commentable self/ancestor; label nearest with `<b>` for CHECK.

## Draw

Match shape to subject: sequences, states, containment, wireframes, annotated values, proportional bars. Invent where needed.

Inline `<figure><svg viewBox="0 0 760 …" aria-label="…">` without fixed width; up to 1100 wide, scales down. Prefix IDs per figure. Shell: `node`, `edge`, `edge arrow`, `edge dashed`, `lane`, `text.label` (~6.6px/character), `muted`. Wrap comment targets in `<g data-c="Name">`; reserve 8px top-left for Info.

Use `style="fill:var(--flame-200)"`: `--flame-*`, `--truffle-*`, `--blue-fantastic-*` steps 100–400 under `--fg`, 600–900 for lines. Light blues disappear in dark theme. Where colors encode states, distinguish categories by shape/pattern/label.

Reserve live figures for interaction/time (canvas, SVG or Three.js):

```html
<figure class="live" data-c="Model">
<script type="module">
import * as THREE from 'three';
import { OrbitControls } from 'three/addons/controls/OrbitControls.js';
export default (stage, {palette, reducedMotion}) => {
  // Size from stage.clientWidth/clientHeight (16:9)
  return () => { /* stop loops, observers, listeners; dispose renderer */ };
};
</script><figcaption>What to try</figcaption></figure>
```

No top-level effects. Edits/theme/motion changes remount; clean up completely. Start still under `reducedMotion`. Stage owns clicks; comment via caption/button. Palette: `fg bg card muted line accent new changed removed`, stepped `flame truffle blueFantastic`, `dark`.

## Serve and listen

1. Check delivery first. Cloud sessions cannot serve; say so. For phone or remote readers ask once per session how they reach this machine. Choose `--remote tailnet` (Tailscale), `--remote lan` (same Wi-Fi) or `--remote tunnel` (own tunnel to printed port). If disconnected point to kit `docs/explaining-visually-remote.md`.
2. Bash `SERVE <slug>` with chosen flags and `run_in_background: true` reuses the repo server and opens the page unless already open. Share `http://127.0.0.1:<port>/<slug>/` locally. For another device give the printed `remote:` URL privately; its token is a password (403 without it).
3. Use `Monitor` with `SERVE <slug> --watch`, `timeout_ms: 1800000`, description `comments on <slug>`. Name only your pages to avoid consuming another session's comments. Re-arm immediately on expiry unless two consecutive windows were silent. Then announce in one line listening stopped; clicking the status pill shows how to resume. On “Pick up the comments on <slug> and listen again” restart at `--pending`.
4. Handle `[slug] EVENT <id>` individually. After successful Edit, separately run `SERVE --reply <id> "<change or answer>"` exactly once per comment; it highlights everything changed since previous reply. Exceptions below.
5. When user finishes, TaskStop watcher and only servers you started. Share standalone via `SERVE <slug> --export out.html`.

## Events

Monitor events identify the source line and element. Whole-page comments use `GENERAL` instead of `L<line>`.

```text
[slug] COMMENT <id> L<line> [<section> › <element>] "<quote>" :: <text>
[slug] EXPAND <id> L<line> [<section> › <element>] :: <question or "(no question)">
[slug] ANSWER <id> L<line> [#<qid>] "<question>" :: <choice> — <free text>
[slug] CHECK <id> L<line> [<section> › <row>] "<row>" :: tested | unchecked
[slug] APPROVE <id> :: …
```

- **COMMENT**: read around `L<line>`; Edit only target and necessary consequences, never rewrite body. `↩` continues earlier reply. Answer questions without editing unless unclear. For structure/mode changes propose and await follow-up. For `GENERAL` or multi-element comments first reply specifying changes and exclusions, then implement exactly.
- **ANSWER**: latest per `qid` wins; revise and reply like COMMENT.
- **CHECK**: tested/unchecked; never tick or edit. Reply only to substantive messages.
- **EXPAND**: add or extend the element's existing Info tab content. Use next sibling `<aside class="more">` even inside flows/lists. For SVG parts, rows or live figures place after figure/table with `data-for` matching `data-c`; the browser moves asides inserted between rows. The `i` badge opens the side sheet. Start with a visual, then ≤80 words answering any question. For plans explain reasoning, alternatives and their costs, with a short example where useful, never implementation. Reply `Added to Info for <element>`.
- **APPROVE**: only displayed plan approved; later body edits void approval. Save Markdown if repo tracks plans (e.g. `docs/superpowers/plans/`). Reply `Approved — next: <step>` and start it. Respect user commit/push rules.

## Maintenance

After shell/server changes run `npm --prefix ~/.claude/skills/explaining-visually/scripts test` (`install` once first); require `all passed`. `scripts/test/` areas: e.g. `test -- margin`. Restart for server changes. Disable page updates check via `--no-update-check` or `EXPLAINER_NO_UPDATE_CHECK=1`. Release: bump `scripts/package.json` version, merge, tag merge commit `explaining-visually-v<version>`, push tag.
