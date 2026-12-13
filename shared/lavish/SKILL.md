---
name: lavish
description: Use lavish-axi for annotatable HTML when presenting plans, comparisons, diagrams, tables, code views/diffs, reports, prototypes, review loops or anything clearer visually.
license: MIT
metadata:
  author: Kun Chen (kunchenguid)
  argument-hint: <what the artifact should show>
  hermes-tags: html, review, artifacts, visualization
  hermes-category: productivity
---

# Lavish Editor

Request: $ARGUMENTS

For explicit `/lavish`, build the requested HTML file; if empty, infer the subject from context.

First consult the current CLI, not cached instructions. Always prefix commands (including suggested follow-ups) with `npx -y lavish-axi`:

- `--help`: commands and browser feedback loop.
- `design`: design priorities and snippets.
- `playbook`: list IDs; `playbook <id>` for focused guidance.
- `<html-file>`: open for annotation.
- `reply --help`: when not long-polling, post a reply and exit on server acceptance.
