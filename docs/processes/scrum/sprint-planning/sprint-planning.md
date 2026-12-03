# Sprint Planning

Sprint Planning is where a Sprint begins. The team decides what it wants to achieve, picks the work that gets it there, and sketches how to do it. Done well, it is short and calm because the backlog is already in good shape. Done badly, it turns into a long negotiation about priorities that should have been settled earlier.

## The essentials

- **Who and when (Scrum Guide 2020).** Sprint Planning starts the Sprint. The whole Scrum Team attends, and they may invite other people for advice. The timebox is up to 8 hours for a one-month Sprint, and usually shorter for shorter Sprints.
- **Topic one: why (Scrum Guide 2020).** The Product Owner proposes how the product could increase its value in this Sprint. The whole team then works out a Sprint Goal that tells stakeholders why the Sprint is valuable. The Sprint Goal must be final before Planning ends.
- **Topic two: what (Scrum Guide 2020).** The Developers, talking with the Product Owner, select items from the Product Backlog. They take into account past performance, upcoming capacity and the Definition of Done.
- **Topic three: how (Scrum Guide 2020).** The Developers plan the work needed to turn the selected items into an Increment that meets the DoD. This is often done by breaking items into smaller pieces of a day or less. How they do this is up to the Developers alone.
- **Output (Scrum Guide 2020).** The Sprint Goal, the selected items and the plan together make up the Sprint Backlog (see [Sprint Backlog & Sprint Goal](../../scrum/sprint-backlog-and-sprint-goal/sprint-backlog-and-sprint-goal.md)).
- **Common practice.** Teams that refine continuously ([Backlog Refinement & Slicing](../../scrum/backlog-refinement-and-slicing/backlog-refinement-and-slicing.md)) arrive with the top items already clear and small, so Planning takes a fraction of the timebox.

## Ben Day's take

- **The real job.** In "Scrum Has Too Many Meetings", planning exists to agree what's next so the team can focus. Its lightweight replacement is one ordered list plus agreed runway. Drop it without that and priorities thrash; a sign is many unmerged Git branches.
- **Stable priorities matter.** In The Priority Doom Loop he says 2-4 weeks of stable, agreed priorities is usually enough to stop the thrashing. That is roughly what a Sprint protects.
- **What vs how.** In GitHub Projects in 2026, Part 5, planning answers two questions: what (features) and how (tasks). Inside the Sprint, track the tasks, not the requirement.
- **The flow he demonstrates** (Part 5 and the 2025 demos):
  1. Filter the backlog to features and settle the order by dragging rows.
  2. Assign the top features to the current iteration (two-week iterations by default).
  3. If you use story points, read the total in the Estimate column.
  4. Break each feature into Task sub-issues.
  5. Set the iteration on the tasks too. Sub-issues don't inherit it, which is why tasks go "missing" (the 2025 "Case of the Missing Sub-Issues" demo).
- **Over-full Sprints.** The Missing Sub-Issues demo uses estimates to spot an over-full Sprint and removes work from it.
- **Points are optional.** He shows story points and velocity in the tool, but elsewhere prefers counting finished items and forecasting from throughput. Teams that don't use points leave Estimate empty.
- **Scrum basics in the 2025 overview.** The "Sprint Planning Overview" demo places planning within the overall Scrum process; the notes only have its short description.
- **Not covered.** None of his planning videos in these notes cover how to write a Sprint Goal.

## In practice

- **Product Owner:** arrive with the backlog ordered and the top items refined. Bring a proposal for why this Sprint matters.
- **Whole team:** agree the Sprint Goal first, then pick items that serve it.
- **Developers:** decide how much fits, using recent history (items actually finished per Sprint is a good guide). Break items into tasks of about a day.
- **Scrum Master:** keep to the timebox. If planning keeps running long, the fix is usually better refinement, not a longer meeting.
- **In GitHub Projects:** after planning, open the Current iteration view and check every task is there. If not, check its Iteration field.

_Tiny example:_ Goal: "New students can register for a course end to end." The team pulls in three small items (choose course, confirm, email receipt) and splits each into tasks.

## Pitfalls

- **Planning from an unordered backlog,** which turns the meeting into a priority fight.
- **Skipping the "why".** A list of tickets with no Sprint Goal.
- **Overfilling the Sprint** to look busy. Remove work at the start, not in a panic at the end.
- **The PO deciding the "how",** or a manager assigning tasks. The plan belongs to the Developers.
- **Velocity as a target** rather than an observation.

## Further reading

- [GitHub Projects in 2026, Part 5](https://www.benday.com/blog/github-projects-2026-part-5-sprint-planning-with-iterations-and-sub-issues)
- [Sprint Planning Overview (2025)](https://www.benday.com/blog/scrum-with-github-projects-sprint-planning-overview)
- [The Case of the Missing Sub-Issues (2025)](https://www.benday.com/blog/scrum-with-github-projects-sprint-planning-the-case-of-the)
- ["Scrum Has Too Many Meetings." So Stop Doing Them.](https://www.benday.com/blog/scrum-has-too-many-meetings-so-stop-doing-them)
- [The Priority Doom Loop](https://benday.com/blog/the-priority-doom-loop)
- [The Scrum Guide 2020 (Sprint Planning)](https://scrumguides.org/scrum-guide.html)

## Videos

_No video on the channel is primarily about Sprint Planning as a Scrum event. These related videos show it in GitHub Projects:_

- [GitHub Projects in 2026, Part 5: Sprint Planning with Iterations and Sub-Issues](https://www.youtube.com/watch?v=VDJu-co5agE) (10:54)
- [Scrum with GitHub Projects: Sprint Planning - The Case of the Missing Sub-Issues (Demo)](https://www.youtube.com/watch?v=mTD3qjqP5Jo) (11:42)
- [Scrum with GitHub Projects: Sprint Planning Overview](https://www.youtube.com/watch?v=0DlxTwLzETI) (5:00)
  - _Short description only: where planning sits in the Scrum process._
- ["Scrum Has Too Many Meetings." So Stop Doing Them.](https://www.youtube.com/watch?v=Zcn1avMFqTs) (9:18)
