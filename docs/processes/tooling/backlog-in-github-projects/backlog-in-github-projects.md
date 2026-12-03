# Backlog in GitHub Projects

With the project set up ([GitHub Projects Setup](../../tooling/github-projects-setup/github-projects-setup.md)), the first artifact to build is the Product Backlog. This topic recaps what the backlog is in Scrum, then shows how to build and maintain one in GitHub Projects the way Ben Day does it.

## The essentials

- **What it is.** _Scrum Guide 2020:_ the Product Backlog is an emergent, ordered list of what is needed to improve the product. It is the single source of work for the Scrum Team.
- **Who owns the order.** _Scrum Guide 2020:_ the Product Owner is accountable for ordering items and for making sure the backlog is transparent, visible and understood. Others can do the work, but the PO stays accountable.
- **Product Goal.** _Scrum Guide 2020:_ the Product Goal is the backlog's commitment. It describes the future state the team aims for.
- **Refinement.** _Scrum Guide 2020:_ refinement breaks items down and adds detail, such as description, order and size. Items that can be Done within one Sprint are considered ready for selection in Sprint Planning.
- **Acceptance criteria and Definition of Ready** are _common practice_, not Scrum Guide terms (see [Definition of Ready & Acceptance Criteria](../../scrum/definition-of-ready-and-acceptance-criteria/definition-of-ready-and-acceptance-criteria.md)).

| Backlog concept                   | GitHub Projects element                                                                        |
| --------------------------------- | ---------------------------------------------------------------------------------------------- |
| Ordered list                      | Backlog view (table), drag rows to order                                                       |
| Rough idea                        | Draft issue                                                                                    |
| Product Backlog item              | Real issue, type **Feature**                                                                   |
| Bug report                        | Real issue, type **Bug**, triaged                                                              |
| Item detail / acceptance criteria | Markdown description                                                                           |
| Size                              | **Estimate** field (points, optional)                                                          |
| Product Goal                      | No built-in field. _Suggestion, not from Ben:_ write it in the project's README or description |

## Ben Day's take

**One ordered list (Part 3, 2026, and the 2025 posts).** Prioritize by dragging rows, with the top row the most important. He dislikes the Priority field because it is too coarse: more a business-importance label than a relative order. He ignores Size (t-shirt sizes) and keeps Estimate as a number field for story points.

