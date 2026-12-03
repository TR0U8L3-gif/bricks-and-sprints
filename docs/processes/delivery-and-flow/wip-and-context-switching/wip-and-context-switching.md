# WIP and Context Switching

A team that's "busy" isn't necessarily a team that's delivering. When everyone has three things on the go, each item waits while people work on the others, every switch costs time to reload context, and at the end of the Sprint lots of work is "almost done" and nothing ships. Limiting work in progress (WIP) is one of the cheapest, most effective improvements a team can make.

## The essentials

**What the Scrum Guide 2020 says.** The Guide doesn't mention WIP or WIP limits. It does support the idea indirectly:

- **Focus** is one of the five Scrum values: the team focuses on the work of the Sprint to make the best possible progress toward its goals.
- The **Sprint Goal** gives the Sprint one coherent objective, which encourages the team to work together rather than split into parallel personal projects.
- An Increment must meet the **Definition of Done**; work that doesn't meet it isn't part of the Increment.

**Widely accepted practice:**

- **WIP limits.** A cap on how many items can be in a given state (e.g. "In Progress") at once. The Kanban Guide for Scrum Teams makes limiting WIP a core practice for Scrum teams that use flow.
- **Little's Law.** Average cycle time = average WIP / average throughput. Less WIP, faster delivery, if throughput holds.
- **Context-switching cost.** Gerald Weinberg's often-quoted figures (from _Quality Software Management_, 1992) estimate the share of time lost when a person juggles several projects.
- **Swarming.** Several team members work together on the top item until it's done before starting the next.
- **"Stop starting, start finishing"** is a common Kanban slogan.

## Ben Day's take

**Everyone's busy, nothing's done.** In Dev Team Economics #2, three developers have three features and two weeks. If everyone grabs a feature, on day 15 each is about 70% done and **zero ship**. If they swarm and finish one at a time, the same team ships **two**. Only the order of work changed. Partially done work has zero customer value, and "almost done" is the most dangerous phrase in delivery. Measure features done, not tasks completed.

**The math.** Dev Team Economics #3 takes one person and four items of one day each. At WIP 1, each item has a one-day cycle time and the first delivery lands on day 1. At WIP 4, each item takes four days and the first delivery lands on day 4. The end date is the same, but one-at-a-time delivers sooner with less risk, and that's _before_ switching costs. At WIP 4 each item waits 75% of its life: **25% flow efficiency**. Doing one day of work on something is not the same as it taking one day.

**The cost tax (Weinberg).** In "The Priority Doom Loop" Ben quotes Weinberg: one task means 100% productive; two tasks, 40% each plus 20% waste; five tasks, 5% each plus **75% waste**, roughly Monday through half of Thursday gone. Dropping from five to three tasks is about a **35% productivity gain**, which he calls the real meaning of "do more with less". His VSLive workshop slides give a similar figure (about 60% lost with three concurrent projects). These are rough, second-hand numbers; use them for direction, not precision.

**One requirement at a time, together.** In the post "Your Team Is Playing Five Different Sports" he argues that one-requirement-per-person still creates team-level WIP, with sprints ending in a merge fire drill. When the whole team works on one requirement, questions between teammates are "passes", not context switches. If nobody listens to anyone else's update at the Daily Scrum, the team or the work is structured wrong.

**WIP limits in a tool.** In GitHub Projects Part 7 he sets In Progress = 1 on the feature board so the team focuses on one feature at a time. Going over turns the counter red; he calls it a warning, not a wall.

**Titles only.** The 2023 course episode "Flow Efficiency & Multitasking" and the Short "How to Actually Do More with Less (Gerald Weinberg Research)" are _known only by title_.

## In practice

- **Make WIP visible.** Count the items in progress on your board today. Most teams are surprised.
- **Agree a WIP limit with the team.** Start low (e.g. fewer items in progress than people), watch cycle time, adjust. Ben doesn't prescribe a number.
- **Swarm on the top item.** In the Daily Scrum, ask "what can we finish today?" before "what can I start?"
- **Scrum Master:** use the WIP 4 = 25% flow efficiency example to explain why limits speed things up.
- **Product Owner:** keep priorities stable during the Sprint; churn is a major cause of WIP creep ([Prioritization and Stakeholders](../../delivery-and-flow/prioritization-and-stakeholders/prioritization-and-stakeholders.md)).
- **Report outcomes.** Show finished features, not tasks closed or hours logged.

## Pitfalls

- **Hidden WIP.** Side requests, support work and "quick favors" that never hit the board still cost focus.
- **Limits as rules to game.** A limit is a conversation starter; if people bypass it, ask why.
- **Swarming everything.** Very small items or very large teams can make swarming awkward, which may mean the team or the work needs reshaping.
- **Utilization thinking.** Keeping everyone 100% busy maximizes WIP and waiting, not delivery.
- **Expecting a new tool to fix it.** Ben notes that tool migrations don't fix upstream WIP problems.

## Further reading

- [The Scrum Guide 2020 (Scrum values)](https://scrumguides.org/scrum-guide.html)
- [The Kanban Guide for Scrum Teams](https://www.scrum.org/resources/kanban-guide-scrum-teams)
- [Dev Team Economics #2](https://benday.com/blog/dev-team-economics-2-everyones-busy-nothings-done)
- [Dev Team Economics #3](https://benday.com/blog/dev-team-economics-3-the-math-behind-the-wip-trap)
- [The Priority Doom Loop](https://benday.com/blog/the-priority-doom-loop)
- [Your Team Is Playing Five Different Sports](https://www.benday.com/blog/your-team-is-playing-five-different-sports)
- [GitHub Projects Part 7 (WIP limits)](https://benday.com/blog/github-projects-2026-part-7-standup-with-wip-limits-walking-the-board-and-assignees)

## Videos

- [Dev Team Economics #2: Everyone's Busy. Nothing's Done.](https://www.youtube.com/watch?v=wIJ6OggdeOw) (12:10)
- [Dev Team Economics #3: The Math Behind the WIP Trap](https://www.youtube.com/watch?v=xBSX08MjdaE) (6:59)
- [How to Actually Do More with Less (Gerald Weinberg Research) #shorts](https://www.youtube.com/watch?v=bufQIovYrnQ) (0:56) - _known by title only_
- [Flow Efficiency & Multitasking](https://www.youtube.com/watch?v=PrPwoOLyXzQ) (5:46) - _known by title only_

### Related videos

- [Want a Faster Cycle Time? Decrease Your Work In Progress](https://www.youtube.com/watch?v=2NOsEeDAlys) (3:56) - see [Flow Metrics](../../delivery-and-flow/flow-metrics/flow-metrics.md)
- [Dev Team Economics #4: The Priority Doom Loop](https://www.youtube.com/watch?v=FAlZ5iZcdO4) (10:54) - see [Prioritization and Stakeholders](../../delivery-and-flow/prioritization-and-stakeholders/prioritization-and-stakeholders.md)
- [GitHub Projects in 2026, Part 7: Standup with WIP Limits, Walking the Board and Assignees](https://www.youtube.com/watch?v=ziEaxOiPv4U) (14:18) - see [Sprints in GitHub Projects](../../tooling/sprints-in-github-projects/sprints-in-github-projects.md)
