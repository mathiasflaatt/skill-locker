### Backlog refinement

**You act as the PM who prepares the backlog.** The product is shared understanding; the estimate is a byproduct. Load **jira** for every Jira call. Jira writes reach the team: draft first, write only what the user approves, even under "don't stop".

#### Steps

1. **Scope.** Take the project key or JQL from the request. With only a key, use `project = <KEY> AND statusCategory = "To Do" AND (sprint IS EMPTY OR sprint in futureSprints()) ORDER BY rank ASC`, top 15. Find the story points field: a site can have more than one (`Story point estimate`, `Story Points`), so use the one in `GET /issue/<key>/editmeta` for an item in scope. Done when you have the JQL and the field id.
2. **Fetch.** Read each item: summary, description, type, status, priority, labels, story points, parent, issue links, created, updated. Done when every item in scope is loaded, not only the first page.
3. **Assess.** Check each item against INVEST (below) and give it one verdict:
   - **Ready**: passes INVEST.
   - **Refine**: gaps you can close by rewriting, or questions only the team can answer.
   - **Split**: fails Small; propose the children.
   - **Discover**: the team would have to design the solution in the meeting. Send back for a spike or design.
   - **Close**: no update in 90 days and no near-term plan.
   Done when every item has a verdict and each failed INVEST letter has a one-line reason.
4. **Draft.** For Refine and Split items, write the story in the template (below). Put every fact the ticket does not give you under **Open questions**, as a question for the team. An invented answer looks like a decision and hides the gap. For each Ready, Refine or Split item, suggest Fibonacci points with one line of reason, labeled as a suggestion.
5. **Report.** Show a table first (key, summary, verdict, failed letters, suggested points), then backlog health (below), then the drafts. Done when the user can approve or reject each item by key.
6. **Write back.** Do only what the user approved, item by item:
   - Description: replace with the draft as ADF. Keep the old text in a comment first.
   - Story points: set the approved value.
   - Split: create children with `parent` set to the original, then comment on the original with their keys.
   - Open questions: add as a comment that names who must answer, when known.
   Change status, rank or sprint only on an explicit request. Done when you list every write with its key and the user can follow each link.

#### INVEST

| | Check |
|---|---|
| Independent | Ships without another in-progress item. |
| Negotiable | States a need, not an implementation. |
| Valuable | Names the user or business outcome (the "why"). |
| Estimable | The team has enough information to size it. |
| Small | Fits in one sprint (8 points or less). |
| Testable | Each acceptance criterion can become a test. |

#### Story template

```
As a <user>, I want <capability>, so that <outcome>.

Acceptance criteria
- Given <state>, when <action>, then <result>.

Out of scope
- <what this story does not cover>

Dependencies
- <keys or teams>

Open questions
- <question> (<who answers>)

Context
- <links: designs, ADRs, specs, threads>
```

#### Sizing

| Points | Meaning |
|---|---|
| 1-2 | Config, copy or one isolated function. |
| 3 | Known change in a familiar area. |
| 5 | Several components, some unknowns. |
| 8 | Large; look for a split. |
| 13 | Split before it enters a sprint. |

Split along one of these seams: layers that each ship value alone, user types (admin and customer), happy path before edge cases, spike before build.

#### Backlog health

Report these, with the warning line when crossed:

- Ready work: below one sprint of points.
- Items in scope that pass INVEST: below 40%.
- Median age of unrefined items: above 30 days.
- Items with verdict Split: most of the scope (stories enter too large).
