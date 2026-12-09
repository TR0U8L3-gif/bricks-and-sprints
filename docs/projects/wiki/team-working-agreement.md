---
type: Reference
title: "How we work as a team: pre-sprint meeting"
description: "Team decisions from the pre-sprint meeting: roles, weekly sprints, an asynchronous Daily collected at 07:00, board conventions, and the Scrum learning roadmap."
generated:
  by: "opencode/deepseek-v4.1-flash-free"
  at: "2026-12-05T00:00:00Z"
verified:
  - { by: "human:TR0U8L3-gif", at: "2026-12-09T20:23:30Z" }
status: stable
tags: ["scrum", "team-process", "github-projects", "meeting"]
stale_after: "2027-12-05"
sources:
  - id: "issue-33"
    title: "GitHub Issue #33: document how we work as a team"
    resource: "https://github.com/TR0U8L3-gif/bricks-and-sprints/issues/33"
  - id: "project-board"
    title: "Bricks & Sprints project board"
    resource: "https://github.com/users/TR0U8L3-gif/projects/5"
  - id: "benday-raw"
    title: "Ben Day learning sources (captured)"
    resource: "../raw/raw-benday.md"
  - id: "roadmap"
    title: "Scrum & Beyond roadmap"
    resource: "../raw/scrum&beyond-roadmap/scrum&beyond-roadmap.html"
---

# How we work as a team: pre-sprint meeting

The team held a pre-sprint meeting that combined an introduction to Scrum with the planning of the first iteration. This page records the working agreements that came out of it, so they do not have to be rediscovered later. It is a snapshot of the meeting, not a living agreement. The work is tracked as GitHub Issue #33.[^issue-33]

## Team roles

The team uses the three Scrum accountabilities. Names are not published; people are visible as repository contributors and as assignees on the project board.

- **Product Owner** owns the Product Backlog and its order.
- **Scrum Master** keeps the process running, collects the Daily updates, and helps remove blockers.
- **Developers** do the work and keep their tasks up to date.

## Weekly cadence

The team runs **one-week sprints**. The first iteration runs from 2026-12-06 to 2026-12-12. The report covers four delivery sprints, not three (see [Sprint 0 decisions and documentation scope](sprint-0-decisions.md)).

| When              | Event                           | What happens                                                                                                     |
| :---------------- | :------------------------------ | :--------------------------------------------------------------------------------------------------------------- |
| Start of the week | Sprint Planning                 | The team agrees on the Sprint Goal and selects the work for the week.                                            |
| Every day         | Daily update                    | Each person leaves a short comment under their active task: what moved forward and whether anything blocks them. |
| Every day, 07:00  | Daily collection                | The Scrum Master gathers the updates and checks the board.                                                       |
| Any time          | Backlog Refinement              | Anyone can add a Draft Issue or Issue to the Product Backlog.                                                    |
| Friday            | Sprint Review and Retrospective | The team reviews the increment and agrees on improvements that become tasks for the next sprint.                 |

The Sprint Goal is agreed at Planning and is the reference point for the Daily updates. Work is selected from the Product Backlog, not invented mid-sprint.

## Asynchronous Daily

The Daily is asynchronous because every team member studies part-time and has other commitments during the week. A fixed synchronous meeting would not fit the team's schedule.

- Team members report **the evening before or earlier than 07:00**.
- The report is a comment under the person's active task and covers progress plus blockers.
- At **07:00** the Scrum Master collects the information from the GitHub Project, issue comments, private messages, and any other available source.
- The Scrum Master closes the gaps and keeps an eye on the work. A blocker that cannot be resolved in the comment is escalated directly.

## Board conventions

The team uses the GitHub Project board.[^project-board] The field names, the WIP limits, the view catalog, and the iteration dates are kept in [GitHub Projects board model and views](github-projects-board.md), so a board change is recorded once and this agreement does not drift from it.

- Tasks are moved between columns as work progresses; the board is the shared source of truth for status.

## Learning roadmap

The team learns Scrum from two sources:

- **Ben Day's YouTube channel** for the overall Scrum and delivery material.[^benday-raw]
- **Ben Day's "Scrum with GitHub Projects" blog series** for the practical GitHub Projects workflow.[^benday-raw]

Both links are also captured in the repository as an immutable source. The visual roadmap shown at the meeting is kept in the repository as a raw asset.[^roadmap] The theory that the team does not need to relearn lives in [Processes](../../processes/README.md), especially the [Scrum module](../../processes/scrum/dictionary.md).

## Decisions and deferred items

- **Licenses:** the decision is deferred. The existing license documents stay in place, but the team has not formally confirmed them.
- **Film publication:** the film will be published globally only if it reaches a quality the team is happy with.
- **Team identity:** names are not published in the documentation. Team members appear as repository contributors and as assignees on issues.
- **GitHub Projects:** the team knows the platform at a basic level (board, tasks, columns, iterations). Deeper configuration is not part of this meeting record.
- **GitHub Pages and graph:** mentioned briefly, not described in detail.

## Related reading

- [Processes](../../processes/README.md): the team's process documentation.
- [Documenting](../../processes/documenting/documenting.md): where documentation belongs and how it is written.
- [Scrum dictionary](../../processes/scrum/dictionary.md): shared vocabulary.

The documentation is also published through GitHub Pages, where the graph view shows how the pages connect.

[^issue-33]: GitHub Issue #33, "document how we work as a team", <https://github.com/TR0U8L3-gif/bricks-and-sprints/issues/33>.

[^project-board]: Bricks & Sprints project board, <https://github.com/users/TR0U8L3-gif/projects/5>.

[^benday-raw]: Ben Day learning sources, `docs/projects/raw/raw-benday.md`.

[^roadmap]: Scrum & Beyond roadmap, `docs/projects/raw/scrum&beyond-roadmap/scrum&beyond-roadmap.html`.
