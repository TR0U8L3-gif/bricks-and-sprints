# Reporting and Tool Choice

Sooner or later someone asks for a chart or a date, or asks whether the team should switch tools. This last tooling topic covers two related questions. How do you report progress honestly from GitHub Projects? And how do you choose, or keep, a tool without expecting it to fix your process?

## The essentials

- **Forecasting practices.** _Scrum Guide 2020:_ burn-downs, burn-ups and cumulative flow can be useful for forecasting progress, but they don't replace empiricism. In complex work, only what has already happened should drive decisions about the future.
- **The Sprint Review** is the main reporting moment. _Scrum Guide 2020:_ the Scrum Team shows its results to key stakeholders, discusses progress toward the Product Goal, and adapts the Product Backlog. It is a working session, not a presentation.
- **Transparency over polish.** _Common practice:_ a live, shared board that everyone can read usually beats a status deck.
- **Tools serve the process.** _Agile Manifesto:_ individuals and interactions over processes and tools. _Common practice:_ choose a tool that fits the way you work. A new tool won't fix a broken way of working.

## Ben Day's take

**Reporting & Charts (2025 demo).** It tours GitHub Insights, covering the default charts and how to customize them. _Known only from the short description._ Which chart types work as a burndown isn't confirmed in the notes. His 2026 series (Parts 1-7) sets up no charts at all.

**Views are the report.** In the 2026 setup, progress rolls up from tasks to features (for example 3/6, 50%). It shows in the slice panel and in the backlog's Sub-issues progress column. The feature board shows what the team is working on now ([Sprints in GitHub Projects](../../tooling/sprints-in-github-projects/sprints-in-github-projects.md)).

**"Are we on track?" means flow metrics.** Ben answers this with throughput, cycle time, aging work and Monte Carlo forecasting ([Flow Metrics](../../delivery-and-flow/flow-metrics/flow-metrics.md) and [Forecasting and Service Level Expectations](../../delivery-and-flow/forecasting-and-service-level-expectations/forecasting-and-service-level-expectations.md)), not with GitHub's charts. His Q4 2026 review says forecasting is still missing from GitHub, and he pitches his own Honest Cheetah to fill the gap. Read that part as a sales pitch.

**What's New (2026 Q4).** He scores his 2025 wish list against what shipped:

- issue dependencies ("blocked by", Aug 2025)
- hierarchy view GA and agent sessions (Mar 2026)
- Created/Updated/Closed fields (May 2026)
- issue fields GA and advanced search in views (Jul 2026)
- "relates to" GA (Sep 2026)

His advice: keep hierarchy to two levels. Project fields describe how one project uses an issue, while issue fields describe the issue everywhere. Don't delete Estimate yet; run both for a sprint or two. Relationships are not a Gantt chart. Smaller wins include bulk-moving unfinished items to the next iteration, default field values and importing items by search query.

**Tool choice.** In Part 1 he contrasts GitHub Projects (no built-in process, timesheets or capacity planning) with Azure DevOps process templates. His Azure DevOps in 2026 videos ask whether Azure DevOps is dead and whether to move to GitHub, whether TFVC is deprecated, and what changed in Azure DevOps. _Those three are known only by title and a one-line description._ His Priority Doom Loop post says tool migrations don't fix upstream prioritization and WIP problems. It cites a post titled "Azure DevOps or GitHub? Make Sure You're Asking the Right Question", which the research notes know only by title. "One Team, Five Bosses" describes the related "tool problem": work arriving through many tools, with no single screen showing everything the team has been asked to do.

## In practice

### Reporting from GitHub Projects

1. **Open Insights** on the project and look at the default charts. Keep any chart a stakeholder actually uses. Check GitHub's docs for current chart options.
2. **Make views do the reporting.** Share links to **Board (Current)** (`iteration:@current type:Feature`) and to the Backlog with the Sub-issues progress column visible.
3. **For the Sprint Review,** open the feature board's Done column and walk through _done_ work with stakeholders, then re-order the backlog together.
4. **For "when will it be done?",** count finished items per week and forecast with ranges ([Forecasting and Service Level Expectations](../../delivery-and-flow/forecasting-and-service-level-expectations/forecasting-and-service-level-expectations.md)). _Suggestion, not from Ben's GitHub posts:_ the 2026 Closed date field can help you count throughput.
5. **Use relationships** ("blocked by") to make dependencies visible, not to build a schedule.

