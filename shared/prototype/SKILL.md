---
name: prototype
description: Build a throwaway prototype to answer a design question. Use when the user wants to sanity-check whether a state model or logic feels right, or explore what a UI should look like.
---

# Prototype

Identify the question from the request and code. Ask if ambiguous. If unreachable, choose by context (backend → logic, page/component → UI) and state the assumption atop the prototype.

- **Does this feel right?** Follow [LOGIC.md](LOGIC.md). Make one shareable HTML file a non-developer can double-click. Provide free-play buttons and tabbed guided walkthroughs of tricky state transitions.
- **What should this look like?** Follow [UI.md](UI.md). Offer radically different variants on one route following project conventions. Switch by URL search parameter and floating bottom bar. Launch with one project task-runner command.

Name it unmistakably as throwaway and put it beside the target module or page. Use memory only unless testing persistence explicitly; then use a scratch DB or local file clearly named “PROTOTYPE, wipe me”. Skip tests, abstractions and all but essential error handling. Display full relevant state after each action or variant switch.

Apply validated decisions to real code. Preserve the prototype as primary evidence: commit to a throwaway branch outside main and link it from the implementation issue. Record question and verdict in the issue or a commit. Only the validated decision reaches main.
