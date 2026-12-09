---
type: Reference
title: "GitHub Projects board model and views"
description: "Field semantics, view catalog, and iteration cadence of the Bricks & Sprints board in GitHub Projects."
generated:
  by: "opencode/deepseek-v4.1-flash-free"
  at: "2026-12-09T18:07:18Z"
verified:
  - { by: "human:TR0U8L3-gif", at: "2026-12-09T20:23:30Z" }
sources:
  - id: issue-1
    resource: "https://github.com/TR0U8L3-gif/bricks-and-sprints/issues/1"
  - id: project
    resource: "https://github.com/users/TR0U8L3-gif/projects/5"
  - id: board-docs
    resource: "https://docs.github.com/en/issues/planning-and-tracking-with-projects/customizing-views-in-your-project/customizing-the-board-layout"
  - id: filter-docs
    resource: "https://docs.github.com/en/issues/planning-and-tracking-with-projects/customizing-views-in-your-project/filtering-projects"
tags:
  - github-projects
  - scrum
  - sprint
status: stable
stale_after: "2027-02-01"
---

# GitHub Projects board model and views

The team plans and tracks all work on one GitHub Project, "bricks and sprints project" (project #5), owned by the `TR0U8L3-gif` user account[^project]. The board is a lens over repository issues, not a second backlog: every item is a real issue from `TR0U8L3-gif/bricks-and-sprints`, and removing an item from the project does not close it.

Snapshot on 2026-12-09: 33 items, 18 fields, 6 views[^project].

## Field model

| Field               | Type               | Meaning                                                   |
| :------------------ | :----------------- | :-------------------------------------------------------- |
| Status              | single select      | Ideas, Todo, In progress, Done                            |
| Priority            | single select      | P0 (highest), P1, P2; empty means not yet refined         |
| Iteration           | iteration          | The Sprint, 7 days long                                   |
| Estimate            | number             | The Story Points slot, intentionally empty                |
| Parent issue        | system field       | Links a Task to the Feature it serves                     |
| Sub-issues progress | system field       | Share of closed sub-issues, used as the feature roll-up   |
| Start date          | date               | Used by the Roadmap view                                  |
| Target date         | date               | Used by the Roadmap view                                  |

`Status` carries the workflow. `Ideas` is an inbox for items that were not accepted into the backlog yet, and sprint views exclude it. `Done` means the issue is closed, so it is terminal.

### WIP limits

Limits are set per view, not globally. The counters in the screenshots show them in the form `current/limit`.

| View                     | `Todo` | `In progress` | Where the number comes from          |
| :----------------------- | :----- | :------------ | :----------------------------------- |
| Team Board               | 30     | 7             | Team decision                        |
| Team Current iteration   | 35     | 21            | View setting, looser than the team's |

`Ideas` and `Done` have no limit. GitHub only turns a column counter red when a limit is exceeded, so a breached limit is a warning for the team, not a hard block. The team decision is 30 and 7 for the Team Board, where the `In progress` cap equals the team size (seven people); the sprint view keeps its own larger numbers, so a green counter there does not mean the team's limit holds.

### Sprint and Story Points are GitHub names

Issue #1 asked for fields named `Sprint` and `Story Points`. The board uses the names that GitHub provides, and the mapping is deliberate[^issue-1]:

| Issue #1 name | Board field | Reason                                                              |
| :------------ | :---------- | :------------------------------------------------------------------ |
| Sprint        | Iteration   | Native sprint field; every filter uses the `iteration:` qualifier   |
| Story Points  | Estimate    | Number field reserved for points, kept empty by decision            |
| Status        | Status      | Same name                                                           |
| Priority      | Priority    | Same name                                                           |

Renaming `Iteration` would desynchronise the views and the process notes in `docs/processes/tooling/`, which describe the field as Iteration.

## Why Estimate is empty

On 2026-12-05 the team decided, as a simplification, to count tasks instead of Story Points. `Estimate` therefore stays empty on purpose, not because estimation was forgotten. Two consequences follow:

- There is no velocity in points and no sum of a number field in group headers.
- Progress reporting uses item counts, and the GitHub burn up chart uses the Open series as remaining work.

Starting to estimate later is compatible with the current setup: the field already exists and shows in most views. It only needs Fibonacci values on Features, not on Tasks.

## Hierarchy and issue types

The repository has four issue types: Task, Bug, Feature, Epic. On 2026-12-09 the board split into 24 Task, 4 Feature, and 5 with no type, out of 33 items[^project]. Sub-issues express the plan: a Feature is split into person-sized Tasks, for example #5 has 7 sub-issues and #22 has 4.

Two rules follow from that:

- A Task belongs to exactly one Feature, visible in `Parent issue`. Without it the sprint board is a flat list with no requirement context.
- A `type:` filter is never complete while some issues are untyped. Check the untyped count before trusting a type-based view.

## View catalog

| View                     | Layout  | Filter                                                          | Layout mapping                    | Purpose                                                        |
| :----------------------- | :------ | :-------------------------------------------------------------- | :-------------------------------- | :------------------------------------------------------------- |
| Backlog                  | table   | none                                                            | sorted by Status descending       | Flat audit of all 33 items, including Done                     |
| Team Board               | board   | none                                                            | columns Status, rows Priority     | Whole-team picture with priority as the first dimension        |
| Team Current iteration   | board   | `iteration:@current -status:Ideas`                              | columns Status                    | Sprint board: everything planned for the running iteration     |
| Roadmap                  | roadmap | `has:iteration`                                                 | sorted by Iteration ascending     | Timeline of the four sprints                                   |
| My items                 | table   | `assignee:@me -status:Ideas iteration:@current,@next`           | sorted by Iteration               | Personal list for the current and the next sprint              |
| My board                 | board   | `assignee:@me -status:Ideas iteration:@current`                 | columns Status                    | Personal kanban for the current sprint                         |

The assignment brief lists five views; `My board` is a sixth, added for daily personal work. It does not change the shared views.

### One sprint board with mixed counts (decided 2026-12-09)

The team keeps one sprint view, `iteration:@current -status:ideas`, without a `type:` qualifier. The count therefore mixes Features with their own Tasks: on 2026-12-09 it showed 28 items. Five items still have no type, so adding `type:Task` today would hide them without a warning, and typing the backlog is not a Sprint 1 task. The report states that the sprint count mixes both levels, so no reader mistakes 28 items for 28 Tasks.

The earlier `parent-issue:` qualifier that truncated this filter was removed; the views captured in [Sprint 1 evidence](../../products/sprints/sprint-1/evidence/README.md) show the clean filter. The trap is still described in [GitHub Projects board pitfalls](github-projects-board-pitfalls.md), because a hand-typed qualifier can reintroduce it.

### Grouping by Parent issue is a slice, not a column

GitHub board columns accept only single select or iteration fields, so `Parent issue` can never be a column or a column group[^board-docs]. The supported way to read the sprint by requirement is `Slice by -> Parent issue`, which filters the board by one Feature at a time. A table layout grouped by `Parent issue` is the alternative when a single static picture is needed.

## Iteration cadence

| Iteration   | Start      | End        | Note                          |
| :---------- | :--------- | :--------- | :---------------------------- |
| Iteration 1 | 2026-12-06 | 2026-12-12 | Sunday to Saturday            |
| Iteration 2 | 2026-12-13 | 2026-12-19 | Sunday to Saturday            |
| no iteration| 2026-12-20 | 2027-01-02 | Holiday break, deliberate     |
| Iteration 3 | 2027-01-03 | 2027-01-09 | Sunday to Saturday            |
| Iteration 4 | 2027-01-10 | 2027-01-16 | Sunday to Saturday            |

The field is configured with a 7-day duration and Monday as the start day, but the existing iterations start on Sunday. The mismatch matters for the future: an iteration created through the UI or API will start on Monday and break the pattern unless the setting is aligned first.

The two-week gap between Iteration 2 and Iteration 3 is a planned holiday break. Scrum expects a new Sprint to start right after the previous one ends, so the break is a documented deviation, not an accident.

## Related

- [GitHub Projects board pitfalls](github-projects-board-pitfalls.md): symptoms and fixes for the traps this board already produced.
- [How we work as a team: pre-sprint meeting](team-working-agreement.md): the cadence and agreements this board configuration serves.

[^issue-1]: Issue #1, "Stworzenie i konfiguracja widoków tablicy w GitHub Projects", <https://github.com/TR0U8L3-gif/bricks-and-sprints/issues/1>.
[^project]: GitHub Project #5, "bricks and sprints project", read through the GraphQL API on 2026-12-09, <https://github.com/users/TR0U8L3-gif/projects/5>.
[^board-docs]: GitHub Docs, "Customizing the board layout: setting the column field in board layout", <https://docs.github.com/en/issues/planning-and-tracking-with-projects/customizing-views-in-your-project/customizing-the-board-layout>.
[^filter-docs]: GitHub Docs, "Filtering projects", <https://docs.github.com/en/issues/planning-and-tracking-with-projects/customizing-views-in-your-project/filtering-projects>.
