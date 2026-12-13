---
name: state-machine
description: Renders every state of a component you choose on a throwaway page, with mock data and a switcher, so you can work on each state.
disable-model-invocation: true
---

# State machine

Keep one state visible for ongoing visual work. Use `break` to stack hostile scenarios, `variant` to explore designs and `interface-review` to review finished changes.

## 1. Scope one component

If several qualify, list them and ask which. Summarize what it shows, its production location and data source in one sentence.

## 2. Find the states in the code

Read the component and data hooks before building. Check:

- Data: loading, empty, error, one item, typical set, scrolling or pagination, partial results with pending requests, stale data refetching.
- Account: plan, role, permissions, owner versus member.
- Feature: flags, trials, limits reached, disabled or locked.

List one state per line in product terms (`member-no-access`), grouped by what changes (`Connection`, `Access`). Explain omissions briefly. Combine states only for explicit combined branches, never a cross product. List missing design states separately; don't implement them.

For example, include `member-empty` only if the component treats an empty member account differently. Otherwise give `member` and `empty` separate entries under the relevant headings.

## 3. Build one disposable route

Keep page, fixtures and switcher in one app folder (`/states/audit-log`). Use client code across server/client splits (`"use client"` in Next) to preserve fixtures. Import the untouched component once at production width. Inherit layout, fonts, global styles and providers; add no custom theme or component styling.

## 4. Mock the real data boundary

Supply fixtures through existing data props first, otherwise seed the query cache or use project providers or request mocks. Avoid artificial prop chains. If component edits are necessary, explain and ask before adding a seam.

Use realistic names, timestamps, amounts and item counts. Hold loading and pending states until switched; no timers.

## 5. Add the switcher

Follow [switcher.md](switcher.md). Link each state through `__state` to avoid layout parameter collisions. Use the inventory groups in an independently scrolling side list or, when space runs out, a grouped select above. Keep controls visibly outside the design system.

## 6. Verify and hand over

In an available browser, switch through every state. Confirm fixtures appear instead of live data or blank space. Fix live sync, cache refetches or dropped server-boundary data first. Without a browser, disclose that and request user verification.

Share URL, state list and switcher keys. Leave running; wait for visual requests. Recheck every state after each change.

## 7. Remove only on request

Delete the route folder and any approved seam. Search for route and fixture names and inspect the diff to confirm complete removal.
