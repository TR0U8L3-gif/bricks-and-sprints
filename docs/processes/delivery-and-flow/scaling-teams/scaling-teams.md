# Scaling Teams

"We're behind, let's add people" is one of the most common management reflexes. Sometimes it works. Often it makes things slower, because every new person adds communication, onboarding and integration work. This topic covers what Scrum says about team size and multiple teams, the general ideas behind scaling, and Ben Day's checklist for deciding whether adding people will actually help.

## The essentials

**What the Scrum Guide 2020 says:**

- A Scrum Team is **small enough to remain nimble and large enough to complete significant work** within a Sprint, typically **10 or fewer people**. Smaller teams communicate better and are more productive.
- If a Scrum Team becomes too large, it should **reorganize into multiple cohesive Scrum Teams**, each focused on the **same product**. They share the **same Product Goal, Product Backlog and Product Owner**.
- The Scrum Team is **cross-functional**: together it has all the skills needed to create value each Sprint.
- If several Scrum Teams work on the same product, they must **mutually define and comply with the same Definition of Done**, and the result should be an integrated Increment.

**Widely accepted practice:**

- **Scaling frameworks.** Nexus (from Scrum.org), LeSS (Large-Scale Scrum) and SAFe (Scaled Agile Framework) offer structures for many teams on one product. They are not part of Scrum itself.
- **Feature teams vs. component teams.** Teams that can deliver end-to-end features have fewer hand-offs than teams organized by layer or technology.
- **Brooks's Law.** Fred Brooks (_The Mythical Man-Month_, 1975): adding people to a late software project makes it later, because of ramp-up time and communication overhead.
- **Conway's Law** is often cited alongside: system structure tends to mirror the organization's communication structure.

## Ben Day's take

**The Scaling Trap.** Dev Team Economics #5 is his main video on this. Three inconvenient truths: scaling has coordination costs, the type of work decides whether it can be split, and multitasking is wasteful.

**The channel math.** Communication channels grow as **N x (N - 1) / 2**:

| People | Channels | What it feels like                                |
| ------ | -------- | ------------------------------------------------- |
| 5      | 10       | Manageable                                        |
| 10     | 45       | Noticeably harder                                 |
| 15     | 105      | Someone now coordinates full-time                 |
| 30     | 435      | You need a framework, and meetings about meetings |

Doubling from 15 to 30 roughly quadruples coordination. (The blog adds 20 people -> 190.)

**Partitionable vs. unpartitionable work.** Harvesting wheat splits perfectly; "nine women can't make a baby in one month" doesn't split at all. Software leans unpartitionable. If 15 teams deploy into the same database or monolith, they're coupled at the code level whatever the org chart says.

**Legitimate reasons to scale:** a market-timing window where being late costs more than the overhead; work that genuinely splits into independent streams; and missing skills such as security, performance or domain knowledge.

**Four questions before you scale**, in order: (1) Does the work decompose into independent streams? (2) Does the architecture support that? (3) Can you coordinate at the new scale? (4) Are you already good at your current scale? The blog adds a bonus question about WIP: cutting from five to three concurrent tasks recovers about 35% of capacity with no hires. The video description puts it bluntly: if teams already juggle five things, adding teams just doubles the waste.

**The elephant in the room.** Budgets, influence and careers are often tied to headcount, so be honest about which reason is driving the decision. A red flag is someone asking how to keep all these people busy: that means the team is bigger than the work.

**Cost vs. friction.** In "Cost vs. Friction" (Technical Leadership Essentials) he says team economics has two dimensions. Cost shows up on an invoice; friction doesn't. His example: a 12-hour time-zone gap turned every question into a 24-hour round trip. Low cost plus high friction is often the most expensive option once you include revenue lost per month of delay, so find the break-even point.

**Team boundaries are dependency boundaries.** In "What Is a Team?" ([Developers and Self-Managing Teams](../../scrum/developers-and-self-managing-teams/developers-and-self-managing-teams.md)) he argues a team is a group that can deliver without waiting on anyone else, and that cross-team dependencies are where projects go to die. That's the main constraint on any split.

