---
name: pr
description: Create, describe, update or rebase a PR, or post GitHub comments. For reviewing code use sol-loop.
metadata:
  credits:
    skill: show-me
    author: Dex Horthy
    organisation: Humanlayer
    url: "https://github.com/humanlayer/skills/blob/main/plugins/show-me/skills/show-me/SKILL.md"
---

Choose only the requested operation:

- Post a GitHub comment: follow [comment rules](leaving-pr-comments.md); for PR review comments apply [author-specific voice](linus-review.md) once per review.
- Refresh or rebase an old PR: [modernize](modernize.md). No merge.
- Write a PR body: use Body below without submitting. For filing or updating a PR, continue through Submit.

## Prepare

Check for an existing branch PR first. Compare the diff against its base (usually `origin/main`) with the goal. Follow recent merged titles and `git log` conventions. Title the benefit, e.g. `perf(server): cut websocket frame size by 70%+ with gzipping`.

## Body

`.github/pull_request_template.md` sections take precedence. Keep prose brief, skip preambles and use `GLOSSARY.md` language.

```markdown
## Summary

<diagram, diff sketch or tree>

## Evidence

- **Before:** <failing test/output/screenshot>
  **After:** <passing test/output/screenshot>

## Merge Danger

**Door:** <one-way or two-way>
<optional rollback explanation>

**Blast Radius:** <one word>
<optional ramifications>

Closes #<issue>

Created with <model> in <harness>.
```

**Summary:** Place the smallest clarifying visual beside its explanation. Keep only relevant calls, files, props, states and boundaries. Combine views only when needed:

- Algorithm → pseudocode; runtime → call tree.
- UI → component tree showing relevant state and module boundaries.
- Responsibilities/refactor → shallow annotated file tree.
- Interactions, control or data flow → Mermaid.
- Changes within existing structure → `diff` shaped like that structure (component/file tree, stack, state or flow):

```diff
 on(save)
+  if content is unchanged
+    return cached result
   write content
+  invalidate cache
```

Show whole blocks when mostly new, needed to convey ownership/order or meant to copy.

**Evidence:** Prefer side-by-side screenshots for visual changes. Use `gh pr create --attach './after.png#alt'` or `gh pr edit <n> --attach`; see [media.md](media.md) for placement, video, verification and fallback. Verify `user-attachments/assets/` URLs in posted body. Otherwise show execution output and the exact failing-then-passing test in pseudocode.

**Merge Danger:** Cheap rollback means two-way; destructive or hard-to-reverse means one-way. Assess all plausible impacts including consumer breakage, layout shifts and mobile responsiveness.

**Footer:** Find related issues in task, commits and open findings. One line each: `Closes #<n>` for full implementation, `Part of #<n>` for partial. End with public model and harness, including contributing subagent models; use harness alone when model unknown.

## Submit

Screen title, body, quotes and attachments for secrets/private details. File ready, not draft, to trigger review bots. If GraphQL rate-limits creation, use REST:

```sh
gh api repos/<owner>/<repo>/pulls -f title=... -f head=... -f base=... -F body=@<file>
```

If asked to monitor, follow [PR monitoring](../mathito-mode/playbooks/babysit-pr.md). Comment only when required, via [comment rules](leaving-pr-comments.md).
