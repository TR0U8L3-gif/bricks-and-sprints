# Scrum Framework Overview

Scrum fits on one page. That is on purpose: the Scrum Guide describes itself as a minimal framework, and teams fill in their own practices around it. This topic gives you the map. Later topics zoom into each piece.

## The essentials

**The Scrum Team (Scrum Guide 2020).** One team, focused on one Product Goal at a time, with no sub-teams or hierarchies. It is cross-functional (it has all the skills to create value each Sprint) and self-managing (it decides who does what, when and how). It is typically 10 or fewer people. The Guide talks about three _accountabilities_ rather than roles:

| Accountability | Accountable for                                                                                  |
| -------------- | ------------------------------------------------------------------------------------------------ |
| Product Owner  | maximizing the value of the product, mostly by managing the Product Backlog                      |
| Scrum Master   | Establishing Scrum as defined in the Guide and the Scrum Team's effectiveness                    |
| Developers     | Creating a usable Increment every Sprint, planning the Sprint and meeting the Definition of Done |

**The five events (Scrum Guide 2020).** The Sprint is the container for all other events. Maximum timeboxes below are for a one-month Sprint; shorter Sprints usually get shorter events.

| Event                | Purpose                                                                     | Timebox           |
| -------------------- | --------------------------------------------------------------------------- | ----------------- |
| Sprint               | A fixed-length period in which ideas are turned into value                  | One month or less |
| Sprint Planning      | Decide why this Sprint is valuable (Sprint Goal), what can be done, and how | Up to 8 hours     |
| Daily Scrum          | Inspect progress toward the Sprint Goal and adapt the plan for the next day | 15 minutes        |
| Sprint Review        | Inspect the outcome with stakeholders and decide what to do next            | Up to 4 hours     |
| Sprint Retrospective | Plan ways to improve quality and effectiveness                              | Up to 3 hours     |

Backlog refinement is an ongoing activity, not a formal event.

**The three artifacts and their commitments (Scrum Guide 2020).** Each artifact has a commitment that makes progress measurable:

| Artifact        | What it is                                                                              | Commitment         |
| --------------- | --------------------------------------------------------------------------------------- | ------------------ |
| Product Backlog | An emergent, ordered list of what is needed to improve the product                      | Product Goal       |
| Sprint Backlog  | The Sprint Goal, the items selected for the Sprint, and a plan to deliver them          | Sprint Goal        |
| Increment       | A concrete step toward the Product Goal that is usable and meets the Definition of Done | Definition of Done |

**Done vs. not done.** Under the 2020 Guide, work that doesn't meet the Definition of Done can't be part of an Increment and can't be shown at the Sprint Review as finished. It goes back to the Product Backlog.

## Ben Day's take

**"Scrum in 20 Minutes or Less"** is Ben's quickest walkthrough of the framework. Despite the title it runs about 15 minutes. He builds it around Scrum.org's well-known Scrum diagram and covers the Sprint, the four events inside it, timebox lengths, the three roles and the three artifacts, ending with a big-picture view. These notes come from the chapter list and description (no transcript was available), so his exact timebox numbers aren't captured here; the table above uses the Scrum Guide.

Two things stand out:

- **Done is the center.** The longest chapter is titled "Done vs Not Done: The Secret to Scrum". The same theme runs through nearly everything he has published since. In his VSLive 2026 workshop slides he calls the Definition of Done the most underrated concept in software delivery.
- **Older wording.** The video (2024) uses "roles" and "Development Team". The 2020 Guide says "accountabilities" and "Developers". Use the Guide for exact definitions.

His later essays add an important lens. In "Scrum Has Too Many Meetings" he argues each event exists to do a _job_: Planning agrees what's next, the Daily Scrum spots what's stuck, the Review gets feedback on done work, the Retro improves the process on purpose. He uses Chesterton's fence: understand why a fence is there before you remove it. And in "Why Does Scrum Suck?" he points out that much of what people call Scrum (story points, velocity, planning poker) isn't in the Guide at all.

## In practice

- **Draw the map.** After watching, sketch the accountabilities, events and artifacts from memory on one page. Anything you can't place, look up in the Guide.
- **Name who holds each accountability** on your team. Gaps (no real PO) or overlaps (the manager acting as PO and SM) will hurt later.
- **Agree on a Definition of Done first.** Ben treats it as the secret to Scrum, so make it the first agreement your team writes down.
- **Book the events with end times** and, for each one, write one sentence on what job it does for your team.

_Small example:_ a four-person student team building a course-registration app picks two-week Sprints. They agree "done" means merged to main, tested, and running on the shared demo server. At the Review they only show items that meet that bar; the half-finished login screen waits.

## Pitfalls

- **Learning the diagram but not the purpose.** Events held for their own sake turn into what Ben calls a ritual tax.
- **Partial credit.** "90% done" items counted as progress hide the real state of the product.
- **Mixing up the Guide and the folklore.** Check the Guide before saying "Scrum requires X".
- **Treating an overview as depth.** A 15-minute tour won't teach facilitation or how to help a struggling team. The rest of this roadmap does that.

## Further reading

- [The Scrum Guide 2020](https://scrumguides.org/scrum-guide.html)
- [GitHub Projects, Part 1: Scrum with GitHub (links this video as background)](https://www.benday.com/blog/github-projects-01-intro)
- ["Scrum Has Too Many Meetings." So Stop Doing Them.](https://www.benday.com/blog/scrum-has-too-many-meetings-so-stop-doing-them)
- [Why Does Scrum Suck?](https://www.benday.com/blog/why-does-scrum-suck)

## Videos

- [Scrum in 20 Minutes or Less](https://www.youtube.com/watch?v=uhxZcq1RRwM) (15:25)

### Related videos

- ["Scrum Has Too Many Meetings." So Stop Doing Them.](https://www.youtube.com/watch?v=Zcn1avMFqTs) (9:18) - see [The Sprint & Scrum Events](../../scrum/the-sprint-and-scrum-events/the-sprint-and-scrum-events.md)
- [Technical Project Management: Quick Start - The Five Essentials](https://www.youtube.com/watch?v=nrJzxKe3coA) (14:07) - see [Definition of Done & the Increment](../../scrum/definition-of-done-and-increment/definition-of-done-and-increment.md)
- [Why Does Scrum Suck? (And what do we do about it?)](https://www.youtube.com/watch?v=r_kNTbsJqNs) (9:39) - see [Agile and Empiricism](../../scrum/agile-and-empiricism/agile-and-empiricism.md)
