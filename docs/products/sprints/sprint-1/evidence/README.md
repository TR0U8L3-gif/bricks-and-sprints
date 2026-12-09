# Sprint 1 evidence

Evidence is captured at the moment it exists. GitHub Projects keeps no history of the board, so the screenshots below are the only record of the views during Sprint 1.

## Pre sprint start - created issues

Snapshot of [bricks and sprints project](https://github.com/users/TR0U8L3-gif/projects/5) taken on 2026-12-05, filtered to `Iteration 1` and items without a parent issue. Every remaining item in the iteration is a Task linked to one of the features below.

|  Nr | Title                                                                                                                                   | Sub issues                           | Type    | Priority |
| --: | --------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------ | ------- | -------- |
|  #5 | [Onboarding zespołu i test pracy w GitHub](https://github.com/TR0U8L3-gif/bricks-and-sprints/issues/5)                                  | 7: #6, #7, #8, #9, #10, #11, #12     | Feature | P0       |
| #14 | [Wizja produktu i przemyślenia po zapoznaniu się z artykułem Agile Parrot](https://github.com/TR0U8L3-gif/bricks-and-sprints/issues/14) | 7: #15, #16, #17, #18, #19, #20, #21 | Feature | P1       |
| #22 | [Prace nad usprawnieniem Repozytorium i Projektu w Github](https://github.com/TR0U8L3-gif/bricks-and-sprints/issues/22)                 | 4: #1, #3, #4, #33                   | Feature | P2       |
| #23 | [Przygotowanie podwalin pod stworzenie filmu poklatkowego z klocków](https://github.com/TR0U8L3-gif/bricks-and-sprints/issues/23)       | 6: #24, #25, #26, #27, #29, #30      | Feature | P2       |

Sub issues per feature:

- #5 Onboarding zespołu i test pracy w GitHub: #6, #7, #8, #9, #10, #11, #12 (Nauka i zapoznanie z Git, Github, Agile i Scrum)
- #14 Wizja produktu i przemyślenia po zapoznaniu się z artykułem Agile Parrot: #15, #16, #17, #18, #19, #20, #21 (Wizja własnego Lego Scrum)
- #22 Prace nad usprawnieniem Repozytorium i Projektu w Github: #1 (widoki tablicy), #3 (GitHub Actions dla dokumentacji), #4 (issue template), #33 (notatka "jak pracujemy jako zespół")
- #23 Przygotowanie podwalin pod stworzenie filmu poklatkowego z klocków: #24, #25, #26 (plan scenariusza), #27 (oprogramowanie do montażu), #29 (oprogramowanie do nagrania głosu), #30 (urządzenie do zdjęć)

## Board snapshot 2026-12-09

Six views of the shared project were captured three days into the sprint. The file names below are exactly the names stored in the repository; the batch skips number 6, so `github.com_users_TR0U8L3-gif_projects_5_views_6.png` does not exist and was never part of the evidence.

| View                   | File                                                  | Filter                                                | Items |
| :--------------------- | :---------------------------------------------------- | :---------------------------------------------------- | :---- |
| Backlog                | `github.com_users_TR0U8L3-gif_projects_5_views_1.png` | none                                                  | 33    |
| Team Board             | `github.com_users_TR0U8L3-gif_projects_5_views_2.png` | none                                                  | 33    |
| Team Current iteration | `github.com_users_TR0U8L3-gif_projects_5_views_3.png` | `iteration:@current -status:ideas`                    | 28    |
| Roadmap                | `github.com_users_TR0U8L3-gif_projects_5_views_4.png` | `has:iteration`                                       | 28    |
| My items               | `github.com_users_TR0U8L3-gif_projects_5_views_5.png` | `assignee:@me -status:ideas iteration:@current,@next` | 3     |
| My board               | `github.com_users_TR0U8L3-gif_projects_5_views_7.png` | `assignee:@me -status:ideas iteration:@current`       | 9     |

### Backlog

File: `github.com_users_TR0U8L3-gif_projects_5_views_1.png`

![Backlog view with all 33 items grouped by parent Feature](github.com_users_TR0U8L3-gif_projects_5_views_1.png)

The table holds all 33 items: 4 Feature, 24 Task, and 5 with no type. `Estimate` is empty on every row, and sub-issue progress shows `2/7`, `0/7`, `1/4`, and `1/6` for the four Features.

### Team Board

File: `github.com_users_TR0U8L3-gif_projects_5_views_2.png`

![Team Board with Status columns and Priority rows](github.com_users_TR0U8L3-gif_projects_5_views_2.png)

Columns are `Status`, rows are `Priority`. The counters read Ideas 4, Todo 19/30, In progress 6/7, Done 4, so the whole board adds up to 33 items and both WIP limits hold.

### Team Current iteration

File: `github.com_users_TR0U8L3-gif_projects_5_views_3.png`

![Team Current iteration board with 28 items](github.com_users_TR0U8L3-gif_projects_5_views_3.png)

The filter returns 28 items: Todo 18/35, In progress 6/21, Done 4. `Ideas` is excluded by the filter, and the view sets its own looser limits than the Team Board.

### Roadmap

File: `github.com_users_TR0U8L3-gif_projects_5_views_4.png`

![Roadmap with Iteration 1, Iteration 2 and the holiday break](github.com_users_TR0U8L3-gif_projects_5_views_4.png)

Iteration 1 is marked Sun Dec 6 to Sat Dec 12, Iteration 2 starts Dec 13, and the break starts Dec 20. Features and Tasks are grouped and sorted by iteration.

### My items

File: `github.com_users_TR0U8L3-gif_projects_5_views_5.png`

![My items table filtered to the current and next sprint](github.com_users_TR0U8L3-gif_projects_5_views_5.png)

The personal list shows 3 items, all `In progress`, for the current and the next iteration.

### My board

File: `github.com_users_TR0U8L3-gif_projects_5_views_7.png`

![My board kanban for the current sprint](github.com_users_TR0U8L3-gif_projects_5_views_7.png)

The personal kanban shows 9 items: Todo 3, In progress 4, Done 2.

## What the snapshot proves

- The board has 33 items and the running iteration holds 28 of them. `Ideas` stays out of sprint views, as designed.
- Sprint 1 runs Sunday 2026-12-06 to Saturday 2026-12-12, and the holiday break starts 2026-12-20.
- `Estimate` is empty everywhere, which matches the decision to count tasks instead of Story Points.
- WIP limits are per view: Team Board has Todo 30 and In progress 7, the sprint view has 35 and 21.
- Five items have no type, so one sprint view without a `type:` filter is kept and the report states that the count mixes Features and Tasks.
- Done on 2026-12-09: #7, #8, #27, and #33. The Overview feature #5 has 2 of 7 sub-issues closed.

## Daily notes

Pending. Each daily update is a comment under the person's active issue, and the Scrum Master collects them at 07:00; the collected notes go here.

## Sprint Review and Retrospective notes

Pending. Both happen on Friday, or on Saturday when Friday is impossible, and the notes are written straight after.

## Burn up chart

Pending. GitHub Projects offers a Burn up chart, not a burndown; the Open series is the remaining work. Capture it at sprint close and store it here as `sprint-1-burn-up-end-2026-12-12.png`.
