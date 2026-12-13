---
name: browser-artifacts
description: Deliver standalone browser files or folders (HTML reports, prototypes, exports) via scp.
---

1. Check `hostname`. Unless linked for this machine, leave artifacts in place and omit scp. Otherwise source `~/.config/skill-locker/local.env`.
2. Export separately from project sources. Bundle local assets with relative links. Explain server or external dependencies instead of claiming standalone readiness.
3. If the deliverable is already under `$SKILL_LOCKER_ARTIFACT_DIR`, verify it in place. Otherwise move only the deliverable without overwriting to an unused descriptive name (`[A-Za-z0-9._-]+`) directly under that directory. Verify destination exists and original is gone.
4. Verify contents, assets and SSH-user read/traversal access. Report failures; keep sensitive content private.
5. Give final path, `$SKILL_LOCKER_ARTIFACT_NOTE` if set, and a fenced local download command with actual values: `scp $SKILL_LOCKER_SSH_TARGET:<absolute-path> ./<name>` (add `-r` for folders). Run only on request with local access.