**Drafts vs. real issues.** Drafts live only inside the project. They have no number, repo, labels or PR auto-close, which makes them good for napkin ideas. Real issues live in a repo, get a number, labels and assignees, and can be closed by commits and PRs. His summary is "drafts are for thinking, real issues are for doing". Promote a draft with **Convert to issue** once the work is real and ready to share. (Treating this as a readiness gate is an interpretation. Ben doesn't use the term Definition of Ready.) The 2025 demos cover the same theory, including the problem of which repo should hold the real issue, and the conversion step.

**A pile isn't a backlog (Part 4).** Until you can tell requirements from bugs from chores, you can't answer "what will we work on?". The three types: **Feature** (a requirement), **Task** (work that turns a feature into done software, usually its child), **Bug** (a report of a problem). Bugs need triage because several often share a root cause. Bugs can inspire features, but they shouldn't _be_ features. In his demo, a 33-item pile became 16 features, 3 bugs, 3 tasks and 11 untagged items.

**Details and estimates.** A 2025 demo edits item details in Markdown and discusses sizing. It links his "Story Point Estimation Stinks" video, and in 2026 he favors throughput over points ([Estimation and Story Points](../../delivery-and-flow/estimation-and-story-points/estimation-and-story-points.md)).

**UI quirks.** Click **Edit** to change a description, and use a separate **Edit title** button to rename an item.

## In practice

### Build the Backlog view (PO with the team)

1. In the Backlog view (Table layout), press **Ctrl+Space** to add items. Start with draft issues.
2. **Order by dragging rows.** Re-order whenever priorities change. That's the PO's main job here.
3. **Show the Type column:** View -> Fields -> tick **Type**, save the view for everyone, and drag it next to Title. Also show Status, Estimate and the Sub-issues progress column.
4. **Convert** ready drafts (row menu -> Convert to issue), then set their type in the grid or side panel. Use the **fill handle** to tag several rows at once.
5. **Filter and count:**
   - `type:Feature`: only requirements, which is the view used for refinement and Sprint Planning
   - the **No type / Has type** filter options: find untagged items
   - **View -> Slice by -> Type**: counts per type
6. **Write each Feature's description** in Markdown with an "Acceptance criteria" heading and bullet points.
7. **Estimate** (optional): put story points in Estimate on features. Leave it empty if you forecast from throughput.

### Keep it healthy

- **Refine regularly,** in short sessions. Ben's post "Sleeping Your Way to a Better Backlog" argues for short, regular refinement.
- **Triage bugs** into one feature per root cause.
- **Use the backlog in stakeholder conversations.** When someone wants their item on top, ask what should move down ([Prioritization and Stakeholders](../../delivery-and-flow/prioritization-and-stakeholders/prioritization-and-stakeholders.md)).

## Pitfalls

- **"High" priority everywhere.** A Priority field full of "High" values isn't an order. Row order is.
- **An empty Type column.** Types only work on real issues, so check whether the items are still drafts.
- **No org admin.** Adding or renaming issue types is an organization setting.
- **Bugs as features.** Turning every report into a requirement inflates the backlog.
- **Weak acceptance criteria.** Ben admits the AC in his own demo is thin. Write criteria someone could test.
- **Thin sources.** The 2025 prioritizing, drafts and conversion demos are known mainly from short descriptions.

## Further reading

- [GitHub Projects in 2026, Part 3](https://www.benday.com/blog/github-projects-2026-part-3-your-first-project-draft-issues-to-real-issues)
- [GitHub Projects in 2026, Part 4](https://www.benday.com/blog/github-projects-2026-part-4-taming-a-messy-backlog-with-issue-types)
- [GitHub Projects, Part 3: Create a Product Backlog (2025)](https://www.benday.com/blog/github-projects-03-backlog-create-items-tour-of-columns)
- [The Product Backlog (Demo)](https://www.benday.com/blog/scrum-with-github-projects-the-product-backlog-demo)
- [Prioritizing Your Backlog (Demo)](https://www.benday.com/blog/github-projects-prioritizing-your-backlog-demo)
- [Requirement Details, Markdown, and Estimates](https://www.benday.com/blog/github-projects-requirement-details-markdown-and-estimates)
- [Demystifying Issues vs. Draft Issues](https://www.benday.com/blog/github-projects-demystifying-issues-vs-draft-issues)
- [Converting Draft to Real Issues + Issue Types](https://www.benday.com/blog/github-projects-converting-draft-to-real-issues-issue-types)
- [Sleeping Your Way to a Better Backlog](https://www.benday.com/blog/sleeping-your-way-to-a-better-backlog)
- [The Scrum Guide 2020 (Product Backlog)](https://scrumguides.org/scrum-guide.html)

## Videos

- [GitHub Projects in 2026, Part 3: Your First Project, From Draft Issues to Real Issues](https://www.youtube.com/watch?v=h-rDsg1loNA) (13:04)
- [GitHub Projects in 2026, Part 4: Taming a Messy Backlog with Issue Types](https://www.youtube.com/watch?v=anBu0hJPjuQ) (9:36)
- [Scrum with GitHub Projects: The Product Backlog (Demo)](https://www.youtube.com/watch?v=X8wO-_Yv1jo) (5:29)
- [GitHub Projects: Prioritizing Your Backlog (Demo)](https://www.youtube.com/watch?v=zg6JmIyvpa0) (4:08)
- [GitHub Projects: Requirement Details, Markdown, and Estimates (Demo)](https://www.youtube.com/watch?v=N49LNfPw83k) (7:40)
- [GitHub Projects: Demystifying Issues vs. Draft Issues](https://www.youtube.com/watch?v=lnPGWiH6Aqs) (3:45)
- [GitHub Projects: Converting Draft to "Real" Issues + Issue Types (Demo)](https://www.youtube.com/watch?v=rAnQkYk9nAM) (7:20)

_The five 2025 demos are known mainly from their short descriptions._

### Related videos

- [Stop Reacting, Start Delivering: What is a Backlog? #shorts #agilepeople #softwaredevelopment](https://www.youtube.com/watch?v=xEFVfD-7q4E) (1:28) - see [Product Backlog and Product Goal](../../scrum/product-backlog-and-product-goal/product-backlog-and-product-goal.md)
- [Story Point Estimation Stinks](https://www.youtube.com/watch?v=IreYw-7YJEg) (6:33) - see [Estimation and Story Points](../../delivery-and-flow/estimation-and-story-points/estimation-and-story-points.md)
- [Technical Project Management #2: Your Requirements List Is a Negotiating Tool](https://www.youtube.com/watch?v=Xh8OXC_mpbE) (10:26) - see [Product Owner](../../scrum/product-owner/product-owner.md)
