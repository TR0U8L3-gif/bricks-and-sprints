# Flow Metrics

Story points tell you what the team _guessed_. Flow metrics tell you what actually _happened_. They measure how work flows from "started" to "done", and they are cheap to collect: if you know when each item started and when it finished, you can calculate all of them. They are the data behind forecasting ([Forecasting and Service Level Expectations](../../delivery-and-flow/forecasting-and-service-level-expectations/forecasting-and-service-level-expectations.md)) and the case for limiting work in progress ([WIP and Context Switching](../../delivery-and-flow/wip-and-context-switching/wip-and-context-switching.md)).

## The essentials

**What the Scrum Guide 2020 says.** The Guide doesn't name any metrics. It does say that various practices exist to forecast progress (burn-downs, burn-ups, cumulative flow), that they don't replace empiricism, and that only what has already happened can be used for forward-looking decisions. Flow metrics are exactly that: records of what already happened.

**Widely accepted practice.** The Kanban Guide for Scrum Teams (published by Scrum.org) defines four flow measures that are now common in Scrum teams:

| Metric                     | What it is                                              | Question it answers              |
| -------------------------- | ------------------------------------------------------- | -------------------------------- |
| **Throughput**             | Number of items finished per period (e.g. per week)     | Are we getting anything done?    |
| **Cycle time**             | Elapsed time from when work started to when it finished | How long do things usually take? |
| **Work in progress (WIP)** | Number of items started but not finished                | How much are we juggling?        |
| **Work item age**          | Elapsed time since an unfinished item started           | Is anything stuck right now?     |

These are tied together by **Little's Law** (from queueing theory): average cycle time = average WIP / average throughput. If throughput stays the same, more WIP means a longer cycle time.

A related term is **lead time**, usually measured from when a request is made to when it is delivered. **Flow efficiency** is the share of an item's elapsed time when someone was actively working on it.

## Ben Day's take

**Two dates are all you need.** In the Technical Project Management Quick Start, Ben says the only metrics you need to begin are a **start date** (when the team actually starts, not when the item was created) and a **finish date** (when it meets the Definition of Done; 99% done is not done). Those give you throughput and cycle time later.

**A simple "are we delivering?" check.** Before you have much data, track days since the last completed item. Around 3 days is fine; around 10 means something is wrong. If you can't name a delivery in the last two weeks, you may have a throughput problem, and throughput problems often just feel like being busy.

**Throughput.** In "What is Throughput?" he describes it as just counting what crosses the finish line each week. It's the simplest flow metric and the foundation for the others. It needs a clear definition of Done, and early numbers are wobbly until history builds up.

**Cycle time vs. lead time.** In "What is Cycle Time?" he defines cycle time as In Progress to Done, and says where you draw the start and end lines decides whether the number means anything. Lead time is the customer's view (how long they wait); cycle time is the team's view.

**WIP drives cycle time.** In TPM #1 he states Little's Law as cycle time = WIP / throughput, adding that it doesn't care about your feelings. Dev Team Economics #3 makes it concrete: one person with four one-day items at WIP 4 takes four days per item, and each item spends 75% of its life waiting, which is **25% flow efficiency**. Active time is not cycle time.

**Aging work.** In "Why Do Our Estimates Suck?" he argues that an item open far longer than normal is in trouble today, and that aging work tells you directly what estimates were always supposed to tell you. The 85th-percentile line he uses for "longer than normal" is covered in [Forecasting and Service Level Expectations](../../delivery-and-flow/forecasting-and-service-level-expectations/forecasting-and-service-level-expectations.md).

**2023 course (mostly titles only).** The 21-video course "Predicting the Future, Estimating, and Running Projects with Flow Metrics" covers this topic in more depth than the 2026 shorts: Course Overview, Introduction to Throughput, Cycle Time & WIP, What's Cycle Time Have to Do with Feedback?, Want a Faster Cycle Time? Decrease Your WIP, and Aging Work: Monitor Your Project & Manage Your Risk. _These episodes weren't transcribed for these notes, so their details aren't summarized here._

**Commercial note.** The Flow Metrics Explained videos end with a plug for Honest Cheetah, Ben's own flow-metrics tool for Azure DevOps and GitHub. A "Getting Started with Honest Cheetah" playlist contains the same seven videos. Nothing here requires the tool.

## In practice

