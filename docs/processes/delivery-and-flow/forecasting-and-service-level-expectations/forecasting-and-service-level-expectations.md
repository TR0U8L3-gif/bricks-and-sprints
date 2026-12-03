# Forecasting and Service Level Expectations

Every stakeholder eventually asks for a date. The honest answer is never a single day, because software work is uncertain. Forecasting is about turning your team's real history into a range of likely outcomes, each with a probability, and letting the business choose how much risk to take. Service Level Expectations do the same for individual items, so you can spot trouble while there's still time to act.

## The essentials

**What the Scrum Guide 2020 says:**

- What the Developers select in Sprint Planning is a **forecast**. Knowing past performance, upcoming capacity and the Definition of Done makes them more confident in it.
- Practices such as burn-downs, burn-ups and cumulative flow can help forecast progress, but they **don't replace empiricism**. In complex work, what will happen is unknown, and only what has already happened should be used for forward-looking decisions.
- The Guide doesn't prescribe a forecasting method or SLEs.

**Widely accepted practice:**

- **Monte Carlo simulation.** Take your historical throughput (items finished per week). Randomly pick past weeks again and again to simulate thousands of possible futures. The result is a distribution, read as "X% of simulations finished by this date".
- **Two forecast questions.** _When will these N items be done?_ (fixed scope, forecast a date) and _How many items can we finish by this date?_ (fixed date, forecast scope).
- **Service Level Expectation (SLE).** Defined in the Kanban Guide for Scrum Teams as a forecast of how long a single item should take from start to finish, with a time range and a probability (for example, 85% of items in 8 days or less). It's usually taken from a percentile of past cycle times.
- **Work item age vs. SLE.** Comparing an unfinished item's age with the SLE shows which items are at risk.

## Ben Day's take

**You're forecasting a pile.** In "When Will It Be Done?" Ben points out that you never predict just one item. Chained 75% estimates give only about 5.6% for ten items, so you can't estimate items one by one and add them up. Monte Carlo simulates about 1,000 futures for the whole pile. **Backlog order matters**: the forecast assumes you work in that order.

**Averages lie.** In "Why Size Doesn't Matter" he works through an example: eight weeks of throughput averaging about 3.75 items per week makes a 20-item backlog look like about 5 weeks. Add a few great weeks (7-8 items) and some terrible ones (0 items) and the average barely moves (3.83). The average hides the variability; Monte Carlo keeps it. Since nobody complains about early delivery, forecast conservatively.

**Confidence levels.** In "Understanding Confidence Levels":

| Level | Use it for                                   |
| ----- | -------------------------------------------- |
| 50%   | A coin flip: optimistic and unreliable       |
| 80%   | Planning (still a 1-in-5 chance of missing)  |
| 90%   | Commitments, "when the boss asks"            |
| 99%   | Critical regulatory or contractual deadlines |

There's no 100%, and higher confidence always means a later date.

**"We need exact dates."** In this short video he calls exact dates false precision you've been giving for years. An honest answer looks like "80% by March 15th, 99% by March 29th". Choosing between them is a business decision, not a technical one. His Short "Promise vs Forecast Mindset: Which Kills Trust?" is _known only by title_.

**Cycle-time targets = SLEs.** In "Cycle Time Targets" he defines the target as the 85th percentile: 85% of your work finishes in X days or less. He treats Cycle Time Target and SLE as the same thing. The remaining 15% is the danger zone: the longer an item has been open, the likelier it's in trouble. In "Why Do Our Estimates Suck?" he adds the payoff: when an item ages past normal, you can still swarm, split it or cut scope.

**Re-forecast often.** If you must give dates, he recommends re-forecasting weekly, because an estimate is a snapshot, not a promise.

**2023 course (titles only).** Most of the 2023 course's forecasting and SLE episodes are _known only by title_: "Forecasting with Throughput and Monte Carlo Simulations", two manual demos (forecasting a feature's delivery, and how much can be delivered by a date), two "Use a Tool" demos, an introduction to SLEs, cycle-time targets and aging work, "Cycle Time Targets & Service Level Expectations (SLEs)", "Determining Your Team's Cycle Time Target" and a demo calculating it.

**Commercial note.** The Flow Metrics Explained videos end with a plug for Ben's own forecasting tool, Honest Cheetah, and the 2023 course includes "use a tool" demos. Monte Carlo can be done in a spreadsheet; the concepts don't depend on any product.

## In practice

- **Product Owner:** keep the backlog strictly ordered, then answer date questions with two numbers (e.g. 80% and 99%). Let stakeholders choose the risk level.
- **Scrum Master:** calculate the team's 85th-percentile cycle time from finished items and show it on the board.
- **Daily Scrum:** look first at items near or past the target. Decide whether to swarm, split or cut scope.
- **Refinement:** use the target as a size check. If an item probably won't finish within it, split it.
- **Re-run forecasts weekly** and share changes early, good or bad.
- **Language:** say "forecast", not "commitment", unless the team has really committed.

## Pitfalls

