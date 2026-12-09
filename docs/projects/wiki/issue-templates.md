---
type: Reference
title: "Issue templates: features, tasks, and bugs"
description: "When to use each issue form, what it sets automatically, and which planning fields still belong on the GitHub Project board."
generated:
  by: "opencode/deepseek-v4.1-flash-free"
  at: "2026-12-09T23:10:00Z"
sources:
  - id: issue-4
    resource: "https://github.com/TR0U8L3-gif/bricks-and-sprints/issues/4"
  - id: issue-22
    resource: "https://github.com/TR0U8L3-gif/bricks-and-sprints/issues/22"
  - id: forms-docs
    resource: "https://docs.github.com/en/communities/using-templates-to-encourage-useful-issues-and-pull-requests/syntax-for-issue-forms"
  - id: dictionary
    resource: "https://github.com/TR0U8L3-gif/bricks-and-sprints/blob/main/docs/processes/scrum/dictionary.md"
  - id: project-board
    resource: "https://github.com/users/TR0U8L3-gif/projects/5"
tags:
  - github
  - issue-templates
  - scrum
status: draft
stale_after: "2027-06-01"
---

# Issue templates: features, tasks, and bugs

The repository defines three YAML issue forms in `.github/ISSUE_TEMPLATE/`: Feature, Task, and Bug. They were added for Issue #4 to give every new issue a consistent shape without turning issue creation into a process gate.[^issue-4]

The forms collect the description and set the issue type, the project, and one label. Planning fields stay on the GitHub Project board, which remains the single source of truth for `Priority`, `Iteration`, `Parent issue`, and `Status`.[^project-board]

## Which form to use

