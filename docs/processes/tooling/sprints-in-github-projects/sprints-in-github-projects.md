# Sprints in GitHub Projects

The backlog is ordered and typed ([Backlog in GitHub Projects](../../tooling/backlog-in-github-projects/backlog-in-github-projects.md)). Now it's time to run Sprints: plan one, track it day by day, and close it out. This topic recaps the Scrum rules from [The Sprint and Scrum Events](../../scrum/the-sprint-and-scrum-events/the-sprint-and-scrum-events.md), then gives Ben Day's concrete GitHub Projects setup for each step.

## The essentials

- **The Sprint.** _Scrum Guide 2020:_ a fixed-length event of one month or less. A new Sprint starts right after the previous one ends.
- **Sprint Planning** (_Scrum Guide 2020_, at most 8 hours for a one-month Sprint) covers three topics: **why** the Sprint is valuable (the Sprint Goal), **what** can be Done, and **how** the work will get done. Developers often break items into work of one day or less.
- **Sprint Backlog.** _Scrum Guide 2020:_ the Sprint Goal plus the selected items plus the plan. It belongs to the Developers and gets updated throughout the Sprint as they learn more.
- **Daily Scrum.** _Scrum Guide 2020:_ 15 minutes for the Developers to inspect progress toward the Sprint Goal and adapt the plan. The 2020 Guide dropped the classic three questions.
- Tasks, hours and story points are _common practice_, not Scrum Guide requirements.

| Scrum                 | GitHub Projects                                                                                      |
| --------------------- | ---------------------------------------------------------------------------------------------------- |
| Sprint                | Iteration (Settings -> Fields -> Iteration)                                                          |
| Sprint Goal           | No built-in field. _Suggestion, not from Ben:_ put it in the iteration's title or the project README |
| Selected items (what) | Features with the current iteration set                                                              |
| Plan (how)            | **Task** sub-issues, also set to the iteration                                                       |
| Daily inspection      | Current iteration task board                                                                         |

## Ben Day's take

**What and how (Part 5, 2026).** Sprint Planning answers what (features) and how (tasks). Once you're inside the sprint, you track task status, not requirement status. A feature is done when its tasks are done. Story points can go in Estimate, but he prefers throughput and Monte Carlo forecasting ([Forecasting and Service Level Expectations](../../delivery-and-flow/forecasting-and-service-level-expectations/forecasting-and-service-level-expectations.md)).

**The missing sub-issues.** Sub-issues don't inherit the parent's iteration, so tasks disappear from the sprint board. A whole 2025 demo is about finding them. It also uses estimates to spot an over-full sprint and remove work.

**The board is the status (Part 6).** In the sprint, the board shows tasks, and features become context in a side panel. Hours on tasks are a best guess of _remaining_ work, not a commitment.

**Two kinds of status (Part 7).** Task status is for the Developers and feature status is for the PO, and each gets its own view. A WIP limit of 1 on features in progress makes the team swarm on one requirement. He calls the red counter a warning, not a wall. He mostly doesn't assign tasks, pointing to his 2016 post "Don't Lick the Cookie".

**2025 demos.** Sprint Planning Overview, Creating Iterations, Add User Stories to the Sprint, Creating Tasks using Sub-Issues, and a Daily Scrum demo. The Daily Scrum demo frames the meeting as situational awareness, with the PO marking items in progress while Developers update tasks and remaining work. _These are known mainly from short descriptions and chapter lists._

## In practice

### One-time setup

1. **Iterations:** Settings -> Fields -> Iteration. GitHub creates three two-week iterations. Check the length under "More options", rename "Iteration" to "Iteration 1", and use "Add iteration" to continue.
2. **Task board view.** Open the Current iteration view, set the filter to `iteration:@current type:Task`, choose **View -> Slice by -> Parent issue**, and show **Estimate** (and Assignees) on cards via View -> Fields. **Save.** Remove the Todo WIP limit here.
3. **Feature board view.** Duplicate the Board tab, rename it **Board (Current)**, filter `iteration:@current type:Feature`, set **In progress -> Set limit -> 1**, and save.
4. **Show hierarchy.** If parents won't expand, turn on **Show hierarchy** in the View menu.

### Sprint Planning (whole Scrum Team)

1. In the Backlog, filter `type:Feature` and have the last ordering conversation by dragging rows.
2. Agree on the Sprint Goal and write it where everyone will see it.
3. Set the current iteration on the top features, using the side panel or the **fill handle**.
4. If you use points, read the Estimate total in the column header and compare it with recent sprints. Remove work _now_ if the sprint is over-full.
5. On each feature, **Create sub-issue** (type Task), ticking "Create more sub-issues".
6. **Expand each feature in the backlog and fill the Iteration down onto its tasks.** Then open the task board and check every task is visible.
7. Enter task hours in bulk: switch the task board's layout to Table, fill down, switch back, and **discard** the layout change.

### Daily Scrum (Developers)

