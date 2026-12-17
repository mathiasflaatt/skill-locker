---
name: pr
description: "File, open, create or update a pull request, or write a PR body. Use when the user asks for a PR or a PR description."
metadata:
  credits:
    skill: show-me
    author: Dex Horthy
    organisation: Humanlayer
    url: "https://github.com/humanlayer/skills/blob/main/plugins/show-me/skills/show-me/SKILL.md"
---

## Filing

Before filing, check whether a PR for this branch already exists. Review the diff against the base branch (usually `origin/main`) and make sure it matches the goal.

**Title.** PR titles usually become commit messages, so follow the repo's title conventions (see recent merged PRs and `git log`). Say why the change matters, not what you touched:

- ❌ `perf(server): negotiate permessage-deflate on the websocket`
- ✅ `perf(server): cut websocket frame size by 70%+ with gzipping`

**Body.** Use the template below. If the repo has a PR template (`.github/pull_request_template.md`), its sections win; fill them in the style below. End the body with the model name and harness that made the change, for example `Created with <model> in <harness>.`, and include subagent models that wrote part of it. Use the human-readable model name reported by the harness, runtime info, or model catalog rather than a raw slug. Treat models reported by the harness as public by default; never omit or replace a known model name because it is newer than your training cutoff or unfamiliar. Use the harness name alone only when the harness does not expose a model identity, and never substitute another model's name.

**Before you submit,** check the title, body, quotes and attachments for secrets and private details.

**Submit** a real PR, not a draft, so review bots run. If `gh pr create` fails because the GraphQL rate limit is used up, use REST: `gh api repos/<owner>/<repo>/pulls -f title=... -f head=... -f base=... -F body=@<file>`. If the user asked to babysit it, continue with the `babysit-pr` skill. Post a PR comment only when the request needs one, with the `leaving-pr-comments` skill.

## Body template

```markdown
## Summary

<diagram, diff-sketch, or tree>

## Evidence

- **Before:** <screenshot/output/failing test run>
  **After:** <screenshot/output/passing test run>

## Merge Danger

**Door:** <one-way or two-way>

<optional: description>

**Blast Radius:** <one-word description>

<optional: potential ramifications of merge>

Closes #<issue>
```

## Sections

Skip all preambles and keep prose brief. Use the user's domain language from `GLOSSARY.md`.

### Linked issues

End the body with one `Closes #<n>` line for each issue this PR fully implements, so the issue closes on merge. Use `Part of #<n>` for an issue the PR only advances. Find the issues in the branch's commits, the task you were given, and open issues whose finding this diff resolves.

### Summary

Pick the smallest view that makes the key point clear.

- Show logic or an algorithm as pseudocode:

```text
on(save)
  if content is unchanged
    return cached result
  write new content
  return fresh result
```

- Show runtime control flow as a call tree:

```text
submitForm
  createSession
    persistPrompt
    launchAgent
  navigateToSession
```

- Show UI structure as a component tree, including state and module boundaries that matter:

```text
<SessionPage> (apps/example/src/routes/session.tsx)
  useSessionEvents()
  <SessionToolbar>
    <RunSkillButton> (packages/ui)
```

- Show file responsibility or a broad refactor as a shallow file tree:

```text
src/
├── commands/       # parses user actions
├── sessions/       # owns session state
└── transport/      # sends API requests
```

- Show component interaction, control flow, or data flow with Mermaid:

```mermaid
sequenceDiagram
    participant User
    participant UI
    participant Daemon
    User->>UI: choose command
    UI->>Daemon: send expanded prompt
    Daemon-->>UI: stream result
```

- Use `diff` when the point is what changes and the surrounding shape already exists. Match the diff shape to the topic.

For a component change:

```diff
 <SessionPage>
   useSessionEvents()
   <SessionToolbar>
+    <RunSkillButton />
   <SessionTimeline>
+    <SkillResultCard />
```

For a file-layout change:

```diff
 src/
 ├── commands/
+│   └── show-me.ts       # expands the slash command
 ├── sessions/
-└── transport.ts
+└── transport/
+    ├── client.ts
+    └── stream.ts
```

For a call-tree or call-stack change:

```diff
 submitForm
   createSession
     persistPrompt
+    expandSkillMention
     launchAgent
-  navigateToSession
+  navigateToSession
+    subscribeToEvents
```

For a state or control-flow change:

```diff
 on(save)
-  write content
+  if content is unchanged
+    return cached result
+  write new content
+  invalidate cache
```

- Show the whole block when most of it is new, when omitted context would hide ownership or order, or when the user needs a copyable target shape:

```ts
function expandSkill(command: string): string {
  const skillName = command.slice(1);
  return `use the ${skillName} skill`;
}
```

#### Guidance

Place each visual next to the short text it supports. Keep only the calls, files, props, states, and boundaries needed to answer the user's current question or the options to resolve the current discussion point.

You may use one of these, you may use several, it is unlikely you will use all of them. Use your judgement and don't overwhelm the user.

### Evidence

Concrete evidence that the change works. Show a before and after.

Screenshots are S-tier when the change is visual. Attach them with `gh pr create --attach './after.png#alt'` (or `gh pr edit <n> --attach` on an open PR); [media.md](media.md) has placement in the body, video, checks and the fallback. An image is in the PR only when the body shows a `user-attachments/assets/` URL. Put before and after side by side.

Execution-based evidence is A-tier. Test results, console output, repro command output, or temporary test runs before cleanup. When no permanent test cleared the repo's testing bar, write `Tests kept: none` and show the proof instead.

### Merge Danger

Describe whether it's a one-way or two-way door. You can walk back through two-way doors, but not one-way doors. A PR that is cheap to roll back is lower risk. Changes that involve destructive actions or hard-to-reverse decisions are one-way doors.

The blast radius is the potential impact or scope of the changes introduced by this PR. Consider all possibilities. Examples are layout shift, breakages for consumers, mobile responsiveness, etc.