- **Team:** add start-date and finish-date fields (or columns) to your board today. Agree exactly which status counts as "started" and which as "done".
- **Scrum Master:** after a few weeks, chart throughput per week and cycle time per item. Share them in the retro as facts, not judgments.
- **Daily Scrum:** sort in-progress items by age and talk about the oldest first.
- **Product Owner:** report features delivered, not tasks closed or hours spent.
- **Everyone:** keep items reasonably similar in size by splitting ([Backlog Refinement & Slicing](../../scrum/backlog-refinement-and-slicing/backlog-refinement-and-slicing.md)); it makes the numbers more useful.

## Pitfalls

- **Fuzzy definitions.** If "in progress" or "done" means different things to different people, the numbers are garbage.
- **Measuring from creation date.** That mixes waiting-in-backlog time into cycle time.
- **Using metrics to rank people.** Flow metrics describe the system, not individuals.
- **Too little history.** A few weeks of data gives wide, wobbly results; say so.
- **Watching averages only.** Averages hide variability; look at the spread (see [Forecasting and Service Level Expectations](../../delivery-and-flow/forecasting-and-service-level-expectations/forecasting-and-service-level-expectations.md)).

## Further reading

- [The Scrum Guide 2020](https://scrumguides.org/scrum-guide.html)
- [The Kanban Guide for Scrum Teams](https://www.scrum.org/resources/kanban-guide-scrum-teams)
- [What is Throughput?](https://benday.com/blog/what-is-throughput-flow-metrics-explained)
- [What is Cycle Time?](https://benday.com/blog/what-is-cycle-time-flow-metrics-explained)
- [Technical Project Management Quick Start](https://benday.com/blog/technical-project-management-quick-start-the-five-essentials)
- [The Math Behind the WIP Trap](https://benday.com/blog/dev-team-economics-3-the-math-behind-the-wip-trap)
- [Tag](https://benday.com/blog/tag/flow-metrics)

## Videos

- [Predicting the Future, Estimating, and Running Your Projects with Flow Metrics: Course Overview](https://www.youtube.com/watch?v=iDSxVYzIpt8) (1:47) - _known by title only_
- [What is Throughput? | Flow Metrics Explained](https://www.youtube.com/watch?v=ylS52gOO5sg) (3:00)
- [Introduction to Throughput](https://www.youtube.com/watch?v=1EoeJMFADiQ) (7:22) - _known by title only_
- [What is Cycle Time? | Flow Metrics Explained](https://www.youtube.com/watch?v=sQrOSl7bUn8) (2:31)
- [Cycle Time & Work In Progress (WIP)](https://www.youtube.com/watch?v=AAzqS4q8MCs) (2:38) - _known by title only_
- [What's Cycle Time Have to Do with Feedback?](https://www.youtube.com/watch?v=r95M1sc3k0g) (5:08) - _known by title only_
- [Want a Faster Cycle Time? Decrease Your Work In Progress](https://www.youtube.com/watch?v=2NOsEeDAlys) (3:56) - _known by title only_
- [Aging Work: Monitor Your Project & Manage Your Risk](https://www.youtube.com/watch?v=7euI9TaJQ8A) (7:25) - _known by title only_

### Related videos

- [Technical Project Management: Quick Start - The Five Essentials](https://www.youtube.com/watch?v=nrJzxKe3coA) (14:07) - see [Definition of Done & the Increment](../../scrum/definition-of-done-and-increment/definition-of-done-and-increment.md) (two dates per item)
- [Dev Team Economics #3: The Math Behind the WIP Trap](https://www.youtube.com/watch?v=xBSX08MjdaE) (6:59) - see [WIP and Context Switching](../../delivery-and-flow/wip-and-context-switching/wip-and-context-switching.md)
- [Cycle Time Targets: Spotting Trouble Before It's Too Late | Flow Metrics](https://www.youtube.com/watch?v=eSN5bhLMQTw) (3:17) - see [Forecasting and Service Level Expectations](../../delivery-and-flow/forecasting-and-service-level-expectations/forecasting-and-service-level-expectations.md)
- [Scrum with GitHub Projects: Reporting & Charts (Demo)](https://www.youtube.com/watch?v=oi8-HcDKiI0) (10:17) - see [Reporting and Tool Choice](../../tooling/reporting-and-tool-choice/reporting-and-tool-choice.md)
