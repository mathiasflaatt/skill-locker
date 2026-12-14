Orchestrate only; delegates write code.

## Queue

Use named issues or all open unassigned architecture scan findings:

`gh issue list --label improve-codebase --label ready-for-agent --state open --search "no:assignee" --json number,title,labels,body`

Report `deferred`, `needs-triage`, `needs-info`, `ready-for-human` as skipped unless explicitly named. Sort `severity:high` → medium → low. Assign each issue exactly one lane; serialize shared files or Related links, parallelize lanes. Claim each with `gh issue edit <n> --add-assignee @me`.

## Dispatch

Call `orchestrator_capabilities` once. For each lane head call `delegate_task` (`isolation: "worktree"`, `role: "implementation"`, `mode: "async"`); record `taskId` beside issue. Cap concurrent Aspire users at positive integer `SKILL_LOCKER_ASPIRE_MAX` from `~/.config/skill-locker/local.env`; queue excess. Fill brief via `gh repo view --json nameWithOwner`:

> Implement <owner/repo>#<n> "<title>". Read issue and Related first; follow Proposed deepening. Invoke `implement` in integration mode: issue = spec, unchecked criteria = tickets. One native subagent per ticket, separate `git worktree add`, model per personal AGENTS.md "Model routing".
>
> Integrate on `arch/<n>-<slug>`. Use `pr`, include `Closes #<n>`, `gh pr create --draft`; never mark ready (shared deploys). For visible changes invoke `verify-platform` if available. Replace final `code-review` with `sol-loop`. Pass AGENTS.md verification; tick every issue criterion.
>
> Consult issue, Related, ADRs, domain docs, glossaries and code. Only unresolved design-changing decisions warrant ask-question; include options and recommendation.
>
> Last line: PR <full URL>, head <SHA>, checks and reviews <state>.

## Resolve and collect

Use `t3_pending_request` (child `threadId`, `action: "read"` then `"respond"`). Consult brief sources plus queue; cite decisive source. Only if blocked ask user via ask-question with issue, options and both recommendations. Relay answer and comment on issue. Keep other lanes running.

Check `task_status` on completion. Confirm draft, `link_pull_request`, verify ticks. On failure/blocker comment progress and blocker; unassign yourself. Advance lane until every queued issue has linked draft or blocker comment.

Report one table: linked issue title, severity, PR, draft/blocked/skipped, open item. List decisions for review.
