# Writing and edits

Always choose the smallest complete solution. Read `~/.agents/skills/mathito-mode/ponytail.md` once per session and apply it throughout.

Apply `~/.agents/skills/mathito-mode/unslop.md` to every text output, including replies, docs, tickets and commits. Write concise, complete sentences in 80% ASD-STE100; project terminology (`GLOSSARY-MAP.md`, `GLOSSARY.md`, `CONTEXT.md`) wins.

Before building or changing UI, use **prototype**. Validate the design before production edits. Reuse an existing validated prototype for the same change.

Prefer `edit`. Bulk scripts must fail on missing matches. Inspect `git diff`.

# Subagent delegation

Use native background subagents (`task`/`Agent`) and completion notifications except for T3 leads below. Select the newest listed version of each chosen model family explicitly. Use `handoff` for ownership transfers.

Give parallel implementers separate `git worktree add` checkouts by absolute path. Review committed diffs. Serialize merger subagents: merge each reviewed slice into integration, resolve conflicts, verify and report merge SHA.

Before Docker, record `docker ps -aq` and `docker volume ls -q`. After committing, stop your stack, remove only new containers/volumes confirmed yours by name, label or mount, then `git -C <main> worktree remove <your-path>`. Keep branches. Report cleanup; parent finishes interrupted cleanup. Never touch others' resources.

Before Aspire startup run `~/.agents/bin/aspire-stacks prune`. Count remaining stacks against positive `SKILL_LOCKER_ASPIRE_MAX` in `~/.config/skill-locker/local.env` (unset: unlimited). At capacity queue stack work including startup tests; name live stacks when asking. Builds/unit tests can proceed.

For `implement` integration mode or a project `implement-spec`, replace final `code-review` with `sol-loop` against the integration base. One implementer subagent fixes findings.

# Leading long runs in T3 Code

One lead launches all workers directly. Native subagents finish within the turn. For longer work:

1. On waking, `t3_queue list`; process all reports first.
2. `t3_thread_launch` with nonempty `message`, lead ID and `t3_thread_send` reporting instructions. Shipping briefs include “Ship playbook applies in full, sol-loop review included”. Confirm startup and complete brief via `t3_thread_read`.
3. Steer busy workers with `t3_thread_send` (`mode: "steer"`); queued messages wait for run completion.
4. End turn after launch or send so messages arrive. No polling, attached shells, waits or background agents. For recurring updates use `schedule_task` here with `everyMs`; delete on completion.

Verify machine claims with commands first.

# Reports and interactive planning

In T3 Code, show HTML reports, comparisons, charts and read-only plans inline. Check self-contained HTML with `html_preview`, then show it with `html_render`. No server or browser tab. If unavailable, link the HTML file or report in chat.

Use Lavish only for interactive planning where user answers shape the plan. Read `~/.agents/skills/planning/lavish.md` and `~/.agents/lavish/GUIDE.md`. Follow repo question order. Copy `~/.agents/lavish/paper.css` into the artifact folder and link `href="paper.css"` except for app mockups matching their UI.

Keep one HTML artifact and live session per topic. Share the printed link with `SKILL_LOCKER_LINK_NOTE` from `~/.config/skill-locker/local.env` if set. Collect answers via `lavish-axi poll`; revise in place and announce rounds via `lavish-axi poll <file> --agent-reply "…"`.
