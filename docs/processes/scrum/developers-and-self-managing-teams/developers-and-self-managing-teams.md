# Developers and Self-Managing Teams

A group of people sitting under the same manager is not automatically a team. In Scrum, a team is a small unit that can turn an idea into a working, done Increment on its own, and that decides for itself how to do it. This topic covers what the Scrum Guide asks of Developers and what Ben Day says a real team looks like.

## The essentials

**Who the Developers are (Scrum Guide 2020).** Developers are the people in the Scrum Team committed to creating any aspect of a usable Increment each Sprint. That includes programmers, testers, designers, analysts, ops people: anyone doing the work. The specific skills depend on the product.

**What Developers are accountable for (Scrum Guide 2020):**

- creating a plan for the Sprint, the Sprint Backlog;
- instilling quality by adhering to a Definition of Done;
- adapting their plan each day toward the Sprint Goal;
- holding each other accountable as professionals.

**Cross-functional and self-managing (Scrum Guide 2020).** Scrum Teams are cross-functional, meaning the members have all the skills needed to create value each Sprint. They are self-managing, meaning they internally decide who does what, when and how. There are no sub-teams or hierarchies inside a Scrum Team. The team is small enough to stay nimble and large enough to finish meaningful work in a Sprint, typically 10 or fewer people.

**Team size and communication (widely accepted practice).** The number of communication paths grows fast with team size: n x (n - 1) / 2. Five people have 10 paths; ten people have 45. That's one reason small teams tend to coordinate better.

## Ben Day's take

**What is a team?** In "Technical Project Management #8: What Is a Team?" Ben defines a team as a group that can deliver value without waiting on anyone else. Having the same manager or working on the same codebase does not make a group a team.

**The DoD Test.** In his Quick Start video he turns this into a simple check. Go through every item on your Definition of Done and ask: who does this, and are they on the team? If not, it's a built-in handoff. For example, if QA is a separate team, every requirement must wait in a testing queue. That's structural, not bad luck. His summary: team boundaries determine dependency boundaries, and cross-team dependencies are where projects go to die.

**Organize by delivery, not by specialty.** "All the backend devs" is a component team. Ben recommends teams organized around delivering vertical slices of value. Cross-functional doesn't mean everyone does everything; it means the team has every needed skill between them. A warning sign: blame flowing toward "the other team" usually means your boundaries are in the wrong place. If you can't change the org chart, track what the dependencies cost and build a business case.

**One team, one game.** In his post "Your Team Is Playing Five Different Sports" he argues that a team works best on one requirement at a time, together (swarming). Specialists are positions in the same game, not players of different sports, and the scoreboard is team throughput, not individual metrics. If nobody listens to anyone else's update at the Daily Scrum, the team or the way the work is sliced is probably wrong.

**Self-managing technical decisions.** In "There Are No Perfect Technology Decisions" he points out that every technical choice (monolith vs. microservices, move fast vs. build it right) is a trade-off. Engineering means choosing the trade-offs you can live with. He recommends Architecture Decision Records (what you decided, what you considered, why, and under which constraints), and warns against being the "hindsight critic": assume the people before you were smart and faced constraints you can't see, and ask before you criticize. Technical decisions also have business consequences, so opportunity cost counts.

**Leaders, step back.** His Han Solo vs. Picard video ([Scrum Master](../../scrum/scrum-master/scrum-master.md)) adds the leader's side: self-organization is something you stop taking away, not something you hand out.

## In practice

- **Run the DoD Test** as a team. List every DoD item and who does it. Circle anything done outside the team and discuss how to bring it in.
- **Swarm.** Try finishing one item together before starting the next, and see what happens to cycle time.
- **Write one ADR** for the next significant technical choice. Keep it short.
- **Scrum Master:** coach the team to decide who does what. Notice if people wait to be assigned work.
- **Leads and managers:** state goals and constraints, then let the team choose how.

_Small example:_ a team's DoD says "deployed to the test environment", but only the ops team can deploy. The DoD Test makes that visible. The team agrees with ops on an automated pipeline, removing the handoff from every item.

## Pitfalls

- **Component teams.** Front-end, back-end and QA teams that must coordinate for every feature.
- **Hidden hierarchy.** A "lead" who assigns all tasks means the team isn't self-managing.
- **Individual scoreboards.** Measuring people separately pushes them to start their own work instead of finishing the team's.
- **Too big to be a team.** Large groups split into informal sub-teams and lose focus.
- **Hindsight criticism.** Mocking past technical decisions kills trust and teaches nothing.

## Further reading

- [The Scrum Guide 2020 (Scrum Team and Developers sections)](https://scrumguides.org/scrum-guide.html)
- [Technical Project Management #8: What Is a Team?](https://benday.com/blog/technical-project-management-8-what-is-a-team)
- [Technical Project Management: Quick Start - The Five Essentials](https://benday.com/blog/technical-project-management-quick-start-the-five-essentials)
- [Your Team Is Playing Five Different Sports](https://www.benday.com/blog/your-team-is-playing-five-different-sports)

## Videos

- [Technical Project Management #8: What Is a Team?](https://www.youtube.com/watch?v=LO3t61_hP10) (9:32)
- [Technical Leadership Essentials: There Are No Perfect Technology Decisions](https://www.youtube.com/watch?v=BTKARpIMYYk) (9:27)

### Related videos

- [Technical Project Management: Quick Start - The Five Essentials](https://www.youtube.com/watch?v=nrJzxKe3coA) (14:07) - see [Definition of Done & the Increment](../../scrum/definition-of-done-and-increment/definition-of-done-and-increment.md)
- [Technical Leadership Essentials: Hugging Self-Organization to Death (Han Solo vs. Picard)](https://www.youtube.com/watch?v=wamR7SOsFQU) (8:54) - see [Scrum Master](../../scrum/scrum-master/scrum-master.md)
- [Dev Team Economics #2: Everyone's Busy. Nothing's Done.](https://www.youtube.com/watch?v=wIJ6OggdeOw) (12:10) - see [WIP and Context Switching](../../delivery-and-flow/wip-and-context-switching/wip-and-context-switching.md)
