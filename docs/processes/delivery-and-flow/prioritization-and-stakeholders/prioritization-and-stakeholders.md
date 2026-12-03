# Prioritization and Stakeholders

Every team has more requests than capacity. Sales wants a feature, support wants a bug fixed, an executive has an urgent idea, and they all reach the team through different channels. Without a clear way to decide what comes first, the loudest voice wins, priorities change weekly, and the team ends up juggling everything and finishing nothing. Scrum's answer is simple on paper: one ordered Product Backlog, owned by one person. Making it work with real stakeholders is the hard part.

## The essentials

**What the Scrum Guide 2020 says:**

- The **Product Owner** is accountable for maximizing the value of the product and for Product Backlog management, including **ordering** Product Backlog items.
- The Product Owner is **one person, not a committee**. They may represent the needs of many stakeholders in the Product Backlog.
- Those who want to change the Product Backlog **can do so by trying to convince the Product Owner**.
- For Product Owners to succeed, the entire organization must **respect their decisions**, which are visible in the content and ordering of the Product Backlog and in the inspectable Increment at the Sprint Review.
- The **Sprint Review** is where the Scrum Team and stakeholders inspect results and discuss what to do next, so the Product Backlog may be adjusted.
- The **Product Goal** gives the backlog a direction to prioritize against.

**Widely accepted practice:** teams use techniques such as value vs. effort, cost of delay, WSJF (weighted shortest job first) or MoSCoW to inform ordering, and stakeholder maps to understand who needs what. These are aids to a decision, not a replacement for someone making it. Many teams also keep a visible roadmap or "runway" of the next few weeks and months.

## Ben Day's take

**One list, one owner, no ties.** In the Technical Project Management Quick Start, Ben's rules are: if it's not on the list, it doesn't exist; order the list rather than categorize it; and if three items are "equally important", ask which one you'd do if you could only do one. One person owns the order, because prioritizing by committee leads to paralysis.

**The list is a negotiating tool.** In TPM #1 and #2 he reframes the requirements list as the conversation about the work, made visible. Saying "we're really busy" makes _you_ look like the problem. The magic words are **"help me figure out what we bump"**: you move from gatekeeper to navigator, and the trade-off becomes visible instead of personal. He also recommends keeping **3-6 months of vision runway** and pruning hard: a 400-item backlog is a graveyard, not a list.

**The Priority Doom Loop.** In Dev Team Economics #4 he says the root cause isn't malice or incompetence but **not enough agreed-upon runway**. Nobody decides to multitask; old work just doesn't stop when new work starts. That brings three taxes: cost (context switching), speed (longer cycle times) and predictability (chained odds collapse). Delivery slows, trust drops, stakeholders push harder to get their item bumped up, and the loop tightens. Asking to bump one item to the top is really asking to slow everyone down. His fix: **2-4 weeks of stable, agreed priorities**, the backlog as a negotiating tool, and fewer things at once.

**One team, five bosses.** In the post "You Think You Have 5 Backlogs. You Have 1 Team with 5 Bosses." he describes a five-developer team serving about ten bosses. Each boss saw two or three items; the team actually had 93. His diagnostic: is there one screen showing everything the team has been asked to do? His fix, in order: make total demand visible (even a spreadsheet), list every channel work arrives through, set **one** priority order across stakeholders (a political conversation), protect the team with WIP limits, and stop blaming the team.

**Enlist, don't fight.** In "Problems vs. The Power of 'We'" he mentions a backlog trick: instead of pushing back on a stakeholder's request, bring them into the backlog and the prioritization conversation. _The description names this technique but gives few details._

## In practice

- **Product Owner:** keep one ordered backlog. Refuse ties. Keep the next 2-4 weeks stable and the next 3-6 months roughly visible.
- **When a new request arrives:** add it to the list, show where it would go, and ask the requester to help decide what moves down.
- **Scrum Master:** check for hidden intake channels (email, chat, hallway requests) and get them onto the list. Coach stakeholders that changing the order goes through the Product Owner.
- **Use the Sprint Review** to show stakeholders what was done and to discuss what's next together.
- **Prune** the backlog regularly; delete items nobody will ever do.

## Pitfalls

- **Priority labels instead of order.** Ten "P1" items is no priority at all.
- **Committee ownership.** Many voices, no decision.
- **Secret side channels.** Work that bypasses the backlog quietly raises WIP.
- **Mid-Sprint thrash.** Constant reprioritization destroys focus and forecasts.
- **Saying "no" without showing the trade-off.** It makes the team look obstructive.

## Further reading

- [The Scrum Guide 2020 (Product Owner, Product Backlog)](https://scrumguides.org/scrum-guide.html)
- [The Priority Doom Loop](https://benday.com/blog/the-priority-doom-loop)
- [You Think You Have 5 Backlogs. You Have 1 Team with 5 Bosses.](https://benday.com/blog/one-team-five-bosses)
- [TPM #1: Why Your Project List Is Making Everyone Miserable](https://benday.com/blog/technical-project-management-1-why-your-project-list-is)
- [TPM #2: Your Requirements List Is a Negotiating Tool](https://benday.com/blog/technical-project-management-2-your-requirements-list-is-a)
- [GitHub Projects: Prioritizing Your Backlog (Demo)](https://www.benday.com/blog/github-projects-prioritizing-your-backlog-demo)

## Videos

- [Dev Team Economics #4: The Priority Doom Loop](https://www.youtube.com/watch?v=FAlZ5iZcdO4) (10:54)

### Related videos

- [Technical Project Management #2: Your Requirements List Is a Negotiating Tool](https://www.youtube.com/watch?v=Xh8OXC_mpbE) (10:26) - see [Product Owner](../../scrum/product-owner/product-owner.md)
- [Technical Project Management #1: Why Your Project List Is Making Everyone Miserable](https://www.youtube.com/watch?v=nb3S8KF0RKQ) (9:35) - see [Product Owner](../../scrum/product-owner/product-owner.md)
- [GitHub Projects: Prioritizing Your Backlog (Demo)](https://www.youtube.com/watch?v=zg6JmIyvpa0) (4:08) - see [Backlog in GitHub Projects](../../tooling/backlog-in-github-projects/backlog-in-github-projects.md) (_known from title and description only_)
- [Problems vs. The Power of "We" | Words for Leaders](https://www.youtube.com/watch?v=x0njd7fa8-Y) (9:47) - see [Leadership Language](../../leadership-and-culture/leadership-language/leadership-language.md) (the backlog trick)
