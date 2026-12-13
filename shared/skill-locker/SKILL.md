---
name: skill-locker
description: Sync, pull or push personal skills. Use for user skill changes (~/.agents, ~/.claude, ~/.copilot), personal AGENTS.md, hooks or Lavish files.
---

User skill links point into the locker. Edit in place. Exclude plugins and project skills.

1. Pull before editing:

   ```bash
   SL="$(readlink -f ~/.agents/skills/skill-locker)/../../bin/skill-locker"
   "$SL" pull
   ```

2. Choose scope; ask if unclear:
   - `shared/<name>/` everywhere. `machines/<host>/<name>/` overrides locally (`hostname -s`). Import local folders with `"$SL" adopt <name>` (add `--machine` for local scope). Rename/delete via `git mv`/`git rm`.
   - `"$SL" track <path>` syncs home files under `extras/`; `"$SL" use <path>` enables them via `machines/<host>/extras`.
   - Agent-only skills: `extras/.agents/agent-skills/<agent>/<skill>/`; reference directly from the agent file.
3. Run `"$SL" push "<conventional commit message>"` to check, commit, rebase, push and relink. Fix check failures; declare external dependencies in `external-skills.txt`.
4. Verify `"$SL" status`: clean, level with origin, no unmanaged skills. Only for deliberately local skills use `"$SL" ignore <name>`.

**Public repo:** exclude secrets, customer data and private identifiers. Keep machine names in `~/.config/skill-locker/local.env` (README). Preserve upstream `LICENSE` files and record copies in `CREDITS.md`.

Pull/push back up blocking folders under `~/.skill-locker-backup/<timestamp>/`.
