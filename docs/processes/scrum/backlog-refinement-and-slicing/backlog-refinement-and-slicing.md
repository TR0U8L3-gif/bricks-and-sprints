# Backlog Refinement & Slicing

A Product Backlog is only useful if the items near the top are ready to work on. Refinement is how they get there: the team and the Product Owner talk through upcoming items, clarify them, split them and size them. Slicing, the craft of cutting a big requirement into small pieces that each still deliver value, is the most important skill in that conversation.

## The essentials

- **What refinement is (Scrum Guide 2020).** Refinement means breaking Product Backlog items down and defining them further, into smaller, more precise items. It adds details such as a description, order and size.
- **It is ongoing, not an event (Scrum Guide 2020).** The Guide lists five events (the Sprint, Sprint Planning, Daily Scrum, Sprint Review, Sprint Retrospective). Refinement is not one of them. In practice, many teams hold a short, regular refinement session anyway, and a common rule of thumb is to spend no more than about 10% of the team's capacity on it (widely accepted practice, not in the 2020 Guide).
- **Who sizes (Scrum Guide 2020).** The Developers who will do the work are responsible for sizing. The Product Owner may influence them by helping them understand trade-offs.
- **Ready for selection (Scrum Guide 2020).** Items the team can get Done within one Sprint are considered ready for selection in Sprint Planning. They usually reach that level of clarity through refinement.
- **Vertical slicing (common practice).** A good slice cuts through every layer (UI, logic, data) and gives a user something they can see or use. Teams often check slices against INVEST: Independent, Negotiable, Valuable, Estimable, Small, Testable.

## Ben Day's take

Ben treats small requirements as one of the biggest levers a team has.

- **2-4 day items.** In his Quick Start he says to skip estimation drama at first and simply split work into chunks the team thinks will take 2-4 days. If someone says "two weeks", split further.
- **Why small wins.** TPM #5 lists seven reasons: lower delivery risk, faster feedback, faster flow (Little's Law), flexibility, trust from stakeholders, wins for the team, and seeing trouble early. With a three-week item you may not know you are in trouble until around day 12; with small items you know in two or three days. The cost of being wrong grows with how long you were wrong.
- **The apple analogy.** It's the same amount of work, eaten in manageable bites. He also uses it in TPM #6: requirements that must ship together graduate into a _feature_, but each bite should still be finishable on its own.
- **"This can't be split any further" (TPM #7).** He argues that usually means "we haven't figured out how yet". His six splitting questions:
  1. What are the acceptance criteria? (Six criteria might be three requirements.)
  2. What's the core ask?
  3. Can we reduce scope?
  4. What are the unknowns?
  5. What would you demo?
  6. Is this a technical or a functional split? (Prefer functional.)
- **Spikes.** He is skeptical of spikes because, by definition, they deliver no value. He suggests "low confidence, but let's go" instead, and bailing out after a day or two if it isn't working. Feature branches make that safe.
- **Splitting is a team issue.** If an item is too big for one person, think _team_. Recurring "chewability" problems can mean the team composition is wrong.
- **Size still matters without estimates.** In "Why Size Doesn't Matter" he stresses that not estimating does not mean not splitting. Aim for reasonable consistency.
- **What refinement is for.** In "Scrum Has Too Many Meetings" refinement's job is to get upcoming work understood and small. Drop it without replacing that job and you get a "moldy backlog". He links a separate post arguing for short, regular refinement.

## In practice

- **Product Owner:** bring the top items early, with the goal ("who benefits, and what do they get?") stated clearly. Keep the backlog pruned so refinement time goes to items that matter.
- **Developers:** run the six splitting questions on anything that feels bigger than 2-4 days. Ask "what would we demo?" for each slice.
- **Scrum Master:** keep refinement short and regular instead of one long, painful session. Watch for items that keep "not fitting" and raise the team-composition question if needed.
- **Everyone:** after a few Sprints, look at how long items actually took. If many run past two weeks, slice harder.

_Tiny example:_ "Students can manage their timetable" becomes three slices: see today's classes, see the weekly view, get notified about room changes. Each one can be demoed on its own.

## Pitfalls

- **Layer-cake splits** ("build the database", "build the API") that deliver nothing usable until the last layer lands.
- **Endless refinement** that tries to answer every question up front. Refine just enough to start.
- **Treating refinement as the PO's homework.** The Developers own sizing and know where the splits are.
- **Spikes as a habit.** A string of research tasks can hide the fact that nothing is getting done.
- **Skipping it entirely,** which pushes requirement debates into the middle of the Sprint.

## Further reading

- Technical Project Management #5: Why Small Requirements Win: <https://benday.com/blog/technical-project-management-5-why-small-requirements-win>
- Technical Project Management #7: "This Can't Be Split Any Further": <https://benday.com/blog/technical-project-management-7-this-cant-be-split-any>
- Sleeping Your Way to a Better Backlog: <https://www.benday.com/blog/sleeping-your-way-to-a-better-backlog>
- "Scrum Has Too Many Meetings." So Stop Doing Them.: <https://www.benday.com/blog/scrum-has-too-many-meetings-so-stop-doing-them>
- Why Size Doesn't Matter: <https://benday.com/blog/why-size-doesnt-matter-flow-metrics-explained>
- The Scrum Guide 2020 (Product Backlog section): <https://scrumguides.org/scrum-guide.html>

## Videos

- [Technical Project Management #5: Why Small Requirements Win](https://www.youtube.com/watch?v=irFI7BjJz_Y) (10:02)
- [Technical Project Management #7: "This Can't Be Split Any Further" (Yes It Can)](https://www.youtube.com/watch?v=PHNZjLMLoQ8) (12:50)
- [How to Eat an Apple / Why Break Your Work Into Chunks?](https://www.youtube.com/watch?v=R39vu0ajvMA) (7:26)
  - _Part of the 2023 flow-metrics course; these notes have only its title, so its content isn't summarized here._

### Related videos

- [Technical Project Management: Quick Start - The Five Essentials](https://www.youtube.com/watch?v=nrJzxKe3coA) (14:07)
- [Technical Project Management #6: Features vs. Requirements vs. Things That Never End](https://www.youtube.com/watch?v=y-TA9suGgvg) (10:04)
- [Why Size Doesn't Matter | Flow Metrics Explained](https://www.youtube.com/watch?v=vDRd_HfmwYg) (4:54)
- ["Scrum Has Too Many Meetings." So Stop Doing Them.](https://www.youtube.com/watch?v=Zcn1avMFqTs) (9:18)