- **Walk the board,** not the people. Drag tasks to In progress, update hours remaining, and move finished tasks to Done and set their hours to 0 by hand.
- Check the feature board. Is more than one feature in progress? Can the team swarm instead?
- Edit values inside the item panel. Clicking a value on a card adds a filter instead of editing it.
- Need assignees? Filter `no:assignee`, use "Assign yourself", or slice by Assignees.

### End of the Sprint

- Mark features Done when all their tasks are done _and_ they meet the Definition of Done.
- Move unfinished items to the next iteration on purpose, after a conversation. GitHub added a bulk move in 2026 ([Reporting and Tool Choice](../../tooling/reporting-and-tool-choice/reporting-and-tool-choice.md)).

## Pitfalls

- **Invisible tasks.** Always fill the iteration down onto sub-issues.
- **Mixed totals.** Estimate holds points on features and hours on tasks. Filter by type before summing.
- **Done cards with hours left.** Moving a card to Done doesn't zero its hours.
- **Ignored WIP limits.** They only turn red and don't block anything.
- **No Sprint Goal.** The tool has no field for it, so it's easy to forget. The Sprint Backlog then becomes just a list.
- **Velocity as a target.** Treat it as an observation.

## Further reading

- [GitHub Projects in 2026, Part 5](https://www.benday.com/blog/github-projects-2026-part-5-sprint-planning-with-iterations-and-sub-issues)
- [GitHub Projects in 2026, Part 6](https://www.benday.com/blog/github-projects-2026-part-6-tracking-the-sprint-task-board-hours-and-progress)
- [GitHub Projects in 2026, Part 7](https://www.benday.com/blog/github-projects-2026-part-7-standup-with-wip-limits-walking-the-board-and-assignees)
- [Sprint Planning Overview](https://www.benday.com/blog/scrum-with-github-projects-sprint-planning-overview)
- [Sprint Planning & Creating Iterations](https://www.benday.com/blog/scrum-with-github-projects-sprint-planning-creating)
- [Add User Stories to the Sprint](https://www.benday.com/blog/scrum-with-github-projects-sprint-planning-add-user-stories)
- [Creating Tasks using Sub-Issues](https://www.benday.com/blog/scrum-with-github-projects-sprint-planning-creating-tasks)
- [The Case of the Missing Sub-Issues](https://www.benday.com/blog/scrum-with-github-projects-sprint-planning-the-case-of-the)
- [The Daily Scrum (Demo)](https://www.benday.com/blog/scrum-with-github-projects-the-daily-scrum-demo)
- [Scrum: Don't Lick the Cookie (2016)](https://www.benday.com/2016/10/21/scrum-dont-lick-the-cookie/)
- [The Scrum Guide 2020](https://scrumguides.org/scrum-guide.html)

## Videos

- [Scrum with GitHub Projects: Sprint Planning Overview](https://www.youtube.com/watch?v=0DlxTwLzETI) (5:00)
- [Scrum with GitHub Projects: Sprint Planning & Creating Iterations (Demo)](https://www.youtube.com/watch?v=rtoruU-byHY) (3:33)
- [Scrum with GitHub Projects: Sprint Planning - Add User Stories to the Sprint (Demo)](https://www.youtube.com/watch?v=-uL6Z7Z3y6o) (3:54)
- [Scrum with GitHub Projects: Sprint Planning - Creating Tasks using Sub-Issues (Demo)](https://www.youtube.com/watch?v=9zHq1nO3i9c) (4:43)
- [GitHub Projects in 2026, Part 5: Sprint Planning with Iterations and Sub-Issues](https://www.youtube.com/watch?v=VDJu-co5agE) (10:54)
- [Scrum with GitHub Projects: Sprint Planning - The Case of the Missing Sub-Issues (Demo)](https://www.youtube.com/watch?v=mTD3qjqP5Jo) (11:42)
- [GitHub Projects in 2026, Part 6: Tracking the Sprint with a Task Board, Hours and Progress](https://www.youtube.com/watch?v=9Ipo67geHnM) (8:51)
- [GitHub Projects in 2026, Part 7: Standup with WIP Limits, Walking the Board and Assignees](https://www.youtube.com/watch?v=ziEaxOiPv4U) (14:18)
- [Scrum with GitHub Projects: The Daily Scrum (Demo)](https://www.youtube.com/watch?v=5uZ0FdNsdUQ) (13:57)

_The four short 2025 Sprint Planning demos are known only from one- or two-line descriptions._

### Related videos

- ["Scrum Has Too Many Meetings." So Stop Doing Them.](https://www.youtube.com/watch?v=Zcn1avMFqTs) (9:18) - see [The Sprint & Scrum Events](../../scrum/the-sprint-and-scrum-events/the-sprint-and-scrum-events.md)
- [When Will It Be Done? | Monte Carlo Forecasting Explained](https://www.youtube.com/watch?v=wks_Rzh2i-U) (2:04) - see [Forecasting and Service Level Expectations](../../delivery-and-flow/forecasting-and-service-level-expectations/forecasting-and-service-level-expectations.md)
