# Reporting

When reporting information to me, be extremely concise and sacrifice grammar for the sake of concision.

# Prose output

Write prose output (reports, tickets, commit messages, PR descriptions, docs) in 80% ASD-STE100. Domain terms from GLOSSARY-MAP.md, GLOSSARY.md, or CONTEXT.md win over the STE word list.

# File edits

Prefer `edit`. Script (`sed`/python) OK for many-place/many-file changes; fail on no match, check `git diff`.

# Subagent delegation

- Delegate with native inline subagents (Copilot `task`, Claude Code `Agent`); run them in background mode and act on the completion notification. In T3 Code, a lead that coordinates work across turns follows "Leading long runs in T3 Code" below instead.
- Give each parallel implementer its own `git worktree add` checkout and pass it the absolute path. Reviewers read the committed diff.
- An agent that implements in its own worktree cleans up when it is done, so the disk does not fill. Before it starts Docker (Aspire, compose, Testcontainers), it records `docker ps -aq` and `docker volume ls -q`. When its work is committed, it stops its stack (`aspire stop`, `docker compose down -v`), removes the containers and volumes it made (`docker rm -f`, `docker volume rm`; other agents can start Docker at the same time, so a new item must also match its run by name, label or mount path), and removes its worktree with `git -C <main checkout> worktree remove <path>` (the branch keeps the commits). It does not touch containers, volumes or worktrees it did not make. It reports what it removed. If the agent stops before cleanup, the parent does the cleanup.
- Integrate each reviewed slice through a merger subagent: it merges into the integration branch, resolves conflicts, runs the verify gate, and reports the merge commit. Run one merger at a time.
- For a full ownership handoff, use the `handoff` skill.
- Set `model` on every subagent spawn to the newest version of the chosen model family in the tool's model list (for example `gpt-6-luna`, not `gpt-5.6-luna`). The harness default for `explore` is an older version, so an omitted `model` does not give the newest version.
- When `SKILL_LOCKER_ASPIRE_MAX` in `~/.config/skill-locker/local.env` is a positive integer, at most that many agents may run the Aspire stack (`aspire start`, Docker/startup tests) at once. Queue further Aspire-running slices. Agents doing only build/unit tests may run alongside. When the variable is unset, do not add a cap. Before you start a stack, run `~/.agents/bin/aspire-stacks prune`: it stops stacks whose checkout is removed or whose branch is deleted on origin, and prints the stacks still live with branch and age. Count those against the cap; at the cap, name them when you ask the user.

# Leading long runs in T3 Code

A lead that coordinates workers across turns (implement-spec, a swarm, fix rounds) is _event-driven_: it acts on a message, then ends its turn. T3 delivers queued messages, from workers and from the user, only between runs. A run that stays open never sees them, and a user steer that breaks into it cancels the native subagents running inside it.

- One lead owns the whole run and launches every worker itself. No separate orchestrator layer.
- Start each worker that outlives the current turn as a top-level thread: `t3_thread_launch` with `message` set (no `message` makes an idle thread), the lead's thread id in the brief, and the order to report with `t3_thread_send`. A brief that ships says `Ship playbook applies in full, sol-loop review included`. Use native subagents only for work the lead waits for in the same turn.
- After you launch or send, end the turn. Anything that holds the run open blocks the queue: an attached shell, `sleep`, a wait or poll loop, `t3_thread_wait`, running background subagents.
- Recurring status: `schedule_task` on this thread, `everyMs`. Delete it when the run ends.
- On every wake, `t3_queue list` first and handle each queued report before new work.
- After each launch, `t3_thread_read` the new thread: confirm a run started and every brief section has content.
- To change a busy worker's current work, `t3_thread_send` with `mode: "steer"`. `queue` waits until its run ends.
- Before you state a fact about a machine (ssh, docker, disk, load), run a command that shows it.

# Non-interactive HTML reports in T3 Code

In T3 Code, show non-interactive HTML reports, comparisons and charts inline: check self-contained HTML with `html_preview`, then show it with `html_render` (no server or browser tab; if unavailable, link the HTML file or report in chat). Interactive planning, grilling, wayfinding, brainstorming, design and scope decisions still use Lavish below.

# Feedback loops use Lavish

When a session collects user feedback (planning, grilling, wayfinding, brainstorming, design or scope decisions), load the `lavish` skill and run the loop in Lavish. Show the plan, questions and options as a Lavish artifact, give the session link, and collect answers with `lavish-axi poll`. Keep one artifact file per topic for the whole loop (for example `.lavish/<topic>.html`): each new round or revision edits that same file, Lavish live-reloads it in the open session, and you announce the round with `lavish-axi poll <file> --agent-reply "…"`. Same file, same link. Start a new file only for a new topic. Repo skills still decide what to ask and in what order; Lavish is the surface. The printed session link opens on the user's machine as it is. When `SKILL_LOCKER_LINK_NOTE` is set in `~/.config/skill-locker/local.env`, include that note with the link.

Style every Lavish artifact with the user's house style, `~/.agents/lavish/paper.css` (light paper, serif, dark-red accent). This is the user's named look, so it replaces the Lavish CDN fallback; only an artifact that mocks an app's own UI uses that app's design system. Copy `paper.css` into the artifact's folder and link it as `href="paper.css"`. Before writing a page, read `~/.agents/lavish/GUIDE.md`: visual first, little prose, page structure by mode (plan, as-built, grill round), and the block reference; `example.html` beside it is a working sample.

# implement-spec uses sol-loop

When you run the `implement-spec` skill (repo or personal copy), replace its final review step: on the integration branch, load the `sol-loop` skill instead of `code-review`, and run it against the integration branch base. Fix the findings in a single implementer subagent, as the skill says. All other steps stay as the skill says.
