# User Stories and Requirements

A backlog is only as useful as the items on it. If the people paying for the product can't read your backlog, they can't help you order it, and if the team can't tell when an item is finished, scope creeps. This topic covers how to write backlog items that people understand and that the team can actually deliver.

## The essentials

**What the Scrum Guide says (Scrum Guide 2020).** The Guide uses the neutral term _Product Backlog item_ (PBI). It says refinement adds attributes such as a description, order and size, and that these vary by domain. It doesn't require user stories, acceptance criteria templates or any particular format. The Product Owner is accountable for creating and clearly communicating backlog items.

**User stories (widely accepted practice, not in the Guide).** A user story is a short, plain-language description of something a user needs, written from their point of view. The most common template, from the early XP and agile community, is:

> As a _[type of user]_, I want _[some capability]_ so that _[some benefit]_.

Two popular guides go with it:

- **The 3 Cs** (Ron Jeffries): the _Card_ is a short reminder, the _Conversation_ is where the real detail is worked out, and the _Confirmation_ is the tests or acceptance criteria that show it's done.
- **INVEST** (Bill Wake): good stories are Independent, Negotiable, Valuable, Estimable, Small and Testable.

**Common hierarchies (widely accepted practice).** Many tools offer layers such as epic -> feature -> story -> task. These are tool conventions, not Scrum requirements.

## Ben Day's take

Ben's Technical Project Management episodes #3, #4 and #6 are essentially a short course on writing requirements.

**Requirements should tell a story (TPM #3).** His readability test: can someone outside the team understand your list? Technical jargon shuts people out; story-shaped requirements invite collaboration. He says they do three things: build trust, make validation possible and keep you flexible. Think of each requirement as a scene with a protagonist, an intention and an outcome. If you can't say who benefits, it isn't a story. He separates goals from implementations: write down the goal and discover the implementation, so the goal stays fixed while the implementation can flex. His jazz analogy: know the tune; don't write out the solo. He also notes that scope creep happens when nobody is sure what "done" looks like.

**Technical gibberish vs. human-readable (TPM #4).** The central question is "who benefits, and what do they get?" He gives before-and-after rewrites, for example:

| Technical             | Human-readable                      |
| --------------------- | ----------------------------------- |
| Auth refactor         | Users can log in with Google        |
| Schema change         | Users can save favorite reports     |
| Bug #4523             | Customers don't see checkout errors |
| Stored-proc migration | Reports load in 3 seconds           |

The user-story template doesn't protect you: a technology name in the "I want" slot still explains nothing about value. Vague items like "improve performance" aren't good either; make them specific and testable. His "So What?" test: keep asking "so what?" until you reach an actual person. Put a human-readable title on the item and the technical details in the description, so stakeholders get business context and developers get technical context.

**Features vs. requirements vs. things that never end (TPM #6).** Most teams don't need elaborate epic/feature/story hierarchies; empty parent fields are fine. A _requirement_ is shippable functionality: if it ships alone and delivers value, it can be done. Requirements "graduate" into a _feature_ only when they must ship together. The Definition of Done always lives at the requirement level. Features and release coordination are, in his words, the PO's problem. His "End Test": if something never ends (security, UX, admin), it's a category or tag, not a backlog item.

**Size matters too.** His next episodes (TPM #5 and #7, [Backlog Refinement & Slicing](../../scrum/backlog-refinement-and-slicing/backlog-refinement-and-slicing.md)) argue that small requirements win and that "this can't be split" usually means "we haven't figured out how yet". One of his splitting questions is "what are the acceptance criteria?"; six criteria might really be three requirements.

## In practice

- **Rewrite five titles** on your backlog using "who benefits, and what do they get?". Move the technical notes into the description.
- **Run the So What? test** in refinement on any item that names a technology rather than an outcome.
- **Add confirmation.** For each item near the top, write two or three acceptance checks that show it's done.
- **Flatten the hierarchy.** If you have epics, features and stories nobody uses, drop the empty layers.
- **Turn never-ending items into tags.**
- **Product Owner:** read the backlog aloud to a stakeholder. If they're lost, the wording needs work.

_Small example:_ "Implement REST API" becomes "Students can see today's timetable on their phone". The technical approach goes in the description, and the item is now something a student could test.

## Pitfalls

- **Template worship.** Filling in "As a user, I want..." with jargon is still jargon.
- **The card as the spec.** A story is a reminder to talk, not a full requirement document.
- **No "who".** Items with no clear beneficiary are hard to value or order.
- **Solutions disguised as requirements.** Writing the implementation locks the team in too early.
- **Epics that never close.** Big umbrella items like "Security" never finish and hide real work.

## Further reading

- [The Scrum Guide 2020 (Product Backlog section)](https://scrumguides.org/scrum-guide.html)
- [Technical Project Management #3: Requirements Should Tell a Story](https://benday.com/blog/technical-project-management-3-requirements-should-tell-a)
- [Technical Project Management #4: Technical Gibberish vs. Human-Readable Requirements](https://benday.com/blog/technical-project-management-4-technical-gibberish-vs-human)
- [Technical Project Management #6: Features vs. Requirements vs. Things That Never End](https://benday.com/blog/technical-project-management-6-features-vs-requirements-vs)

## Videos

- [Technical Project Management #3: Requirements Should Tell a Story](https://www.youtube.com/watch?v=KDOKBmK1Jng) (9:34)
- [Technical Project Management #4: Technical Gibberish vs. Human-Readable Requirements](https://www.youtube.com/watch?v=Lu9g8jVhvrY) (9:25)
- [Technical Project Management #6: Features vs. Requirements vs. Things That Never End](https://www.youtube.com/watch?v=y-TA9suGgvg) (10:04)

### Related videos

- [Technical Project Management #5: Why Small Requirements Win](https://www.youtube.com/watch?v=irFI7BjJz_Y) (10:02) - see [Backlog Refinement & Slicing](../../scrum/backlog-refinement-and-slicing/backlog-refinement-and-slicing.md)
- [Technical Project Management #7: "This Can't Be Split Any Further" (Yes It Can)](https://www.youtube.com/watch?v=PHNZjLMLoQ8) (12:50) - see [Backlog Refinement & Slicing](../../scrum/backlog-refinement-and-slicing/backlog-refinement-and-slicing.md)
