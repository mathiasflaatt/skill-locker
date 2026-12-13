---
name: handoff
description: Hand off one thread of this conversation to a fresh agent session. Use when the user says "handoff", "handover", or "give this to another agent".
argument-hint: "Which part of the conversation moves to the new session?"
---

1. Ask if arguments are missing or ambiguous. Summarize one thread in one sentence.
2. Write `/tmp/handoff-<slug>.md`: goal, actionable next step, decisions and reasons, open questions, files, branches, commands, artifacts and suggested skills. Mark retained work out of scope to prevent overlapping edits. Link specs/ADRs/issues/commits/diffs. Redact secrets/personal data. Require no history.
3. Same worktree/CLI (`copilot -i`, `claude`, `codex`), prompt `Read /tmp/handoff-<slug>.md and continue that work.` First match:
   - `ORCA_TERMINAL_HANDLE`: invoke `orca-cli`, run `<orca> terminal create --worktree active --title "<slug>" --command "<agent command>" --json`.
   - `TMUX`: `tmux new-window -c "<worktree root>" -n "<slug>" '<agent command>'`.
   - Otherwise print `cd <worktree root> && <agent command>` for interactive launch; never background.
4. Report path and terminal; drop thread here.
