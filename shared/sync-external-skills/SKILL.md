---
name: sync-external-skills
description: Audit external skills in skill-locker against their upstream repos for updates, removals, and new skills, then apply only the changes the user approves.
disable-model-invocation: true
---

# Sync external skills

Keep `skill-locker` current with the latest improvements from external skill authors, while preserving local customizations and requiring explicit user approval before changing, removing, or adding any skill.

`CREDITS.md` in the `skill-locker` repo is the single source of truth for upstream repos, skill paths, and whether a local copy is adapted (`Changed: yes`) or exact (`Changed: no`).

## 1. Pull skill-locker

Load `skill-locker` and pull first so the audit runs against the latest local copies:

```bash
SL="$(readlink -f ~/.agents/skills/skill-locker)/../../bin/skill-locker"
"$SL" pull
```

## 2. Run the audit script

Run `scripts/audit-external-skills.py` from this skill's folder. Pass `--filter <author-or-repo>` (repeatable) when the user scopes the check to specific authors or repos, or omit it to check every repo in `CREDITS.md`:

```bash
python3 ~/.agents/skills/sync-external-skills/scripts/audit-external-skills.py \
  --filter ponytail --filter mattpocock --filter tstack --filter cursor/plugins
```

The script caches blobless clones under `$TMPDIR/skill-locker-upstream/` and prints three lists: differing skills (`U#`), skills removed upstream (`R#`), and uninstalled upstream skills (`N#`).

## 3. Inspect real changes and reasons

Do not rely on commit subjects alone. Inspect the cached clones before reporting:

- **Updates (`U#`):** Diff local files against upstream (`diff -u` or `git -C <cache> log -p`). Separate real upstream improvements since the local copy was taken from local-only customizations (skip items where upstream has no new commits and the only diff is local edits). For adapted skills (`Changed: yes`), note how the upstream change interacts with local rules so nothing custom gets overwritten.
- **Removals (`R#`):** Read the full upstream deletion commit (`git log -1 -p` on the deleted path) and any `CHANGELOG.md` or PR reference. Always report the author's stated reason and recommend removing or keeping locally.
- **New skills (`N#`):** Read each candidate's `SKILL.md`. Highlight genuinely new or useful skills and filter out obvious duplicates of installed skills or repo-specific utilities (mention skipped ones briefly in one line). For each recommended new skill, explain why the author built it and give one concrete example prompt or usage.

## 4. Present findings and wait for approval

Stop and present every finding clearly before editing any skill. Keep stable IDs (`U1…`, `R1…`, `N1…`) so the user can accept or reject items in one reply:

- **Updates:** ID, skill, author, exact vs adapted, what changed upstream, and any local-customization conflict.
- **Removals:** ID, skill, author, upstream reason, and recommendation (remove or keep).
- **New skills:** ID, skill, author, date added, why it exists, and an example prompt/usage.

Ask the user which IDs to accept, merge, remove, or skip. Never modify existing skills before they answer.

## 5. Apply approved changes and push

After the user approves specific items:

- **Exact updates (`Changed: no`):** Copy the updated upstream files into `shared/<skill>/` (deleting files upstream removed, such as orphaned references), keeping `LICENSE*` intact.
- **Adapted updates (`Changed: yes`):** Merge only the approved upstream improvements into the local skill; keep local workflow rules, harness adaptations, and custom scripts intact.
- **Approved removals:** Run `git -C <repo> rm -r shared/<skill>`, remove its row from `CREDITS.md`, and remove any stale references to it.
- **Approved new skills:** Copy into `shared/<skill>/`, copy the repo's `LICENSE` into the skill folder, and add a row to `CREDITS.md`.

Run `"$SL" check` and fix any errors. Then run `"$SL" push "<conventional commit message>"` and confirm `"$SL" status` is clean and level with `origin`.