**Merge cost (titles only).** Two Shorts, "Your Dev Teams Are Wasting 40% of Time on Merging" and "If You Hear 'Cherry Pick Merging,' You're In Danger", point at the integration cost of many people in one codebase. _They're known only by title; the 40% figure isn't verified here._

## In practice

- **Before any headcount discussion,** go through the four questions in order. If #1 or #2 is "no", extra people mostly add coordination.
- **Fix flow first:** limit WIP, cut cycle time, stop context switching. Then ask how much more the current team could deliver.
- **Scrum Master:** use the channel table to explain why a 12-person team feels slow. Propose splitting into two teams only if the work and architecture allow it, and keep one Product Backlog and Product Owner.
- **Run the DoD Test** ([Definition of Done & the Increment](../../scrum/definition-of-done-and-increment/definition-of-done-and-increment.md)) for each proposed team: can it get an item to Done without waiting on another team?
- **Put friction in the business case:** include delay, hand-off time and lost revenue, not just salaries.
- **Multiple teams on one product:** agree a shared Definition of Done and integrate often.

## Pitfalls

- **Using this to block every hire.** Ben's point is deliberate scaling, not no scaling.
- **Trusting the org chart.** Separate teams on one monolith are still one coupled system.
- **Component teams.** Splitting by layer creates built-in hand-offs.
- **Buying a framework to fix a focus problem.** If teams already juggle too much, more structure adds more meetings.
- **Treating Brooks's Law as exact.** It's a strong warning, not a formula; experienced people on truly separable work can help sooner.

## Further reading

- [The Scrum Guide 2020 (Scrum Team)](https://scrumguides.org/scrum-guide.html)
- [The Scaling Trap](https://benday.com/blog/the-scaling-trap)
- [Cost vs. Friction](https://benday.com/blog/technical-leadership-essentials-cost-vs-friction-the-hidden)
- [Your Team Is Playing Five Different Sports](https://www.benday.com/blog/your-team-is-playing-five-different-sports)
- [What Is a Team?](https://benday.com/blog/technical-project-management-8-what-is-a-team)
- [Tag](https://benday.com/blog/tag/dev-team-economics)

## Videos

- [Dev Team Economics #5: The Scaling Trap - Why More People Won't (Necessarily) Make Your Team Faster](https://www.youtube.com/watch?v=1FXk7y-EJtY) (10:27)
- [Technical Leadership Essentials: Cost vs. Friction - The Hidden Math of Team Economics](https://www.youtube.com/watch?v=N7IkyZq3idA) (8:14)
- [Your Dev Teams Are Wasting 40% of Time on Merging #shorts](https://www.youtube.com/watch?v=8vFCwgtv-8U) (1:01) - _optional; known by title only_
- [If You Hear 'Cherry Pick Merging,' You're In Danger #shorts](https://www.youtube.com/watch?v=8-5whwfHG9w) (1:08) - _optional; known by title only_

### Related videos

- [Technical Project Management #8: What Is a Team?](https://www.youtube.com/watch?v=LO3t61_hP10) (9:32) - see [Developers and Self-Managing Teams](../../scrum/developers-and-self-managing-teams/developers-and-self-managing-teams.md)
- [Technical Project Management: Quick Start - The Five Essentials](https://www.youtube.com/watch?v=nrJzxKe3coA) (14:07) - see [Definition of Done & the Increment](../../scrum/definition-of-done-and-increment/definition-of-done-and-increment.md) (the DoD Test)

**Optional - multi-team delivery (from the programming series "Branches That Don't Suck"; known by title/description only):**

- [#9 Your Branching Strategy Exists to Ship Software](https://www.youtube.com/watch?v=3bJhjmK8FOo) (6:26)
- [#10 Multi-Team Branching Patterns](https://www.youtube.com/watch?v=o3E6Vsl9wyM) (7:41)
- [#11 Quarterly Releases and the Integration Mortgage](https://www.youtube.com/watch?v=_5IImBNH-fE) (7:29)
- [#12 When You Have to Support Multiple Versions](https://www.youtube.com/watch?v=BdkUXfu7Vqo) (7:03)
