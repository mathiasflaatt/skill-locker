---
name: better-writing
description: Writes and reviews interface copy, from labels and errors to empty states and confirmations, so it matches the product's voice and tells people what to do next.
---

# Writing

Preserve deliberate brand voice. Flag misleading copy, missing next steps, inconsistency, ambiguity, translation risks or tone at odds with stakes, not taste.

Route rendering, case transforms, truncation and smart punctuation to `better-typography`; error markup, announcements, visible-label requirements and accessible-name attributes to `better-accessibility`; translation space to `better-layout`.

## Inventory first

Before writing or reviewing, read nearby copy. Trace `t(`, `i18n.`, `<FormattedMessage` or `$t(` into locale files (`locales/**/*.json`, `messages/*.json`, `*.po`, `*.strings`). Check CMS and API sources too.

List each object’s noun, each action’s verb, capitalization by element type and applicable voice or style guides. Reuse these terms across components and states. Flag synonyms only for the same thing: “Archive” in a menu stays “Archive” in the toast. Use title or sentence case consistently per element type; default to sentence case.

## Voice and translation

Keep one flow vocabulary: “Get started”, either “Continue” or “Next”, then “Done”. Match tone to stakes:

- Success, onboarding and empty states: warm, optionally light.
- Routine actions and settings: minimal and neutral.
- Errors and destructive confirmations: calm, plain, never playful.
- Data loss and security: serious and explicit.

Address readers as “you” in instructions. Avoid deflecting with “we” in errors. Keep established first person where clear and low-stakes. Minimize possessives; never mix “My account” with “Your settings”.

Use familiar words. Cut routine “Please”, redundant “successfully”, unnecessary gender, idioms, colloquialisms and humor that won’t translate. Say “tap” for touch, “click” for pointers, “select” for either.

Write whole messages with [placeholders and locale plurals](patterns.md#plurals-and-placeholders). Never concatenate sentence fragments around variables or assume singular versus plural suffixes. Replace `"You have " + n + " new messages"` with one message taking a plural argument. Translators must be free to reorder words and select from more than two plural forms.

Use [Intl](patterns.md#locale-formatting) with the user’s locale for numbers, dates and lists. Replace dates assembled from `getMonth()` or an implicit locale in `toLocaleDateString()` with `Intl.DateTimeFormat` and an explicit locale.

## Controls

- Start button labels and icon-only accessible names with the action verb: “Delete project”, not “OK!” or “Trash icon”. Check `aria-label` as well as visible copy: an “X” that closes a dialog should say “Close dialog”.
- Name link destinations out of context for screen-reader lists. Replace “Click here” and generic “Learn more” with “Learn more about exports”.
- Label toggles positively for ON: “Send read receipts”. Avoid “Don’t”, “Disable” and “Hide”. Link directly to settings instead of describing navigation paths.
- Show realistic accepted examples in placeholders (`name@example.com`, `DD/MM/YYYY`), never instructions.

## Errors and consequences

Show known requirements before input. Put positive corrective instructions beside failing fields: “Use at least 8 characters”. Say what failed and what to do: “Unable to save. Check your connection and try again.” No blame, “oops” or exclamation marks. Redesign interactions to prevent recurring errors.

For frequent reversible actions, act immediately and offer undo in the result: “Project archived. Undo”.

[Confirm first](patterns.md#destructive-flows) for irreversible actions, effects on others or bulk destruction. Make the decision clear even without the body:

- Title: action and object (“Delete ‘Q3 report’?”), never “Are you sure?”
- Body: losses, counts where applicable and what cannot be recovered.
- Buttons: verb plus object and “Cancel”, never “Yes” and “No”. `better-colors` handles destructive emphasis.
- Require typing the object’s name for accounts, workspaces and repositories.

## Empty and status states

Explain the place, how to fill it and one clear next action: “No projects yet. Projects keep tasks and files together. Create a project”. Filtered results need query and exit: “No results for ‘quarterly’. Clear filters”. Keep persistent information elsewhere; empty states disappear. For loading, saving and success use [status copy](patterns.md#status-copy).

## Reporting

Read locale files and components. Check every label against its action, every error for a stated fix and every term against the inventory. Mark unseen server or CMS strings `Not verified`. Standalone severity and format: [reporting.md](reporting.md).
