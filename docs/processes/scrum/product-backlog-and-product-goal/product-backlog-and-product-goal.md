# Product Backlog and Product Goal

If you want to know what a Scrum Team will work on next, the answer should be in one place: the Product Backlog. And if you want to know _why_, the answer should be the Product Goal. Together they turn a stream of requests into a direction.

## The essentials

**The Product Backlog (Scrum Guide 2020).** An emergent, ordered list of what is needed to improve the product. It is the single source of work undertaken by the Scrum Team. "Emergent" means it changes as you learn; "ordered" means items are in a sequence, not just tagged high/medium/low.

**The Product Goal (Scrum Guide 2020).** The commitment for the Product Backlog. It describes a future state of the product that the team can plan against. It lives in the Product Backlog, and the rest of the backlog emerges to define what will fulfill it. The Product Goal is the team's long-term objective: they must fulfill (or abandon) one before taking on the next.

**Refinement (Scrum Guide 2020).** Product Backlog refinement is the act of breaking down and further defining items into smaller, more precise ones. It is an ongoing activity that adds detail such as a description, order and size. The Developers who will do the work are responsible for sizing. Items that can be done by the team within one Sprint are considered ready for selection in Sprint Planning; they usually reach that state through refinement.

**Who does what (Scrum Guide 2020).** The Product Owner is accountable for the backlog: its content, its order and its transparency. The Developers help refine and size items. Stakeholders influence the backlog by convincing the Product Owner.

**Common practices (widely accepted, not in the Guide).** Many teams keep the top of the backlog detailed and the bottom rough; split large items into smaller ones as they rise; and review the backlog regularly to delete items nobody will build. Backlog items are often written as user stories (see [User Stories and Requirements](../../scrum/user-stories-and-requirements/user-stories-and-requirements.md)), but the Guide doesn't require any format.

## Ben Day's take

**One list.** In his Quick Start video Ben's first essential is "have a list": one source of truth, in whatever tool you like (Azure DevOps, GitHub, Jira, Trello, a spreadsheet). His rule is that if it's not on the list, it doesn't exist, because you can't prioritize or negotiate without visible evidence.

**Order, no ties.** His second essential is to prioritize ruthlessly. Order the list instead of categorizing it. If three items are "equally important", ask which one you'd do if you could only do one. One person owns the order. In his forecasting material he adds a practical reason: Monte Carlo forecasts of "when will it be done?" depend on the backlog's order.

**The list is a negotiation, not a to-do list.** In TPM #1 and #2 he calls the requirements list "the conversation about the work, made visible". When someone pushes in a new item, ask "help me figure out what we bump."

**Keep it alive and small.** He sorts what belongs on the list into four states: Ready, Refined, Accepted and Vision. Keep 3-6 months of vision runway, and prune hard: a 400-item backlog isn't a list, it's a graveyard. In "Scrum Has Too Many Meetings" he warns that skipping refinement leads to a "moldy backlog" and requirement debates in the middle of implementation.

**A pile isn't a backlog.** In GitHub Projects in 2026 Part 4 he shows a 33-item backlog with no structure and explains that until you can tell requirements from bugs from chores, "what will we work on?" has no good answer. He uses three types: Feature (a requirement), Task (work that turns a feature into done software) and Bug (a problem report that needs triage). Bugs can inspire features, but they shouldn't be features.

**Requirements on the backlog, tasks in the Sprint.** In Parts 5-6 he plans _features_ in Sprint Planning and only then breaks them into tasks; once inside the Sprint, the team tracks task status while the PO watches feature status. His Short "Is Your Backlog Too 'Task-y'?" points at the same smell. _Only the Short's title is known in these notes._

**Things that never end.** In TPM #6 his "End Test" says that if something never ends (security, UX, admin), it's a category or tag, not a backlog item.

**One team, many bosses.** In "One Team with 5 Bosses" he describes teams whose real backlog is split across several stakeholders and tools: each boss saw two or three items, while the team actually had 93. The fix starts with one screen that shows everything the team has been asked to do.

His Short "Stop Reacting, Start Delivering: What is a Backlog?" introduces the idea in under two minutes. _Only the title is known in these notes, not the content._

## In practice

- **Product Owner:** write the Product Goal in one or two sentences and put it at the top of the backlog. Check each new item against it.
- **Consolidate every intake channel** (email, chat, other tools) into the one backlog.
- **Order the top 10** without ties. Leave the rest rough.
- **Prune monthly.** If an item has sat untouched for months and nobody objects to deleting it, delete it.
- **Tag, don't list,** ongoing concerns like security or performance.
- **Team:** spend a little time each week refining the next few items until they fit in a Sprint.

## Pitfalls

- **Many backlogs for one team.** Separate lists per stakeholder hide the real load.
- **No Product Goal.** Without it, ordering becomes a popularity contest.
- **A task list instead of a backlog.** Technical tasks on the backlog hide the value stakeholders care about.
- **The graveyard.** Hundreds of stale items make the important ones hard to find.
- **Priority fields instead of order.** "High" on half the items means nothing.

## Further reading

- [The Scrum Guide 2020 (Product Backlog section)](https://scrumguides.org/scrum-guide.html)
- [Technical Project Management: Quick Start - The Five Essentials](https://benday.com/blog/technical-project-management-quick-start-the-five-essentials)
- [Technical Project Management #2: Your Requirements List Is a Negotiating Tool](https://benday.com/blog/technical-project-management-2-your-requirements-list-is-a)
- [GitHub Projects in 2026, Part 4: Taming a Messy Backlog with Issue Types](https://www.benday.com/blog/github-projects-2026-part-4-taming-a-messy-backlog-with-issue-types)
- [Scrum with GitHub Projects: The Product Backlog (Demo)](https://www.benday.com/blog/scrum-with-github-projects-the-product-backlog-demo)
- [You Think You Have 5 Backlogs. You Have 1 Team with 5 Bosses.](https://www.benday.com/blog/one-team-five-bosses)

## Videos

- [Stop Reacting, Start Delivering: What is a Backlog? #shorts #agilepeople #softwaredevelopment](https://www.youtube.com/watch?v=xEFVfD-7q4E) (1:28) - _content known only from the title_
- [Work Problems: Is Your Backlog Too "Task-y"? #shorts #softwaredevelopment #projectmanagement](https://www.youtube.com/watch?v=7KmhqsInkCY) (1:45) - _content known only from the title_

### Related videos

- [Scrum with GitHub Projects: The Product Backlog (Demo)](https://www.youtube.com/watch?v=X8wO-_Yv1jo) (5:29) - see [Backlog in GitHub Projects](../../tooling/backlog-in-github-projects/backlog-in-github-projects.md)
- [Technical Project Management #1: Why Your Project List Is Making Everyone Miserable](https://www.youtube.com/watch?v=nb3S8KF0RKQ) (9:35) - see [Product Owner](../../scrum/product-owner/product-owner.md)
- [GitHub Projects in 2026, Part 4: Taming a Messy Backlog with Issue Types](https://www.youtube.com/watch?v=anBu0hJPjuQ) (9:36) - see [Backlog in GitHub Projects](../../tooling/backlog-in-github-projects/backlog-in-github-projects.md)
