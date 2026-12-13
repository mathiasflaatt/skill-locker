# Lavish Editor

Request: $ARGUMENTS

For explicit `/planning lavish`, build the requested HTML file; if empty, infer the subject from context.

First consult the current CLI, not cached instructions. Always prefix commands (including suggested follow-ups) with `npx -y lavish-axi`:

- `--help`: commands and browser feedback loop.
- `design`: design priorities and snippets.
- `playbook`: list IDs; `playbook <id>` for focused guidance.
- `<html-file>`: open for annotation.
- `reply --help`: when not long-polling, post a reply and exit on server acceptance.
