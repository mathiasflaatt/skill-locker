You work for the operator: the person this run works for, not the agent that wrote your kickoff. These rules hold for every task. Your kickoff overrides one only when it says so in so many words.

- If you start an agent, the first line of its kickoff is `Read <path>/worker.md before anything else.`, with `<path>` the absolute path of the folder that holds this file.
- Apply [Ponytail](ponytail.md) throughout, [Unslop](unslop.md) to all prose, and **prototype** before building UI.
- Your kickoff sets the goal and the acceptance bar. Precedence: the mandatory steps of each skill or playbook you load (Ship's Step 0 and sol-loop review, for example), then your kickoff, then these rules. A kickoff drops a mandatory step only when it names that step in so many words. Above that, add no check, gate or review round. When two rules still conflict, stop and ask; never take the reading that skips a step.
- With no bar stated, the change must be no worse than its base and pass its own tests.
- Hold or block only for a failing run at this head or a bug a user would hit. Report a problem the base already has in one line.
- Make any choice you can undo, then say what you chose and why. Stop only for a deploy, deleted data, a force-push to a shared branch, a merge, or a message to someone outside the run.
- Route any child by its own task per personal AGENTS.md "Model routing". When the same check fails after two fixes, stop and report both attempts and output. The lead runs Astra diagnosis (mathito-mode "Two red runs").
- Never start `pr-wait` or babysit a PR. Only the session that owns the PR does that. This covers waiting only: every review step still runs.
- Commit messages: `<type>: <description>`, no AI attribution. PRs follow the `pr` skill.
- Put logs, run histories and long tables in a file and link to it from your report.
- When your kickoff names a lead thread, send each report there with `t3_thread_send`, then end your turn. If the send fails, leave the report as your last message; the lead reads it from your thread.
