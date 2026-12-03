# Agile and Empiricism

Before you learn Scrum's roles, events and artifacts, it helps to know _why_ they exist. Scrum is one way of putting agile thinking into practice, and underneath it sits one simple idea: **empiricism**. You don't pretend to know everything up front. You do a small piece of work, look at the result, and adjust. Every part of Scrum exists to keep that loop short and honest.

## The essentials

**Agile in one paragraph (widely accepted practice).** The Agile Manifesto (2001) is a short statement written by a group of software practitioners. It values individuals and interactions, working software, customer collaboration and responding to change more than processes and tools, comprehensive documentation, contract negotiation and following a plan. It does not say the items on the right are worthless, only that the items on the left matter more. Scrum, Kanban and XP are frameworks and practices that grew up around these values.

**Empiricism (Scrum Guide 2020).** The Scrum Guide says Scrum is founded on empiricism and lean thinking. Empiricism means knowledge comes from experience and decisions are made based on what is observed. Lean thinking means reducing waste and focusing on the essentials. Scrum uses an iterative, incremental approach to make results more predictable and to control risk.

**The three pillars (Scrum Guide 2020):**

| Pillar       | What it means                                                                            | What breaks without it                                      |
| ------------ | ---------------------------------------------------------------------------------------- | ----------------------------------------------------------- |
| Transparency | The work and the process are visible to the people doing the work and those receiving it | You inspect a picture that isn't true, so decisions are bad |
| Inspection   | Artifacts and progress toward goals are checked often                                    | Problems are found late, when they are expensive            |
| Adaptation   | When something is off, the process or the product is adjusted as soon as possible        | Inspection becomes a ritual that changes nothing            |

The Guide also notes that adaptation becomes harder when the people involved aren't empowered or self-managing. Keep that in mind: it is exactly where Ben Day says many teams went wrong.

## Ben Day's take

Ben is a former Scrum trainer, and his recent videos are an honest look at why so many teams now roll their eyes at Scrum. He says trainers like himself share some of the blame.

**There are two Scrums.** In "Why Does Scrum Suck?" he contrasts _Scrum on paper_ (the Scrum Guide, which is short and has been getting lighter; the 2020 edition aimed to be "minimally sufficient" and dropped the three Daily Scrum questions) with what he calls _feral, free-range Scrum_: the meeting-heavy folklore the industry built around it. Story points, velocity, planning poker, story mapping, dot voting and retro icebreakers are all add-ons, not Scrum Guide requirements. Most of the pain people feel lives in the folklore version.

**Scrum was a mirror.** A recurring line in his work: Scrum didn't slow your team down, it showed you how slow you already were. In his VSLive 2026 workshop slides he describes organizations that "shot the X-ray machine" instead of treating the fracture. Velocity became a target, ceremonies became compliance, and then transparency was removed and the method blamed.

**Inspect without adapt.** In "Vibe-Process" he calls this the most damaging pattern. Teams got a retro every two weeks that showed them their problems (sometimes problems caused by their bosses) without the authority or support to fix anything. That is empiricism with the third pillar missing.

**Vibe-process.** Many organizations then dropped Scrum and, with it, the whole feedback loop. What replaced it was "nothing in particular". Bad signal turned into no signal, which he describes as flying blind.

**Steal the good ideas.** His advice is to stop worrying about Scrum as a brand and keep what worked: done, working software; fast feedback; the metrics "mirror"; and focus with low work in progress. He sums up a working process as being able to answer five questions:

1. What are we going to work on?
2. Are we working on the right things?
3. What are we working on right now?
4. Are we getting anything done?
5. Are we on track, and when will it be done?

In his GitHub Projects series he shortens this to the "All-New Three Questions": what will we work on, what are we working on now, and are we on track? A good setup answers them without a meeting.

**Two disciplines.** Get serious about "done" (unfinished work is inventory, not progress), and stop starting, start finishing.

## In practice

- **Scrum Master:** check all three pillars. Is the board true (transparency)? Do we look at it often (inspection)? Did anything change after the last retro (adaptation)? If the team can't remove a blocker itself, escalating it is your job.
- **Product Owner:** make sure the five questions each have a concrete answer: the ordered backlog, the board, the done column, recent finish dates.
- **Team:** try Ben's quick vibe-process test. Can you say your average start-to-finish time per item? If nobody knows, you are probably flying blind.
- **Everyone:** list your current practices and mark which ones the Scrum Guide actually requires. Talk about whether the add-ons still earn their keep.

## Pitfalls

- **Ritual without reason.** Running the events because "Scrum says so" while nothing is ever finished or changed.
- **Throwing out the loop with the framework.** Dropping Scrum is fine in Ben's view; dropping feedback is not.
- **Blaming the mirror.** Uncomfortable data (low throughput, lots of half-done work) is the tool working, not failing.
- **Confusing the Guide with folklore.** "Scrum makes us do planning poker" is not true.
- **Commercial note.** Many of Ben's posts end with a plug for Honest Cheetah, his own forecasting tool. The ideas here don't depend on it.

## Further reading

- [The Scrum Guide 2020](https://scrumguides.org/scrum-guide.html)
- [Manifesto for Agile Software Development](https://agilemanifesto.org/)
- [Why Does Scrum Suck?](https://www.benday.com/blog/why-does-scrum-suck)
- [Vibe-Process: What Replaced Scrum](https://www.benday.com/blog/vibe-process-what-replaced-scrum)
- [5 Reasons to Care About Scrum Now That Waterfall's Dead (2016)](https://benday.com/blog/5-reasons-to-care-about-scrum-now-that-waterfalls-dead)
- [Why Does Everyone Suddenly Hate Agile? (VSLive 2026 workshop, Module 2)](https://www.benday.com/blog/vslive-vegas-2026-why-everyone-hates-agile-workshop)

## Videos

- [Why Does Scrum Suck? (And what do we do about it?)](https://www.youtube.com/watch?v=r_kNTbsJqNs) (9:39)
- [Vibe-Process: What Replaced Scrum (and Why It's Not Working)](https://www.youtube.com/watch?v=V75Hbbwd0z0) (9:07)

### Related videos

- ["Scrum Has Too Many Meetings." So Stop Doing Them.](https://www.youtube.com/watch?v=Zcn1avMFqTs) (9:18) - see [The Sprint & Scrum Events](../../scrum/the-sprint-and-scrum-events/the-sprint-and-scrum-events.md)
- [GitHub Projects in 2026, Part 1: It Can Do Anything...](https://www.youtube.com/watch?v=VmFImmXY7Vo) (12:43) - see [GitHub Projects Setup](../../tooling/github-projects-setup/github-projects-setup.md) (introduces "agile-ish" and the All-New Three Questions)
