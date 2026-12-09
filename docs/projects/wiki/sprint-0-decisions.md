---
type: Reference
title: "Sprint 0 decisions and documentation scope"
description: "What Sprint 0 settled, what it rejected, and what was deferred to later sprints, so the team does not reopen settled questions."
generated:
  by: "opencode/deepseek-v4.1-flash-free"
  at: "2026-12-05T00:00:00Z"
verified:
  - { by: "human:TR0U8L3-gif", at: "2026-12-09T20:23:30Z" }
status: stable
tags: ["scrum", "sprint-0", "documentation", "decisions"]
stale_after: "2027-12-05"
sources:
  - id: "issue-33"
    title: "GitHub Issue #33: document how we work as a team"
    resource: "https://github.com/TR0U8L3-gif/bricks-and-sprints/issues/33"
  - id: "project-board"
    title: "Bricks & Sprints project board"
    resource: "https://github.com/users/TR0U8L3-gif/projects/5"
  - id: "documenting"
    title: "Documenting rules"
    resource: "git:@12f3975e5703de020629d5040655b45675a8e804:docs/processes/documenting/documenting.md"
  - id: "dor"
    title: "Definition of Ready and acceptance criteria"
    resource: "git:@12f3975e5703de020629d5040655b45675a8e804:docs/processes/scrum/definition-of-ready-and-acceptance-criteria/summary.md"
  - id: "dod"
    title: "Definition of Done and increment"
    resource: "git:@12f3975e5703de020629d5040655b45675a8e804:docs/processes/scrum/definition-of-done-and-increment/summary.md"
---

# Sprint 0 decisions and documentation scope

Sprint 0 was the setup sprint. This page records the decisions that still shape the project, including the options the team rejected, so later sessions do not reopen them.

## Settled

- **GitHub Issues are the Product Backlog.** The team does not maintain a second manual `product-backlog.md`. A duplicate backlog would drift from the board. The report's Product Backlog section is compiled from the issues at the end.
- **Sprint 0 does not need its own sprint file.** The report covers four delivery sprints; Sprint 0 is setup, not a delivery increment.
- **The documentation is 100% English.** The earlier plan for parallel Polish and English trees was dropped.[^documenting]
- **Folder names are `docs/projects` and `docs/products`.** The singular variants from the early plan were dropped.
- **Licenses live in `docs/projects/grimoire/licenses/` with a root `LICENSE.md`.** The earlier plan for `LICENSE-CODE.md` and `LICENSE-CONTENT.md` in the root was dropped.
- **The wiki rules live in `tools/agents/grimoire/`.** A separate `docs/project/wiki/AGENTS.md` was dropped.
- **Heavy media stays out of Git.** `.gitignore` blocks `*.mov`, `*.mp4`, and `*.wav`; `src/assets/` keeps lightweight previews only.
- **The repository is public.** Names stay out of the public documentation; team members appear as contributors and assignees.

## Moved to Sprint 1

- **Issue templates** are not a separate `dor-dod.md` document. DoR and DoD become fields in the issue template.[^dor][^dod]
- **`github-workflow`** (branch and pull request rules) is a Sprint 1 task, not a Sprint 0 document.
- **Custom labels** (`blocker`, `change`, work types) are still missing and belong with the repository improvement work.

## Deferred

- **FDLC (Film Development Life Cycle)** was dropped. The team does not maintain a separate FDLC document.
- **README** stays minimal until the end of the project. After the report is submitted, it is edited and shortened into the public `README.md`.
- **GitHub About** (description, website link, topics) is optional and was ignored for now. Topics are tags such as `scrum`, `agile`, `bricks`, `stop-motion`, and `university-project`; they do not affect the project or the report.
- **Production photos** are deferred. The current evidence phase uses GitHub Project screenshots only.

## Report scope

- The report covers **four sprints**, not three. The course template lists three; the team has consent for four.
- **Scrum practices are described once** in a shared chapter. Each sprint lists the practices used and what changed.
- **Names appear only in the Moodle report.** The public repository and the sprint packs use roles only.
- **The report becomes `README.md`** at the end, in a shortened public version.

## Why this page exists

Most of these decisions are visible in the repository as an absence: no FDLC file, no manual backlog, no bilingual tree. The absence is easy to misread as an oversight. This page records the intent and the rejected alternatives.[^issue-33][^project-board]

[^issue-33]: GitHub Issue #33, "document how we work as a team", <https://github.com/TR0U8L3-gif/bricks-and-sprints/issues/33>.

[^project-board]: Bricks & Sprints project board, <https://github.com/users/TR0U8L3-gif/projects/5>.

[^documenting]: Documenting rules, `docs/processes/documenting/documenting.md`.

[^dor]: Definition of Ready and acceptance criteria, `docs/processes/scrum/definition-of-ready-and-acceptance-criteria/summary.md`.

[^dod]: Definition of Done and increment, `docs/processes/scrum/definition-of-done-and-increment/summary.md`.
