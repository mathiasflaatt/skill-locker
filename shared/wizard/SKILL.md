---
name: wizard
description: Generate an interactive bash wizard that walks a human through steps only they can perform. Use when provisioning infrastructure, setting up credentials or CI secrets, walking an unfamiliar third-party dashboard, or running a one-off migration or cutover. Don't invoke this for steps the agent can perform itself.
---

## Confirm scope

Inspect the repo before asking:

- Setup: `.env`, `.env.example`, `.env.*`, `README`, `docker-compose*`, framework config and `.github/workflows/*`. Account for every `secrets.*` and `vars.*` reference.
- Migration: identify current state, target and irreversible actions.

List manual stages in order, including action-only steps. Show each output's source, destination (`.env`, GitHub, both or neither) and secrecy. Confirm stages and ordering with the user.

Trace each journey precisely: URL, clicks or commands, where to copy a value and which variable it fills. Flag uncertainty and ask or verify against docs. Never invent UI steps or commands.

## Author

Copy [template.sh](template.sh) to scratch or `scripts/`. Never edit the library above `STAGES`. Replace the example with one `stage` per focused task in dependency order. Each clears the screen, so keep instructions visible. Set `TOTAL_STAGES` to the actual count.

- Guide with `say`/`step`. Call `open_url` before prompting.
- Use `ask` for public values and `ask_secret` for secrets.
- Persist with `write_env`. Use `set_secret`/`set_var` only for CI needs.
- Gate each stage with `pause` or `confirm`. Always `confirm` before irreversible actions.

## Verify and hand off

Run `bash -n <script>`, `shellcheck` if available, and `chmod +x <script>`. Don't run the interactive wizard yourself. Statically trace every captured value to its agreed destination and match each `set_secret` name exactly to a CI `secrets.*` reference.

Give the user the run command. Delete after use unless they want repeatable setup. Only then commit and link from the README.
