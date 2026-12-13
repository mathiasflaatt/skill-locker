---
name: prototype
description: Always prototype before building or changing UI. Also use to explore logic or state models.
---

# Prototype

Prototype once per decision. Reuse a validated prototype for the same change. For a fixed design or small edit, preview one faithful version in context and check it against the requirement; reserve competing variants for open choices. Otherwise identify the question from the request and code. Ask if ambiguous.

- **Does this feel right?** Follow [LOGIC.md](LOGIC.md). Make one shareable HTML file a non-developer can double-click. Provide free-play buttons and tabbed guided walkthroughs of tricky state transitions.
- **What should this look like?** Follow [UI.md](UI.md). Offer radically different variants on one route following project conventions. Switch by URL search parameter and floating bottom bar. Launch with one project task-runner command.

Name it unmistakably as throwaway and put it beside the target module or page. Use memory only unless testing persistence explicitly; then use a scratch DB or local file clearly named “PROTOTYPE, wipe me”. Skip tests, abstractions and all but essential error handling. Display full relevant state after each action or variant switch.

Apply validated decisions to real code. Preserve the prototype as primary evidence: commit to a throwaway branch outside main and link it from the implementation issue. Record question and verdict in the issue or a commit. Only the validated decision reaches main.
