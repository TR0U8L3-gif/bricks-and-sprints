# GitHub Projects Setup

Full text: [GitHub Projects Setup](github-projects-setup.md)

Scrum doesn't prescribe a tool. The Agile Manifesto even values individuals and interactions over processes and tools. A tool does help when it makes Scrum's artifacts transparent: the Product Backlog, the Sprint Backlog and progress toward Done. This topic sets up GitHub Projects so it can host the practices from the Scrum artifacts and events. That means deciding on the philosophy first, then the org-level issue types, the project, its fields and its status columns, before you build the backlog and sprint views ([Backlog in GitHub Projects](../../tooling/backlog-in-github-projects/backlog-in-github-projects.md), [Sprints in GitHub Projects](../../tooling/sprints-in-github-projects/sprints-in-github-projects.md)).

## Key takeaways

- Decide your process first, then configure. GitHub Projects ships no built-in process, timesheets or capacity planning.
- Ben Day: every field, view and automation should answer one of three questions. What will we work on? What are we working on now? Are we on track?
- A project is a lens over issues, not a container. Issues stay the source of truth.
- Start from the Team planning template, with org-level issue types Feature, Task and Bug and a dedicated issues repo.
- Let automation drive status: linked PR moves an item to In progress, Actions check the Definition of Done, merge marks it Done.
- Once the setup works, save it as a project template.
