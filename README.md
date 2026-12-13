# skill-locker

My user skills for coding agents (GitHub Copilot CLI, Claude Code), synced across machines.

Most skills are by other authors (Matt Pocock, Theo Browne, Paul Bakaus and others). See [CREDITS.md](CREDITS.md) for each source and license. Get them from their upstream repos; this repo is my personal copy.

```
shared/<skill>/            skills for every machine
machines/<host>/<skill>/   skills for one machine (host = `hostname -s`)
machines/<host>/extras     extras that this machine uses, one $HOME-relative path per line
extras/<path>              other agent files, stored at their path under $HOME
bin/skill-locker           sync CLI
```

`bin/skill-locker link` makes these symlinks:

```
~/.agents/skills/<skill>  -> <repo>/shared/<skill>  (or machines/<host>/<skill>)
~/.claude/skills/<skill>  -> ~/.agents/skills/<skill>
```

If a skill is in both `shared/` and `machines/<host>/`, that machine uses its own copy. The `skill-locker` skill tells agents to pull before they edit skills and to push after.

## Shared task families

Shared task families can match requests automatically. Call a family directly to select a mode. `/wait-what` is a manual shortcut for `investigate`'s rephrase mode.

| Entry | Modes |
|---|---|
| `planning` | Grill an idea, scope a plan, write a spec, slice tickets, map decisions or run visual walkthroughs. T3 Code shows reports inline. Lavish is only for interactive planning. |
| `investigate` | Explain how, trace why, rephrase the last answer |
| `codebase-design` | Design interfaces, sketch architecture, scan or implement findings |
| `implement` | Test-driven development, current-branch ticket or coordinated integration |
| `verification` | Create journey checks, create formal proofs, maintain proofs |
| `sol-loop` | PR feedback, local report, adversarial review, blast radius, review and fix |
| `pr` | Write or file, refresh a stale PR, post comments with review voice when applicable |
| `handoff` | Transfer or take over work |
| `mathito-mode` | Debug, model the domain, triage, research, coordinate work, monitor a PR or ship with full stop or explicit full send |

Personal `AGENTS.md` applies Ponytail throughout, Unslop to every text output and `prototype` before UI changes. Mathito has separate `triage` and `research` playbooks. PR monitoring alone never authorizes a merge. Designer and machine-specific skills retain their own scope.

## Extras

Extras are agent files that are not skills. A machine uses an extra only when the path is in its `machines/<host>/extras` list. Then `link` makes `~/<path> -> <repo>/extras/<path>`.

| Extra | Purpose |
|---|---|
| `.agents/AGENTS.md` | Personal agent instructions. |
| `.agents/hooks/` | Hook scripts. |
| `.agents/lavish/` | Lavish house style (`paper.css`, `GUIDE.md`, `example.html`). |
| `.copilot/hooks/no-main-merge.json` | Copilot registration for the `no-main-merge` hook. |
| `.copilot/agents/designer.agent.md` | `designer` custom agent (Copilot). |
| `.claude/agents/designer.agent.md` | The same agent for Claude Code (a link in the repo to the Copilot file). |
| `.agents/agent-skills/designer/` | Private skills for `designer`: [hallmark](https://github.com/Nutlope/hallmark) (MIT) and the design skills from [jakubkrehel/skills](https://github.com/jakubkrehel/skills) (MIT). |

### Agent-only skills

A skill that only one custom agent uses goes in `extras/.agents/agent-skills/<agent>/<skill>/`. No agent scans that folder, so the skill stays out of the default skill list. The agent file tells the agent to read the skill's `SKILL.md` by path.

Each agent reads `AGENTS.md` through a per-machine link, so make these links on a new machine:

```bash
ln -s ../.agents/AGENTS.md ~/.claude/CLAUDE.md
ln -s ../.agents/AGENTS.md ~/.copilot/copilot-instructions.md
```

Claude Code registers hooks in `~/.claude/settings.json`, which is not synced. Add the hook entry by hand on each machine, with the absolute path to `~/.agents/hooks/no-main-merge.sh`.

### Local settings

Names of private repos, hosts and users stay out of the repo, in `~/.config/skill-locker/local.env` (not synced):

```bash
# Repos where agents must not merge into the base branch: "owner/repo:branch" pairs.
SKILL_LOCKER_PROTECTED_REPOS="my-org/my-repo:main"
# SSH target that the user's own machine uses to reach this machine.
SKILL_LOCKER_SSH_TARGET="me@my-host"
# PR authors whose reviews use the Linus Torvalds voice (pr/linus-review.md).
SKILL_LOCKER_LINUS_AUTHORS="some-login other-login"
# Most Aspire stacks that agents may run at once on this machine (unset: no cap).
SKILL_LOCKER_ASPIRE_MAX=2
```

The `no-main-merge` hook does nothing when `SKILL_LOCKER_PROTECTED_REPOS` is empty. Machine skills read `SKILL_LOCKER_SSH_TARGET`. `~/.agents/bin/aspire-stacks` prints `SKILL_LOCKER_ASPIRE_MAX` with the live stacks, and `aspire-stacks prune` stops stale ones.

If you remove a path from a machine's `extras` list, `link` removes the link. It does not restore the backup.

## Set up a new machine

1. Make a fine-grained PAT with access to this repo only (Contents: read and write).
2. Clone and store the token for this repo only:

   ```bash
   git clone https://github.com/mathiasflaatt/skill-locker.git ~/skill-locker
   cd ~/skill-locker
   mkdir -p ~/.config/skill-locker && umask 077
   read -rsp 'Token: ' T && echo "https://mathiasflaatt:$T@github.com" > ~/.config/skill-locker/credentials && unset T
   git config credential.https://github.com.helper ""
   git config --add credential.https://github.com.helper "store --file ~/.config/skill-locker/credentials"
   ```

   The empty `helper ""` stops this repo from using a global helper (for example `gh`).
3. Link the skills: `bin/skill-locker pull`. A real folder that blocks a link moves to `~/.skill-locker-backup/<timestamp>/`.
   Then opt in to the [extras](#extras) you want, for example `bin/skill-locker use .agents/lavish`.
4. Optional: put `bin/` on your `PATH`.

## Daily use

| Command | Effect |
|---|---|
| `skill-locker pull` | Pull the latest skills and link them. |
| `skill-locker push "feat: add x skill"` | Commit all changes, rebase, push, link. |
| `skill-locker adopt <name> [--machine]` | Move a local skill folder into the repo. |
| `skill-locker track <path>` | Move a file or folder under `$HOME` into `extras/` and use it on this machine. |
| `skill-locker use <path>` | Use an extra from the repo on this machine. |
| `skill-locker status` | Show repo changes and local skills that the repo does not manage. |
| `skill-locker link` | Make the links again. Removes links to skills that are gone. |

Set `SKILL_LOCKER_MACHINE` to use a different machine name.