### Choosing or changing tools

- First, write down the problem you want the tool to solve. If it's priority thrash, too much WIP or too many bosses, fix that first ([WIP and Context Switching](../../delivery-and-flow/wip-and-context-switching/wip-and-context-switching.md) and [Prioritization and Stakeholders](../../delivery-and-flow/prioritization-and-stakeholders/prioritization-and-stakeholders.md)).
- Check that the candidate tool can answer the three questions: what's next, what's in progress, are we on track?
- Make sure all demand ends up on **one screen**, whatever the tool.
- Pilot the setup with one team for a sprint or two, then inspect and adapt.

## Pitfalls

- **Charts as targets.** A burndown or velocity chart used to pressure the team stops being honest.
- **Expecting GitHub to forecast.** It doesn't, and dependency links are not a plan.
- **Too many hierarchy levels.** Eight are possible, and two are plenty.
- **Migrating to escape a process problem.** The problem moves with you.
- **Vendor bias.** That includes Ben's Honest Cheetah.
- **Thin sources.** The Reporting & Charts demo and the three Azure DevOps videos are known only from titles and short descriptions.

## Further reading

- [Reporting & Charts (Demo)](https://www.benday.com/blog/scrum-with-github-projects-reporting-charts-demo)
- [What's New in GitHub Projects & Issues (2026 Q4)](https://www.benday.com/blog/whats-new-github-projects-issues-2026-q4)
- [Azure DevOps or GitHub? Make Sure You're Asking the Right Question](https://benday.com/blog/azure-devops-or-github-make-sure-youre-asking-the-right-question)
- [The Priority Doom Loop](https://www.benday.com/blog/the-priority-doom-loop)
- [You Think You Have 5 Backlogs. You Have 1 Team with 5 Bosses.](https://www.benday.com/blog/one-team-five-bosses)
- [The Scrum Guide 2020 (Sprint Review, forecasting)](https://scrumguides.org/scrum-guide.html)

## Videos

- [Scrum with GitHub Projects: Reporting & Charts (Demo)](https://www.youtube.com/watch?v=oi8-HcDKiI0) (10:17)
- [What's New in GitHub Projects & Issues (2026 Q4): My 2025 Wish List, Scored](https://www.youtube.com/watch?v=XEK4MS0emjg) (9:24)
- [Is Azure DevOps Dead? (And Should You Move to GitHub?) | Azure DevOps in 2026](https://www.youtube.com/watch?v=zwRq8zxBYyk) (9:28)
- [Azure DevOps in 2026: What Changed While You Weren't Looking](https://www.youtube.com/watch?v=2QiQ3KH25nc) (11:26)
- [Is TFVC Deprecated? What Microsoft Actually Said | Azure DevOps in 2026](https://www.youtube.com/watch?v=9qhOzwb3NA4) (10:44)

_The three Azure DevOps videos are known only by title and a one-line description. Their content isn't summarized here._

### Related videos

- [Dev Team Economics #4: The Priority Doom Loop](https://www.youtube.com/watch?v=FAlZ5iZcdO4) (10:54) - see [Prioritization and Stakeholders](../../delivery-and-flow/prioritization-and-stakeholders/prioritization-and-stakeholders.md)
- [When Will It Be Done? | Monte Carlo Forecasting Explained](https://www.youtube.com/watch?v=wks_Rzh2i-U) (2:04) - see [Forecasting and Service Level Expectations](../../delivery-and-flow/forecasting-and-service-level-expectations/forecasting-and-service-level-expectations.md)
- [Scrum with GitHub Projects: Custom Project Templates](https://www.youtube.com/watch?v=R4cDmmF2Kvg) (4:01) - see [GitHub Projects Setup](../../tooling/github-projects-setup/github-projects-setup.md)
