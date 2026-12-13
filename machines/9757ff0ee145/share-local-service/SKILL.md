---
name: share-local-service
description: Share running localhost services (Aspire dashboard, dev server, API, preview) via SSH forwarding.
---

1. Check `hostname`. Unless linked for this machine, give the original URL only.
2. Source `~/.config/skill-locker/local.env`; follow `$SKILL_LOCKER_SERVICE_NOTE` if set. Read required ports from current output. Verify each listener with `ss -ltn`.
3. Provide one fenced command to run locally, substituting actual values: `ssh -N -L port:host:port $SKILL_LOCKER_SSH_TARGET`. Repeat `-L` per port. Use `localhost` for `127.0.0.1`, `0.0.0.0` or `*`; otherwise use the specific bind address.
4. Include full printed links unchanged (scheme, path, query). Explain: Ctrl-C closes the tunnel. For local conflicts change only the first port in that `-L` and the matching link port.