- **Quoting the 50% date.** It's a coin flip; stakeholders will hear it as a promise.
- **Forecasting an unordered backlog.** The simulation assumes an order; without one the forecast means little.
- **Too little history.** Early forecasts are wide. Say so rather than hiding it.
- **Treating the SLE as a deadline.** By definition, some normal items cross it. It's a prompt to look, not a reason to blame.
- **Changing the system without resetting expectations.** A new team member or a big WIP change makes old data less reliable.

## Further reading

- [The Scrum Guide 2020](https://scrumguides.org/scrum-guide.html)
- [The Kanban Guide for Scrum Teams](https://www.scrum.org/resources/kanban-guide-scrum-teams)
- [When Will It Be Done? Monte Carlo Forecasting Explained](https://benday.com/blog/when-will-it-be-done-monte-carlo-forecasting-explained)
- [Understanding Confidence Levels](https://benday.com/blog/understanding-confidence-levels-50-80-90-99-monte-carlo)
- ["We Need Exact Dates"](https://benday.com/blog/we-need-exact-dates-how-to-handle-this-conversation-flow)
- [Cycle Time Targets](https://benday.com/blog/cycle-time-targets-spotting-trouble-before-its-too-late)
- [Why Size Doesn't Matter](https://benday.com/blog/why-size-doesnt-matter-flow-metrics-explained)
- Tags: [monte-carlo](https://benday.com/blog/tag/monte-carlo), [forecasting](https://benday.com/blog/tag/forecasting)

## Videos

- [When Will It Be Done? | Monte Carlo Forecasting Explained](https://www.youtube.com/watch?v=wks_Rzh2i-U) (2:04)
- [Understanding Confidence Levels (50%, 80%, 90%, 99%) | Monte Carlo Forecasting](https://www.youtube.com/watch?v=yC-TejFkWa0) (3:05)
- [Forecasting with Throughput and Monte Carlo Simulations](https://www.youtube.com/watch?v=RI8F46qE3Ks) (5:38) - _known by title only_
- [Demo: Forecast Delivery of a Feature using Throughput and Monte Carlo](https://www.youtube.com/watch?v=g9FocAKFw6Q) (8:15) - _known by title only_
- [Demo: Use a Tool to Forecast Delivery of a Feature](https://www.youtube.com/watch?v=1AtfUfFN1mQ) (2:04) - _known by title only_
- [Demo: Forecast How Much Can Be Delivered by a Date using Throughput and Monte Carlo](https://www.youtube.com/watch?v=98w7n9yWfdM) (9:35) - _known by title only_
- [Demo: Use a Tool to Forecast Delivery by Date](https://www.youtube.com/watch?v=HYH2XbdB4jk) (3:10) - _known by title only_
- ["We Need Exact Dates" - How to Handle This Conversation | Flow Metrics](https://www.youtube.com/watch?v=xUGvU3DJ8nM) (1:16)
- [Promise vs Forecast Mindset: Which Kills Trust? #shorts](https://www.youtube.com/watch?v=JzLXalJeQik) (0:56) - _known by title only_
- [Cycle Time Targets: Spotting Trouble Before It's Too Late | Flow Metrics](https://www.youtube.com/watch?v=eSN5bhLMQTw) (3:17)
- [Determining Your Team's Cycle Time Target](https://www.youtube.com/watch?v=tkQyLShB7X4) (2:48) - _known by title only_
- [Cycle Time Targets & Service Level Expectations (SLEs)](https://www.youtube.com/watch?v=mzOP_qC08m8) (2:51) - _known by title only_
- [Introduction to Running & Monitoring Your Projects: SLEs, Cycle Time Targets, and Aging Work](https://www.youtube.com/watch?v=7HE-mo1Sj_c) (0:42) - _known by title only_
- [Demo: Calculating Your Team's Cycle Time Target](https://www.youtube.com/watch?v=zd4v0NthbDs) (5:16) - _known by title only_

### Related videos

- [Why Size Doesn't Matter | Flow Metrics Explained](https://www.youtube.com/watch?v=vDRd_HfmwYg) (4:54) - see [Estimation and Story Points](../../delivery-and-flow/estimation-and-story-points/estimation-and-story-points.md) (averages vs. Monte Carlo worked example)
- [Aging Work: Monitor Your Project & Manage Your Risk](https://www.youtube.com/watch?v=7euI9TaJQ8A) (7:25) - see [Flow Metrics](../../delivery-and-flow/flow-metrics/flow-metrics.md)
- [Words for Leaders: Stop Saying "Commitment" When You Mean "Forecast" #shorts](https://www.youtube.com/watch?v=yqaej9RoJ2Q) (1:29) - see [Leadership Language](../../leadership-and-culture/leadership-language/leadership-language.md)
- [AI Coach In a Box: An Opinionated Azure DevOps MCP Server](https://www.youtube.com/watch?v=ywdqmAG0QjY) (9:31) - see [AI in Agile Teams](../../leadership-and-culture/ai-in-agile-teams/ai-in-agile-teams.md) (answers "when will we be done?" with flow metrics and Monte Carlo)
