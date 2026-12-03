# GitHub Projects Setup

The Scrum topics cover what Scrum needs: an ordered Product Backlog, Sprints, a Sprint Backlog with a plan, a Daily Scrum and a shared Definition of Done. This topic shows how to run those practices in GitHub Projects. This first topic is about the foundation: the right mental model and a clean initial configuration.

## The essentials

- **No tool is mandated.** _Scrum Guide 2020:_ Scrum is a purposely incomplete framework and doesn't name tools. _Agile Manifesto:_ individuals and interactions over processes and tools.
- **Tools serve transparency.** _Scrum Guide 2020:_ the artifacts exist to make key information visible, so everyone inspects the same thing. A good setup shows the backlog order, the sprint plan and what is Done at a glance.
- **Process before configuration.** _Common practice:_ agree how you work (statuses, Definition of Done, item types) before you add fields.

How Scrum maps onto GitHub Projects (Ben's setup, built in [Backlog in GitHub Projects](../../tooling/backlog-in-github-projects/backlog-in-github-projects.md) and [Sprints in GitHub Projects](../../tooling/sprints-in-github-projects/sprints-in-github-projects.md)):

| Scrum concept             | In GitHub Projects                             |
| ------------------------- | ---------------------------------------------- |
| Product Backlog (ordered) | Backlog view (table), ordered by dragging rows |
| Product Backlog item      | Issue of type **Feature**                      |
| Sprint                    | **Iteration** field value                      |
| Sprint Backlog: plan      | **Task** sub-issues of the selected features   |
| Daily inspection          | Current iteration task board                   |
| Definition of Done        | Written DoD, plus GitHub Actions checks on PRs |

## Ben Day's take

**It can do anything, and that's the problem (2026, Part 1).** GitHub Projects is a lens over your issues: spreadsheet, kanban board and roadmap in one. Unlike Azure DevOps process templates, it deliberately ships no process. Flexibility without a philosophy produces fields nobody fills in, saved views nobody opens, and statuses that mean different things to different people. His "agile-ish" principles are: know what done means, finish before you start, measure outcomes, treat discomfort as a signal, and prioritize. Then come the **All-New Three Questions**: What are we going to work on? What are we working on right now? Are we on track? If a field or view answers none of them, you probably don't need it.

**Why projects and issues feel weird (Part 2).** GitHub is repo-first: every issue lives in one repo, which he calls the "tyranny of the repo". That makes work spanning web, API and mobile repos harder to plan. A project is "a lens, not a container", and one issue can appear in several projects. He wants automation to drive status: a linked PR moves the item to In Progress, Actions enforce the Definition of Done before merge, and merging closes the issue and marks it Done.

**The 2025 series.** The intro video says GitHub Projects is now good enough for enterprise-quality project management when your code is on GitHub. The written companion calls Projects "Issues++" and lists the minimum PM needs: a prioritized requirements list, capacity for Sprint Planning, and daily progress tracking. "Create Your First Project" walks through creation. The written post contrasts the **Team planning** template (delivery teams, now and soon) with **Feature release** (a multi-team, months-long roadmap view). "Custom Project Templates" saves a finished setup (views, fields, workflows, reports) for reuse.

## In practice

Setup checklist, done once by the Scrum Master or tech lead together with the team:

1. **Write down your Definition of Done** and the three questions. Ben links a sample DoD from 2015.
2. **Define issue types at the org level:** Org Settings -> Planning -> Issue types. Keep **Feature**, **Task** and **Bug**. Up to 25 types are allowed and every project shares them. You need an org admin.
3. **Create an issues repo** named after the project (for example `projects-2026`), so real issues have a single home.
4. **Create the project** in the organization from the **Team planning** template. Untick "Import items from repository" if the repo is empty.
5. **Set the default repository** in project Settings to the issues repo. Ben wasn't sure the setting stuck in his test, so check it.
6. **Trim the fields.** Keep Status, Assignees, **Estimate** (number) and **Iteration**. Add **Type** to views (View -> Fields). Ben ignores **Size** (you can't do math with t-shirt sizes) and the coarse **Priority** field, because row order is the priority.
7. **Agree on status meanings.** Keep Todo / In progress / Done and write a one-line definition for each.
8. **Check the Iteration field** (Settings -> Fields -> Iteration). The default is two-week iterations. Details are in [Sprints in GitHub Projects](../../tooling/sprints-in-github-projects/sprints-in-github-projects.md).
9. **Plan the views.** You'll need Backlog ([Backlog in GitHub Projects](../../tooling/backlog-in-github-projects/backlog-in-github-projects.md)), Current iteration task board and Board (Current) ([Sprints in GitHub Projects](../../tooling/sprints-in-github-projects/sprints-in-github-projects.md)).
10. **Plan the automation loop:** PR linked -> In progress, Actions check DoD, merge -> Done. The notes describe this only as a concept, so check GitHub's docs for the exact workflow settings.
11. **Save it as a template** once [Backlog in GitHub Projects](../../tooling/backlog-in-github-projects/backlog-in-github-projects.md) and [Sprints in GitHub Projects](../../tooling/sprints-in-github-projects/sprints-in-github-projects.md) work, and share it with other teams.

## Pitfalls

- **Configuring "just in case".** Extra fields and views are how a flexible tool becomes a flexible mess.
- **Treating the project as a container.** Removing an item from a project doesn't close the issue.
- **Expecting Azure DevOps-style process.** Nothing is decided for you. You design the process.
- **Scattered repos.** Without a single home for planning issues, cross-repo work is hard to see and forecast.
- **Gaps in the sources.** The 2025 demo videos have only short descriptions, and the template post's full content wasn't read for these notes.

## Further reading

- [GitHub Projects in 2026, Part 1](https://www.benday.com/blog/github-projects-2026-part-1-it-can-do-anything)
- [GitHub Projects in 2026, Part 2](https://www.benday.com/blog/github-projects-2026-part-2-why-projects-and-issues-feel-weird)
- [Scrum with GitHub Projects (2025 intro)](https://www.benday.com/blog/scrum-with-github-projects)
- [GitHub Projects, Part 1: Scrum with GitHub](https://www.benday.com/blog/github-projects-01-intro)
- [GitHub Projects, Part 2: Create a Project](https://www.benday.com/blog/github-projects-02-create-project)
- [Create Your First Project (Demo)](https://www.benday.com/blog/scrum-with-github-projects-create-your-first-project-demo)
- [Custom Project Templates](https://www.benday.com/blog/scrum-with-github-projects-custom-project-templates)
- [Sample Definition of Done (2015)](https://www.benday.com/2015/09/11/sample-definition-of-done-dod-for-a-scrum-team/)

## Videos

- [GitHub Projects in 2026, Part 1: It Can Do Anything...](https://www.youtube.com/watch?v=VmFImmXY7Vo) (12:43)
- [GitHub Projects in 2026, Part 2: Why Projects and Issues Feel Weird (and Why It Makes Sense)](https://www.youtube.com/watch?v=7P-3P34JM_o) (8:02)
- [Scrum with GitHub Projects](https://www.youtube.com/watch?v=06AWiNvjlQU) (8:39)
- [Scrum with GitHub Projects: Create Your First Project (Demo)](https://www.youtube.com/watch?v=SLcsLW23Dnc) (3:18)
- [Scrum with GitHub Projects: Custom Project Templates](https://www.youtube.com/watch?v=R4cDmmF2Kvg) (4:01)

_The three 2025 videos are known only from their short descriptions._

### Related videos

- [GitHub Projects in 2026, Part 3: Your First Project, From Draft Issues to Real Issues](https://www.youtube.com/watch?v=h-rDsg1loNA) (13:04) - see [Backlog in GitHub Projects](../../tooling/backlog-in-github-projects/backlog-in-github-projects.md)
- [GitHub Projects in 2026, Part 4: Taming a Messy Backlog with Issue Types](https://www.youtube.com/watch?v=anBu0hJPjuQ) (9:36) - see [Backlog in GitHub Projects](../../tooling/backlog-in-github-projects/backlog-in-github-projects.md)