| Form                                                                                                        | Use when                                                                     | Issue type | Label         | Adds to project |
| :---------------------------------------------------------------------------------------------------------- | :--------------------------------------------------------------------------- | :--------- | :------------ | :-------------- |
| [Feature](https://github.com/TR0U8L3-gif/bricks-and-sprints/blob/main/.github/ISSUE_TEMPLATE/1-feature.yml) | A requirement or user story that delivers value and will be split into Tasks | Feature    | `enhancement` | #5              |
| [Task](https://github.com/TR0U8L3-gif/bricks-and-sprints/blob/main/.github/ISSUE_TEMPLATE/2-task.yml)       | A person-sized piece of work under one Feature                               | Task       | none          | #5              |
| [Bug](https://github.com/TR0U8L3-gif/bricks-and-sprints/blob/main/.github/ISSUE_TEMPLATE/3-bug.yml)         | Something is broken or does not work as expected                             | Bug        | `bug`         | #5              |

An unrefined idea does not need a Feature form. It belongs in the `Ideas` column as a draft issue, and it becomes a Feature when the team refines it.

There is no dedicated form for the Epic type or for a change request. The Epic type stays available for a rare grouping item created by a maintainer, and a change is captured as a Feature or Task. The planned `change` label from Issue #22 will mark it once custom labels exist.[^issue-22]

## What the forms set automatically

- **Issue type:** Feature, Task, or Bug, matching the form.
- **Project:** the issue is added to project #5.
- **Label:** `enhancement` for Feature and `bug` for Bug. Task has no default label.

Nothing else is automatic. After creating the issue, set the planning fields on the board:

- `Priority` (P0, P1, P2),
- `Iteration` (the current sprint),
- `Parent issue` (the Feature for a Task, the Epic for a Feature),
- `Status` (start in `Todo`, or `Ideas` for an unrefined item).

A Task should also be added as a sub-issue of its parent Feature. The `Parent Feature` field in the form is only a text record of the issue number; the board field and the sub-issue link are the live relationships.

## Fields

### Feature

| Field               | Required | Purpose                                                          |
| :------------------ | :------- | :--------------------------------------------------------------- |
| User story          | yes      | The need in the `As a ..., I want ..., so that ...` format       |
| Problem and context | yes      | Why the Feature exists and why it matters now                    |
| Acceptance criteria | yes      | Observable conditions the Product Owner will accept              |
| Out of scope        | no       | What the Feature deliberately does not cover                     |
| Parent Epic         | no       | Issue number of the parent Epic, if any                          |
| Dependencies        | no       | Scenarios, assets, decisions, or issues that must be ready first |
| Links and evidence  | no       | References, designs, and files                                   |

### Task

| Field                         | Required | Purpose                                                          |
| :---------------------------- | :------- | :--------------------------------------------------------------- |
| What needs to be done and why | yes      | The outcome, not a list of activities                            |
| Work area                     | no       | Free-text category such as Staging and shooting or Documentation |
| Acceptance criteria           | yes      | Observable conditions that mean the Task is complete             |
| Parent Feature                | no       | Issue number of the parent Feature                               |
| Dependencies                  | no       | What must be ready before the Task starts                        |
| Links and evidence            | no       | Screenshots, files, commits, and references                      |

### Bug

| Field              | Required | Purpose                                                 |
| :----------------- | :------- | :------------------------------------------------------ |
| What happens       | yes      | The current, incorrect behaviour                        |
| What should happen | yes      | The expected behaviour                                  |
| Steps to reproduce | yes      | Numbered steps, at least 20 characters                  |
| Area or component  | no       | Free-text area such as Documentation or GitHub Projects |
| Environment        | no       | Operating system, browser, tool, or commit              |
| Evidence           | no       | Screenshots, logs, and links                            |
| Additional context | no       | Anything else that helps explain or fix the problem     |

## Design decisions

### No title prefixes

Issue types render as a badge for every type, so a prefix such as `[Bug]:` would duplicate the badge and make titles inconsistent. All forms leave the title empty.

### Work area is free text

GitHub issue forms offer either a fixed dropdown or a plain text input, with no creatable combobox. A fixed list would block new categories, so `Work area` and `Area or component` are optional text inputs. Examples in the field description keep the vocabulary consistent without enforcing it.

### No DoR and DoD checklists

The Definition of Ready and the Definition of Done are process-level practices, not issue creation gates. The Scrum dictionary describes DoR as a refinement checklist and warns against turning it into an exhaustive gate.[^dictionary] The forms therefore keep acceptance criteria, which are specific to the item, and leave DoR and DoD in the process documentation.

### Only existing labels

The custom labels planned in Issue #22 are not created yet. GitHub silently drops a label that does not exist, so the forms use only the default `enhancement` and `bug` labels. Template labels can be expanded after #22 without changing the form structure.[^issue-22]

### No duplicated board fields

`Priority`, `Iteration`, `Estimate`, and `Parent issue` are project fields, not issue fields. Copying them into the issue body would create two sources of truth that drift. The form introduction points to the board instead.

## Operational notes

- Issue forms are read from the default branch, so a change is visible only after it is merged.
- The `type:` key requires the issue type to exist and stay enabled. Task, Bug, Feature, and Epic are enabled on 2026-12-09. Renaming a type breaks the match.
- The `projects:` key adds the issue to project #5, but the author needs write access to that project. If an item does not appear, enable the project auto-add workflow as a fallback.
- Required field validation works only in public repositories. The repository is public on 2026-12-09.[^forms-docs]
- `config.yml` disables blank issues for contributors and adds a link to this wiki. Maintainers still see the blank issue option.

## Related

- [GitHub Projects board model and views](github-projects-board.md): field semantics and the view catalog the forms feed.
- [GitHub Projects board pitfalls](github-projects-board-pitfalls.md): traps around untyped issues and parent links.
- [Scrum dictionary](../../processes/scrum/dictionary.md): DoR, DoD, and acceptance criteria definitions.
- [Documenting](../../processes/documenting/documenting.md): where documentation belongs.

[^issue-4]: Issue #4, "Analiza i stworzenie issue template", <https://github.com/TR0U8L3-gif/bricks-and-sprints/issues/4>.

[^issue-22]: Issue #22, "Prace nad usprawnieniem Repozytorium i Projektu w Github", <https://github.com/TR0U8L3-gif/bricks-and-sprints/issues/22>.

[^forms-docs]: GitHub Docs, "Syntax for issue forms", <https://docs.github.com/en/communities/using-templates-to-encourage-useful-issues-and-pull-requests/syntax-for-issue-forms>.

[^dictionary]: Scrum dictionary, Definition of Ready and Definition of Done sections, `docs/processes/scrum/dictionary.md`.

[^project-board]: GitHub Project #5, "bricks and sprints project", <https://github.com/users/TR0U8L3-gif/projects/5>.
