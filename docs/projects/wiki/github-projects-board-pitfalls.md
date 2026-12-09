---
type: Pitfall
title: "GitHub Projects board pitfalls"
description: "Symptoms of the traps the Bricks & Sprints board already produced, with the cause and the fix for each."
generated:
  by: "opencode/deepseek-v4.1-flash-free"
  at: "2026-12-09T18:07:18Z"
verified:
  - { by: "human:TR0U8L3-gif", at: "2026-12-09T20:23:30Z" }
sources:
  - id: project
    resource: "https://github.com/users/TR0U8L3-gif/projects/5"
  - id: board-docs
    resource: "https://docs.github.com/en/issues/planning-and-tracking-with-projects/customizing-views-in-your-project/customizing-the-board-layout"
  - id: filter-docs
    resource: "https://docs.github.com/en/issues/planning-and-tracking-with-projects/customizing-views-in-your-project/filtering-projects"
tags:
  - github-projects
  - scrum
  - pitfall
status: stable
---

# GitHub Projects board pitfalls

Every entry below is named after what a person sees, not after the setting that caused it. The board is project #5[^project]; the platform rules come from the GitHub documentation[^board-docs][^filter-docs].

Three entries describe deliberate configuration rather than defects: the empty `Estimate`, the unfiltered `Backlog`, and the holiday gap. They stay here because each one looks like a bug from outside. The reasons behind them live in [GitHub Projects board model and views](github-projects-board.md).

## The current iteration board goes empty for two weeks

**Symptom.** Between 2026-12-20 and 2027-01-02 the `Team Current iteration` and `My board` views show no items, and `My items` only shows the next sprint.

**Cause.** The iteration schedule has a holiday gap: Iteration 2 ends 2026-12-19 and Iteration 3 starts 2027-01-03. The `iteration:@current` keyword resolves to no iteration, so every view that depends on it is empty.

**Do.** Treat the gap as planned and say so before someone reports a broken board. If an empty sprint view is unacceptable, add an iteration named `Holiday break` that covers the gap.

## A parent-issue filter hides items without an error

**Symptom.** A view returns nothing, or fewer items than expected, and the filter looks reasonable at a glance.

**Cause.** The `parent-issue:` qualifier expects `OWNER/REPO#NUMBER`[^filter-docs]. A malformed qualifier does not always produce a visible error, so the view can silently misrepresent the sprint.

**Do.** Use a complete qualifier such as `parent-issue:TR0U8L3-gif/bricks-and-sprints#14`, or drop the qualifier. The change can be made in the view options in the UI, or through `updateProjectV2View` when the `gh` token has the `project` scope. Until then, verify the view by comparing its item count with an unfiltered check of the current iteration.

**Status.** Fixed on 2026-12-09: the `Team Current iteration` filter is now `iteration:@current -status:ideas`, and the view returns 28 items. The entry stays because the qualifier is typed by hand and can come back.

## Sprint totals count Features and Tasks twice

**Symptom.** The current iteration view shows 28 items on 2026-12-09, while the board holds 24 Tasks and 4 Features, and 5 items have no type. The sprint looks larger than the work it contains.

**Cause.** The filter is `iteration:@current -status:ideas` with no type restriction, and a Feature carries the iteration alongside its Tasks.

**Do.** The team decided on 2026-12-09 to keep one sprint view and to say in the report that its count mixes Features and Tasks (recorded in [GitHub Projects board model and views](github-projects-board.md)). Do not add `type:Task` to fix the number: 5 items have no type and would disappear without warning.

## The backlog shows finished work

**Symptom.** The Product Backlog screenshot contains Done items and items that are already in the sprint, and the order does not mean anything.

**Cause.** `Backlog` has no filter and is sorted by Status, so it is an audit table, not an ordered product backlog.

**Do.** For the report, filter `-status:Done`. The order still comes from dragging rows, because GitHub does not expose row order through the API; it cannot be set by a script.

## Estimate is empty, so capacity cannot be summed

**Symptom.** Group headers show no point total and sprint plans cannot be compared numerically.

**Cause.** The team counts tasks instead of Story Points, by decision on 2026-12-05.

**Do.** Do not read the empty `Estimate` as missing data. Use task counts, and reach for `Estimate` only if the team switches to points; then fill Features, not Tasks.

## New iterations start on Monday while the sprint starts on Sunday

**Symptom.** A newly created iteration covers Monday to Sunday and shifts every planned date by one day.

**Cause.** The Iteration field is configured with a 7-day duration and Monday as the start day, but the existing iterations run Sunday to Saturday.

**Do.** Align the field setting before creating the next iteration, or create iterations with explicit dates and check them against the sprint pack.

## Grouping by Parent issue is not offered on a board

**Symptom.** The `Group by` menu has no `Parent issue`, and columns cannot be set to it.

**Cause.** Board columns accept only single select or iteration fields; `Parent issue` is system metadata[^board-docs].

**Do.** Use `Slice by -> Parent issue`, or a table layout grouped by `Parent issue`. Do not plan a board that depends on parent columns.

## Related

- [GitHub Projects board model and views](github-projects-board.md): fields, views, and iteration dates that these symptoms refer to.

[^project]: GitHub Project #5, "bricks and sprints project", read through the GraphQL API on 2026-12-09, <https://github.com/users/TR0U8L3-gif/projects/5>.

[^board-docs]: GitHub Docs, "Customizing the board layout", <https://docs.github.com/en/issues/planning-and-tracking-with-projects/customizing-views-in-your-project/customizing-the-board-layout>.

[^filter-docs]: GitHub Docs, "Filtering projects: filtering by parent issue", <https://docs.github.com/en/issues/planning-and-tracking-with-projects/customizing-views-in-your-project/filtering-projects>.
