# Sprints in GitHub Projects

Full text: [Sprints in GitHub Projects](sprints-in-github-projects.md)

A Sprint is a fixed-length container of one month or less. In Sprint Planning the team agrees why the Sprint matters (the Sprint Goal), what it will deliver, and how. The Developers then keep the Sprint Backlog up to date and inspect it every day in the Daily Scrum (Scrum Guide 2020). This topic shows how to run that cycle in GitHub Projects: iterations for Sprints, Task sub-issues for the plan, and two saved board views for the Daily Scrum and the Product Owner.

## Key takeaways

- Sprint = Iteration field. The `iteration:@current` filter always shows the sprint that contains today.
- Ben Day: planning answers _what_ (features) and _how_ (tasks). Inside the sprint, track task status, not feature status.
- Gotcha: sub-issues don't inherit the parent's iteration. Fill it down, or the tasks vanish from the board.
- The task board is `iteration:@current type:Task`, sliced by Parent issue. The PO's board is `iteration:@current type:Feature`.
- On tasks, Estimate means hours _remaining_. Filter by type before reading any total.
- Walk the board in the Daily Scrum, with a WIP limit of 1 on features in progress.
