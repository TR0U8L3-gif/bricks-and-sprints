# Definition of Ready & Acceptance Criteria

Before a team starts an item, it helps to know two things. Is this item understood well enough to start? And how will we know this particular item works? A Definition of Ready answers the first question. Acceptance criteria answer the second. Both are popular, but neither comes from the Scrum Guide, so it's worth being clear about what they are and what they aren't.

## The essentials

- **DoR is not in the Scrum Guide (Scrum Guide 2020).** The 2020 Guide has no Definition of Ready. The closest it comes: items that can be Done by the Scrum Team within one Sprint are deemed ready for selection in Sprint Planning, and they usually reach that state through refinement.
- **What a DoR usually contains (common practice).** A short checklist the team agrees on, for example: the goal and the user who benefits are clear; acceptance criteria exist; the item is small enough to finish in a few days; known dependencies are resolved or visible; the team has talked about it at least once. Many teams use the INVEST checklist (Independent, Negotiable, Valuable, Estimable, Small, Testable) as a starting point.
- **Acceptance criteria (common practice).** These are conditions specific to one backlog item. A common style is "Given / When / Then". They describe behavior, not implementation. They are also not in the Scrum Guide, though the Guide does say items get more detail through refinement.
- **AC vs DoD.** Acceptance criteria are different for every item ("a student can filter by weekday"). The Definition of Done applies to every item ("reviewed, merged, tests pass, deployed"). An item is finished only when it meets both. The DoD is covered in [Definition of Done & the Increment](../../scrum/definition-of-done-and-increment/definition-of-done-and-increment.md).
- **The risk of a DoR (widely discussed).** A strict DoR can turn into a stage gate where items wait until every question is answered. That brings back the up-front, document-heavy thinking agile was meant to replace.

## Ben Day's take

Ben has no dedicated video or post on a Definition of Ready or on writing acceptance criteria, so his material here is limited. What he does offer:

- **Acceptance criteria as a splitting signal.** The first of his six splitting questions in TPM #7 is "What are the acceptance criteria?" Six criteria might really be three requirements.
- **Four states of backlog items.** In TPM #2 he says items on the list fall into four states: Ready, Refined, Accepted and Vision. His notes don't define each state, so don't read a formal DoR into it.
- **Goals before implementation.** TPM #3 and #4 push for requirements that say who benefits and what they get, with technical detail in the description. That is a good base for acceptance criteria, which should also describe outcomes.
- **Scope creep and "done".** He argues that scope creep happens when nobody is sure what "done" looks like for an item. Clear acceptance criteria help with that.
- **In GitHub Projects.** In Part 3 of his 2026 series he writes an acceptance-criteria section into the issue's Markdown description, and admits his sample criteria are weak. Draft issues are for quick, half-formed ideas. He promotes them to real issues once the work is real and ready to share. Treating that promotion as a "ready" gate is an interpretation, not his wording.
- **Refinement's job.** In "Scrum Has Too Many Meetings" he describes refinement as making sure work is ready before it starts. That is the outcome a DoR aims for, without needing a formal checklist.

## In practice

- **Team:** if you try a DoR, keep it to five lines or fewer and review it in a Retrospective after a few Sprints. Drop items that never catch anything.
- **Product Owner:** write two to five acceptance criteria for each item near the top of the backlog, in plain language, before refinement. Let the Developers sharpen them.
- **Developers:** if an item has many acceptance criteria, ask whether it is really several items (Ben's TPM #7 question).
- **Scrum Master:** watch whether the DoR is helping conversations or blocking them. If items wait weeks for "readiness", relax it.
- **In GitHub:** add an "Acceptance criteria" heading with a bullet list to each issue description, and convert drafts to real issues when they are ready to work on.

_Tiny example:_ "Students can see today's classes." Acceptance criteria: shows only today's classes; shows room and time; shows "No classes today" when empty. The DoD (reviewed, merged, tested, deployed) still applies on top.

## Pitfalls

- **Treating the DoR as Scrum.** It isn't in the Guide. Don't let anyone use it as a compliance stick.
- **DoR as a wall.** "We can't start until everything is known" brings back waterfall.
- **Acceptance criteria that describe code** ("uses a REST endpoint") instead of behavior.
- **Confusing AC with the DoD.** Passing acceptance criteria doesn't make an item done if it isn't merged and tested.
- **Too many criteria** in one item. Split it.

## Further reading

- [Technical Project Management #2: Your Requirements List Is a Negotiating Tool](https://benday.com/blog/technical-project-management-2-your-requirements-list-is-a)
- [Technical Project Management #7: "This Can't Be Split Any Further"](https://benday.com/blog/technical-project-management-7-this-cant-be-split-any)
- [GitHub Projects in 2026, Part 3 (acceptance criteria in issue descriptions)](https://www.benday.com/blog/github-projects-2026-part-3-your-first-project-draft-issues-to-real-issues)
- [Requirement Details, Markdown, and Estimates (2025)](https://www.benday.com/blog/github-projects-requirement-details-markdown-and-estimates)
- [Converting Draft to Real Issues + Issue Types (2025)](https://www.benday.com/blog/github-projects-converting-draft-to-real-issues-issue-types)
- [The Scrum Guide 2020](https://scrumguides.org/scrum-guide.html)

## Videos

_No video on the channel is primarily about a Definition of Ready or acceptance criteria. These related videos touch on them:_

- [GitHub Projects in 2026, Part 3: Your First Project, From Draft Issues to Real Issues](https://www.youtube.com/watch?v=h-rDsg1loNA) (13:04)
- [GitHub Projects: Converting Draft to "Real" Issues + Issue Types (Demo)](https://www.youtube.com/watch?v=rAnQkYk9nAM) (7:20)
- [GitHub Projects: Requirement Details, Markdown, and Estimates (Demo)](https://www.youtube.com/watch?v=N49LNfPw83k) (7:40)
  - _Short description only: editing item details in Markdown, plus a sizing discussion._
- [Technical Project Management #7: "This Can't Be Split Any Further" (Yes It Can)](https://www.youtube.com/watch?v=PHNZjLMLoQ8) (12:50)
