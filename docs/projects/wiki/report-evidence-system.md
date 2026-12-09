---
type: Playbook
title: "Report evidence system"
description: "How the team collects sprint evidence during the project and compiles it into the final report without reconstructing history."
generated:
  by: "opencode/deepseek-v4.1-flash-free"
  at: "2026-12-05T00:00:00Z"
verified:
  - { by: "human:TR0U8L3-gif", at: "2026-12-09T20:23:30Z" }
status: stable
tags: ["scrum", "reporting", "evidence", "github-projects", "sprint-pack"]
stale_after: "2027-12-05"
sources:
  - id: "project-board"
    title: "Bricks & Sprints project board"
    resource: "https://github.com/users/TR0U8L3-gif/projects/5"
  - id: "products-readme"
    title: "Products folder purpose"
    resource: "git:@12f3975e5703de020629d5040655b45675a8e804:docs/products/README.md"
  - id: "benday-raw"
    title: "Ben Day learning sources (captured)"
    resource: "../raw/raw-benday.md"
---

# Report evidence system

The report is a course deliverable, but it is also the team's proof that Scrum was actually used. The system below collects evidence while the work happens. It does not reconstruct the sprint at the end.

## Core principle

**Collect evidence at the moment it exists.** GitHub Projects does not keep historical board snapshots.[^project-board] Issues, pull requests, and commits leave a trace in time, but they do not show what the board looked like on Monday morning. A screenshot is the only carrier of that state.

The report should show the process, not only the result. Decisions, blockers, changes, and retrospectives are the process, and they disappear from chat quickly.

## Three layers

| Layer        | What it contains                                            | Where                             | Who writes         |
| :----------- | :---------------------------------------------------------- | :-------------------------------- | :----------------- |
| Tool         | Board, issues, pull requests, commits                       | GitHub                            | Team, continuously |
| Sprint pack  | Notes and screenshots per sprint                            | `docs/products/sprints/sprint-N/` | Team, continuously |
| Final report | Narrative and conclusions, later shortened into `README.md` | Moodle, then `README.md`          | Team, at the end   |

The final report **compiles** the sprint packs. It does not invent them again. Until the end, the team maintains only the sprint packs. The report with names is assembled privately for Moodle, and its shortened version without names becomes the repository `README.md`.

## Sprint pack layout

Sprint packs live under the products folder.[^products-readme]

``` shell
docs/products/sprints/sprint-N/
  README.md            # index: dates, Sprint Goal, roles, links
  planning.md          # Sprint Goal, selected items, risks, decisions
  review.md            # demo, feedback, accepted scope, backlog changes
  retrospective.md     # what worked, what to improve, action items
  increment.md         # what is Done, link to commit or release
  evidence/
    sprint-N-backlog-before-YYYY-MM-DD.png
    sprint-N-board-start-YYYY-MM-DD.png
    sprint-N-burn-up-end-YYYY-MM-DD.png
    sprint-N-summary.md
```

The flat variant with one `sprint-N.md` file plus central board assets was rejected: the report reads sprint by sprint, and evidence should sit next to the notes.

## Per-sprint rhythm

| Moment                 | What to do                                                                 | Time   | Output                                                 |
| :--------------------- | :------------------------------------------------------------------------- | :----- | :----------------------------------------------------- |
| Setup, once            | Screenshot all views, fields, WIP limits, workflow, and the issue template | 15 min | Shared practices chapter                               |
| Planning, sprint start | Write the Sprint Goal, list selected issues, take two screenshots          | 15 min | `planning.md`, `backlog-before.png`, `board-start.png` |
| Daily, every day       | Comment under the active issue; no separate notes                          | 2 min  | Trace in issues                                        |
| Review, Friday         | Write the demo and feedback note, capture the chart, run the summary       | 15 min | `review.md`, `burn-up-end.png`, `summary.md`           |
| Retrospective, Friday  | Write the retro and create an issue per action item                        | 10 min | `retrospective.md`                                     |
| Sprint close, Saturday | Write `increment.md`, close Done issues, move unfinished work              | 10 min | Complete sprint pack                                   |
| Change, ad hoc         | Add a change entry and open a `change` issue                               | 5 min  | Change-handling register                               |

Sprints run Sunday to Saturday on the board, so Planning happens on the first day and the Review, the Retrospective, and the close fall on the last two days. The team meeting record fixes Friday for the Review and the Retrospective; when Friday is impossible, both move to Saturday, but never into the next sprint.

The total is about 45 to 60 minutes per sprint. It is realistic and does not block the work.

## Minimum screenshots per sprint

1. `sprint-N-backlog-before-YYYY-MM-DD.png`: the ordered backlog before selection.
2. `sprint-N-board-start-YYYY-MM-DD.png`: the board after Planning, with WIP limits visible.
3. `sprint-N-burn-up-end-YYYY-MM-DD.png`: the chart at the end of the sprint.
4. `sprint-N-summary.md`: a generated summary of tasks, owners, and statuses.

The summary is not a screenshot. Generate it from the project items:

```bash
gh project item-list 5 --owner TR0U8L3-gif --format json --limit 200
```

Then group by assignee and status, and list every task with its issue number, title, owner, priority, and status.

## Burn up versus burndown

GitHub Projects has a **Burn up** chart in Insights, not a native burndown. Burn up shows completed work and open work over time. The Open series is the remaining work, so it is equivalent to a burndown.

- Use the native Burn up with an iteration filter.
- Capture it at the end of each sprint.
- Count tasks, not Story Points. Label the unit as "remaining tasks", not "remaining points".
- Keep the board and the issue state consistent. The historical chart reads issue closure, not the card position. If a task is `Done` on the board, its issue must be closed.

Older notes and file names may call this chart a "burndown". The pack names the file `burn-up` so the name matches the tool, and the Open series is the number to read.

## Practices and shared chapters

Scrum practices are described **once** in a shared chapter, not repeated in every sprint. Each sprint lists the practices it used and what changed. Append changes to the shared chapter as they happen.

Two registers also run across the whole project:

- **Change handling:** what changed, when, the impact, the options considered, the decision, and the result.
- **Scrum values:** one concrete example per value per sprint, with a link to the issue or screenshot.

## Board hygiene

The report shows the board as evidence, so the board must be clean:

- Every item pulled into a sprint has an owner.
- Repeated titles include the person or the scope, so they do not look like duplicates.
- Iteration dates match the dates used in the sprint pack and the report.
- Custom labels exist for `blocker`, `change`, and the work types.

## Related reading

- [Team working agreement](team-working-agreement.md): the cadence and board conventions this playbook depends on.
- [Sprint 0 decisions](sprint-0-decisions.md): what was deferred and why.
- [Processes](../../processes/README.md): the universal process documentation.
- [Scrum with GitHub Projects](https://www.benday.com/blog/category/scrum-with-github-projects): the external workflow reference.[^benday-raw]

[^project-board]: Bricks & Sprints project board, <https://github.com/users/TR0U8L3-gif/projects/5>.

[^products-readme]: Products folder purpose, `docs/products/README.md`.

[^benday-raw]: Ben Day learning sources, `docs/projects/raw/raw-benday.md`.
