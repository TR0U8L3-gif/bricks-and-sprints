# Estimation and Story Points

Sooner or later someone asks "how big is this?" or "when will it be done?". Estimation is the team's attempt to answer before the work starts. Agile teams usually estimate in relative units such as story points, add them up into a velocity, and use that to plan Sprints. This topic explains what Scrum actually requires, how the common practices work, and why Ben Day now recommends a simpler, data-based alternative.

## The essentials

**What the Scrum Guide 2020 says (and doesn't):**

- Product Backlog refinement adds detail to items, such as a description, order and **size**.
- The **Developers who will be doing the work are responsible for the sizing**. Nobody else estimates for them.
- In Sprint Planning, the Developers select how much they can complete. The Guide admits this can be hard, and says knowing their past performance, upcoming capacity and Definition of Done makes them more confident in their Sprint **forecast**.
- Story points, velocity, planning poker and Fibonacci scales are **not** mentioned in the Guide.

**Widely accepted practice:**

- **Relative estimation.** Items are compared with each other rather than estimated in hours. Story points (often on a Fibonacci-like scale: 1, 2, 3, 5, 8, 13...) express size, complexity and uncertainty together.
- **Planning poker.** Everyone picks a card privately, then reveals at once; big differences start a conversation.
- **Velocity.** The number of points a team finishes per Sprint, used to plan how much to take on next time.
- **T-shirt sizes** (S/M/L/XL) for rough, early sizing.
- **#NoEstimates / flow-based alternatives.** Some teams skip sizing and forecast from how many items they actually finish (see [Flow Metrics](../../delivery-and-flow/flow-metrics/flow-metrics.md) and [Forecasting and Service Level Expectations](../../delivery-and-flow/forecasting-and-service-level-expectations/forecasting-and-service-level-expectations.md)).

Whatever you choose, an estimate is a guess made when you know the least. Treat it as a forecast, never as a promise.

## Ben Day's take

Ben says openly that he taught story points for years. His newer material explains why he changed his mind.

**Estimates miss for normal reasons.** In "Why Do Our Estimates Suck? (It's Not Your Team's Fault)" he lists four: hidden complexity (a simple change touches six other things), unknown unknowns, moving requirements ("not quite what I meant"), and life (production support, sick days, meetings). Each miss costs credibility, which leads to padding and longer arguments.

**The 75% math.** Even good estimates compound badly. If each item is 75% likely to land on time, three items in a row give about 42%, five about 24%, and ten only about 5.6%. Ten good estimates make a plan that fails about 19 times in 20. Ben notes this simplifies things by treating items as independent, but the point holds.

**If your company needs estimates, make them hurt less:**

1. Smaller items, so misses cost days rather than weeks.
2. Use history of similar finished work, not optimism.
3. Give ranges ("probably 3 weeks, almost certainly within 5").
4. Re-forecast weekly. An estimate is a snapshot, not a promise.

**The 10-minute mirror.** Take your last ~10 Sprints. Count the items finished in each and put the counts next to velocity. If the counts wobble about as much as the points, the points add nothing. Also check whether your 5-point items really took longer than your 3s; on many teams they overlap heavily. If points do predict on your team, keep them. Look at the data instead of arguing.

**Why size doesn't matter (much).** In the Flow Metrics Explained video he answers the "our items aren't the same size" objection. Not estimating does not mean not splitting. You need reasonable consistency (most items between about 2 days and 2 weeks). Teams can spend 20 minutes arguing 5 vs. 8 and still be wrong, and velocity built on those numbers is garbage in, garbage out. Counting finished items is a fact, not an estimate.

**Estimate-first vs. watch-the-work.** Estimate-first means guessing size when you know least, then learning you're late at the end. Watch-the-work means counting finishes, forecasting from them, and spotting items that have been open far longer than normal while you can still act.

**2023 course videos (titles only).** The course "Predicting the Future, Estimating, and Running Projects with Flow Metrics" opens with four estimation episodes: "The Difficulty of Estimation", "Traditional Agile Estimation Techniques", "Story Point Estimation Stinks" and "What's So Bad About Story Points & Velocity?". _Their content wasn't transcribed for these notes; the titles show the same argument._ Two Shorts, "Confused by Story Points? Try This Instead" and "The 75% Problem That Destroys Project Deadlines", are also _known only by title_.

**Commercial note.** The Flow Metrics Explained videos end with a plug for Honest Cheetah, Ben's own forecasting tool. The ideas work in any tool or a spreadsheet.

## In practice

- **Developers:** keep sizing with the people doing the work. If you use points, keep the conversation short; a big disagreement is the useful part, not the number.
- **Scrum Master:** run the 10-minute mirror with the team as an experiment, not a verdict. Decide together whether points earn their keep.
- **Product Owner:** when asked for a date, answer with a range or a probability, and re-forecast weekly.
- **Everyone:** split work into chunks of about 2-4 days. If something looks like "two weeks", split it further (see [Backlog Refinement & Slicing](../../scrum/backlog-refinement-and-slicing/backlog-refinement-and-slicing.md)).
- Start recording a start date and finish date for every item now. You'll need them for flow metrics ([Flow Metrics](../../delivery-and-flow/flow-metrics/flow-metrics.md)).

## Pitfalls

- **Treating estimates as commitments.** That turns honest guesses into padded ones.
- **Comparing velocity across teams.** Points are relative to each team; the comparison is meaningless.
- **Velocity as a target.** Once it's a goal, points inflate and stop telling you anything.
- **Dropping points on principle.** Ben's own rule is to check your data first.
- **Using the 75% math as a precise prediction.** It shows that uncertainty compounds, nothing more.

## Further reading

- [The Scrum Guide 2020](https://scrumguides.org/scrum-guide.html)
- [Why Do Our Estimates Suck?](https://benday.com/blog/why-do-our-estimates-suck)
- [Why Size Doesn't Matter](https://benday.com/blog/why-size-doesnt-matter-flow-metrics-explained)
- [Why Does Scrum Suck? (lists practices that aren't in the Guide)](https://benday.com/blog/why-does-scrum-suck)
- [The Priority Doom Loop (the 75% math as a "predictability tax")](https://benday.com/blog/the-priority-doom-loop)
- [Tag](https://benday.com/blog/tag/flow-metrics)

## Videos

- [Why Do Our Estimates Suck? (It's Not Your Team's Fault)](https://www.youtube.com/watch?v=7Mq7t7AAd3w) (7:48)
- [The Difficulty of Estimation](https://www.youtube.com/watch?v=lSVk1dCTOhU) (5:22) - _known by title only_
- [Traditional Agile Estimation Techniques](https://www.youtube.com/watch?v=IQsx1c-BC8o) (5:19) - _known by title only_
- [What's So Bad About Story Points & Velocity?](https://www.youtube.com/watch?v=C1dpPgKFSz4) (6:33) - _known by title only_
- [Story Point Estimation Stinks](https://www.youtube.com/watch?v=IreYw-7YJEg) (6:33) - _known by title only_
- [Why Size Doesn't Matter | Flow Metrics Explained](https://www.youtube.com/watch?v=vDRd_HfmwYg) (4:54)
- [Confused by Story Points? Try This Instead #shorts](https://www.youtube.com/watch?v=JQQ7I-SGtoQ) (0:59) - _known by title only_
- [The 75% Problem That Destroys Project Deadlines #shorts](https://www.youtube.com/watch?v=_3w9Mq-4qjs) (0:58) - _known by title only_

### Related videos

- [When Will It Be Done? | Monte Carlo Forecasting Explained](https://www.youtube.com/watch?v=wks_Rzh2i-U) (2:04) - see [Forecasting and Service Level Expectations](../../delivery-and-flow/forecasting-and-service-level-expectations/forecasting-and-service-level-expectations.md)
- [Words for Leaders: Stop Saying "Commitment" When You Mean "Forecast" #shorts](https://www.youtube.com/watch?v=yqaej9RoJ2Q) (1:29) - see [Leadership Language](../../leadership-and-culture/leadership-language/leadership-language.md)
- [GitHub Projects: Requirement Details, Markdown, and Estimates (Demo)](https://www.youtube.com/watch?v=N49LNfPw83k) (7:40) - see [Backlog in GitHub Projects](../../tooling/backlog-in-github-projects/backlog-in-github-projects.md) (where estimates live in GitHub Projects)
