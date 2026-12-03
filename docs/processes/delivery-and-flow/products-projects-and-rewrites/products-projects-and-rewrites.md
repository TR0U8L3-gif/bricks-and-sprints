# Products, Projects and Rewrites

Is your team working on a _project_ (deliver this scope by this date, then disband) or a _product_ (keep improving something that users rely on)? Scrum assumes the second. The answer affects how you plan, how you measure success, and how you handle the moment when someone says "the old system is a mess, let's rewrite it". This topic covers the product/project distinction and Ben Day's warnings about rewrite projects.

## The essentials

**What the Scrum Guide 2020 says:**

- **A product is a vehicle to deliver value.** It has a clear boundary, known stakeholders, and well-defined users or customers. A product can be a service, a physical product or something more abstract.
- The **Product Goal** describes a future state of the product and is the long-term objective for the Scrum Team. The Product Backlog emerges to define what will fulfill it.
- The **Product Owner** is accountable for maximizing the value of the product resulting from the team's work.
- Each Sprint produces at least one useful **Increment**, so value is delivered in small steps rather than at the end.

**Widely accepted practice (product vs. project thinking):**

| Project thinking                       | Product thinking                                              |
| -------------------------------------- | ------------------------------------------------------------- |
| Fixed scope, budget and end date       | Ongoing, evolves with users' needs                            |
| Team assembled, then disbanded         | Long-lived, stable team                                       |
| Success = on time, on budget, in scope | Success = outcomes (adoption, fewer support tickets, revenue) |
| Big plan up front                      | Small increments, frequent feedback                           |

Projects still exist inside product work (a migration, a launch), but agile teams generally do better when funding and teams follow products.

**Rewrites (general industry knowledge, not from the Scrum Guide).** Full rewrites have a long reputation for running late; Joel Spolsky's 2000 essay "Things You Should Never Do" is a well-known warning. A common alternative is incremental replacement, often called the "strangler fig" approach, where new pieces gradually replace parts of the old system while it keeps running.

## Ben Day's take

**Rewrites are a hubris factory.** In Dev Team Economics #1 and its long companion post "Beware the Rewrite Project (2026)", Ben says rewrites look easy: you know the business, you have the team, and the old app proves it can be done. That familiarity creates overconfidence, and overconfidence kills discipline. Rewrites fail through overconfidence, not incompetence.

**Two dysfunctions that sink them.** Stakeholders say there's no need to prioritize, the team should just build what the old app does. Developers give optimistic estimates or none at all. Together these remove both prioritization and tracking.

**"Just build it all" recreates bloat.** He calls this attitude applied defeatism. It rebuilds features nobody can show are used; his example is a user called Gladys and an "export to Lotus 1-2-3" feature. If you can't say who uses a feature and why, cut it.

**It's a new application.** His key mental shift: every "exactly like v1... except X" is a new requirement. Treat the old app as a reference, not a blueprint, and run the work like a new product with an ordered list, small chunks and incremental delivery. Or question whether a rewrite is needed at all.

**Sunk cost.** When someone says "we've already spent $2M", the only rational question is whether continuing is the best use of the next dollar.

**The habits come along.** A rewrite resets the clock but doesn't fix the habits that created the technical debt in the first place.

**Warning signs:** checked-out stakeholders, vague or missing estimates, and no progress tracking.

**Language (titles only).** Two Words for Leaders Shorts touch this topic: "Projects vs Products" and "Stop Saying 'Rework' When You Mean 'New Requirement'". _They're known only by title, so their content isn't summarized here._

## In practice

- **Product Owner:** define the product's boundary, users and Product Goal. If you can't, you may be running a project in Scrum clothing.
- **Facing a rewrite proposal:** build a prioritized feature list from scratch. For each old feature, ask who uses it and why. Deliver the most valuable slice first.
- **Consider incremental replacement** before a big-bang rewrite.
- **Track progress from day one** with finished items and dates ([Flow Metrics](../../delivery-and-flow/flow-metrics/flow-metrics.md)), so you know early if it's slipping.
- **Scrum Master:** when you hear "it's just like the old one", ask what's different. Each difference is a requirement.
- **Leaders:** judge continuation on future value, not money already spent.

## Pitfalls

- **Feature parity as the goal.** It guarantees you rebuild things nobody needs.
- **No incremental delivery.** Rewrites that ship only at the end hide risk until it's too late.
- **Disbanding teams after each project.** You lose the knowledge that makes the next change cheaper.
- **Blaming the old code alone.** Without changing how you work, the new system will drift the same way.

## Further reading

- [The Scrum Guide 2020 (Product Goal, Product Owner)](https://scrumguides.org/scrum-guide.html)
- [Beware the Rewrite Project (2026, long-form)](https://benday.com/blog/beware-the-rewrite-project-2026)
- [Dev Team Economics #1: Beware the Rewrite Project](https://benday.com/blog/dev-team-economics-1-beware-the-rewrite-project)
- [TPM #6: Features vs. Requirements vs. Things That Never End](https://benday.com/blog/technical-project-management-6-features-vs-requirements-vs)
- [Tag](https://benday.com/blog/tag/dev-team-economics)

## Videos

- [Dev Team Economics #1: Beware the Rewrite Project](https://www.youtube.com/watch?v=6hYHtlqpf8I) (8:41)

### Related videos

- [Words for Leaders: Projects vs Products #shorts](https://www.youtube.com/watch?v=jgSKqqz3YcY) (1:24) - see [Leadership Language](../../leadership-and-culture/leadership-language/leadership-language.md) (_known by title only_)
- [Words for Leaders: Stop Saying "Rework" When You Mean "New Requirement" #shorts #projectmanagement](https://www.youtube.com/watch?v=Do6Btrp4Q9g) (1:32) - see [Leadership Language](../../leadership-and-culture/leadership-language/leadership-language.md) (_known by title only_)
- [Technical Project Management #6: Features vs. Requirements vs. Things That Never End](https://www.youtube.com/watch?v=y-TA9suGgvg) (10:04) - see [User Stories and Requirements](../../scrum/user-stories-and-requirements/user-stories-and-requirements.md)
