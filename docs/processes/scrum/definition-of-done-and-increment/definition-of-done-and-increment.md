# Definition of Done & the Increment

Every Scrum Team needs an honest answer to a simple question: is this finished or not? The Increment is the finished, usable product a team builds, and the Definition of Done is how the team decides what makes it in. Get this right and progress becomes visible and trustworthy. Get it wrong and you get "almost done" work piling up, plus hidden technical debt.

## The essentials

- **The Increment (Scrum Guide 2020).** An Increment is a concrete stepping stone toward the Product Goal. Each one adds to all prior Increments and is thoroughly verified, so they all work together. To provide value, it must be usable.
- **More than one per Sprint (Scrum Guide 2020).** Several Increments may be created within a Sprint. An Increment can be delivered to stakeholders before the Sprint ends. The Sprint Review should never be treated as a gate to releasing value.
- **The Definition of Done (Scrum Guide 2020).** The DoD is a formal description of the state of the Increment when it meets the quality measures required for the product. It is the _commitment_ that belongs to the Increment artifact.
- **Born the moment it's Done (Scrum Guide 2020).** When a Product Backlog item meets the DoD, an Increment is born. If an item doesn't meet the DoD, it cannot be released or even presented at the Sprint Review. It goes back to the Product Backlog for future consideration.
- **Who sets it (Scrum Guide 2020).** If the organization has a DoD standard, every team follows it as a minimum. Otherwise the Scrum Team creates one that fits the product. Several teams working on the same product share one DoD.
- **DoD vs acceptance criteria (common practice).** The DoD applies to every item; acceptance criteria are specific to each item (see [Definition of Ready & Acceptance Criteria](../../scrum/definition-of-ready-and-acceptance-criteria/definition-of-ready-and-acceptance-criteria.md)).

## Ben Day's take

The DoD is one of Ben's most consistent themes.

- **"Done vs not done" is the secret.** In "Scrum in 20 Minutes or Less" the longest chapter is titled "Done vs Not Done: The Secret to Scrum".
- **Define done (Quick Start, essential #4).** Write it down and make it comprehensive. A clear DoD prevents "90% done syndrome" and stops new technical debt: if passing tests is on the list, nobody can skip the tests. His sample DoD:
  - code written, reviewed and **merged** to main (still on a branch means not done)
  - automated unit and integration tests where possible, plus manual verification
  - no new bugs, and code coverage maintained or improved
  - an automated build on every commit, from day one
  - deployed to a production-like environment, with automated deployment to production as the "holy grail"
  - print it and put it on the wall
- **Finish dates follow the DoD.** An item's finish date is when it meets the DoD. Ninety-nine percent done is not done, and that matters later for throughput and cycle time.
- **The DoD Test (Quick Start and TPM #8).** For every item on your DoD, ask who does it and whether that person is on the team. If not, you have a built-in handoff. For example, with QA as a separate team, every requirement waits in a testing queue. He puts it as "team boundaries determine dependency boundaries".
- **DoD at the requirement level.** In TPM #6 he says the DoD always lives at the requirement level, not at the feature or epic level.
- **Undone work is inventory.** In "Vibe-Process" he argues that what most teams missed was a focus on done. Work that isn't done is inventory, not progress.
- **Automate it.** In his GitHub Projects series, GitHub Actions can enforce the DoD before a pull request merges.
- **The Short.** "Fix a Failing Project: What does DONE mean?" is a 1:39 Short. These notes have only its title.

## In practice

- **Team:** write your DoD before the first Sprint, keep it visible, and revisit it in Retrospectives. Tighten it over time.
- **Scrum Master:** run the DoD Test. List every DoD item, write who does it, and circle anyone outside the team. Make those handoffs and their waiting time visible.
- **Product Owner:** only accept, show or release work that meets the DoD. Don't let "done except testing" count.
- **Developers:** automate as many DoD checks as you can (build, tests, coverage) so the pipeline enforces them.
- **Leaders:** if the DoD Test exposes a dependency you can't remove, track what it costs and build a business case.

_Tiny example:_ A student team's DoD is "reviewed, merged, tests pass, deployed to the demo server". The DoD Test shows only the tutor can deploy, so that's a handoff. They ask for deploy access.

## Pitfalls

- **"Done on my machine" or "done on my branch".** Not merged means not done.
- **A DoD that lives in someone's head.** If it isn't written down, people will disagree about it.
- **Quietly lowering the bar** under deadline pressure. That ships debt and hides problems.
- **Showing undone work at the Sprint Review.** The Guide says not to.
- **Ignoring DoD Test results.** A separate QA or ops team is a structural delay, not bad luck.

## Further reading

- [Technical Project Management: Quick Start - The Five Essentials](https://benday.com/blog/technical-project-management-quick-start-the-five-essentials)
- [Technical Project Management #8: What Is a Team?](https://benday.com/blog/technical-project-management-8-what-is-a-team)
- [Sample Definition of Done for a Scrum team (2015)](https://www.benday.com/2015/09/11/sample-definition-of-done-dod-for-a-scrum-team/)
- [Vibe-Process: What Replaced Scrum](https://benday.com/blog/vibe-process-what-replaced-scrum)
- [GitHub Projects in 2026, Part 2 (automation enforcing done)](https://www.benday.com/blog/github-projects-2026-part-2-why-projects-and-issues-feel-weird)
- [The Scrum Guide 2020 (Increment and Definition of Done)](https://scrumguides.org/scrum-guide.html)

## Videos

- [Technical Project Management: Quick Start - The Five Essentials](https://www.youtube.com/watch?v=nrJzxKe3coA) (14:07)
- [Fix a Failing Project: What does DONE mean? #shorts #softwaredevelopment](https://www.youtube.com/watch?v=MO5QdOMXDT4) (1:39)
  - _Known by title only; content not summarized._

### Related videos

- [Scrum in 20 Minutes or Less](https://www.youtube.com/watch?v=uhxZcq1RRwM) (15:25)
- [Technical Project Management #8: What Is a Team?](https://www.youtube.com/watch?v=LO3t61_hP10) (9:32)
- [Technical Project Management #6: Features vs. Requirements vs. Things That Never End](https://www.youtube.com/watch?v=y-TA9suGgvg) (10:04)
- [Vibe-Process: What Replaced Scrum (and Why It's Not Working)](https://www.youtube.com/watch?v=V75Hbbwd0z0) (9:07)
