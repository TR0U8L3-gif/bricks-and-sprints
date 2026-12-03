# AI in Agile Teams

Teams now work with AI pair programmers, coding agents that open pull requests, and tools that answer "when will we be done?". That raises practical Scrum questions. Who is accountable for AI-written code? Does Done still mean Done? Where does the bottleneck move, and what does all this cost? This topic gathers the widely accepted answers and Ben Day's sharper takes.

## The essentials

- **Accountability doesn't move.** _Scrum Guide 2020:_ the Developers are accountable for instilling quality by adhering to the Definition of Done. The Guide doesn't mention AI, so nothing exempts AI-generated work from that.
- **Done is Done.** _Scrum Guide 2020:_ work that doesn't meet the Definition of Done can't be released or shown at the Sprint Review. AI output that "looks finished" is not an Increment until it meets the DoD.
- **Empiricism applies to tools too.** _Common practice:_ treat AI adoption like any process change. Run it as an experiment, inspect the outcome in the retrospective, and adapt.
- **Theory of Constraints.** _Widely accepted (Goldratt):_ speeding up one step doesn't speed up the whole system. It just moves the bottleneck elsewhere.
- **Transparency.** _Common practice:_ make AI work visible on the board like any other work, so the team can inspect it.

## Ben Day's take

**When to use AI.** His short "AI Applicability Matrix" video judges whether AI is useful by two things: how novel the problem is and how popular the technology is. The notes don't record more detail than that.

**AI is extractive.** In his essay, large language models recombine existing human work, and he presents that as a design constraint rather than an insult. A generative human plus an extractive tool makes something new. An extractive human plus an extractive tool is an efficient path to nowhere. The human is the variable.

**Garbage in, faster.** AI doesn't fix vague requirements, unclear priorities, a missing Definition of Done or uncontrolled WIP. It ships them to production faster. The constraint then shifts to code review (who reviews twenty agents' PRs?), testing, and stakeholders' ability to absorb change.

**Comprehension debt.** Code works and tests pass, but nobody understands why. Each agent run starts fresh with no memory, like onboarding a new contractor for every task.

**Vibe-coding vs. vibe-planning.** Vibe-coding is real for small new prototypes. Vibe architecture, vibe debugging and vibe backlog refinement are not. In GitHub Projects Part 1 he adds that code is no longer the constraint, but vibe-planning isn't real.

**What Copilot costs.** His March 2026 video explains the old premium-request model (plan allowances, model multipliers, $0.04 overage), which he has since marked superseded. It also makes a governance case: a managed Copilot has audit logs, content exclusion and model controls, and personal AI accounts don't. On 1 June 2026, billing moved to token-based "GitHub AI Credits" (1 credit = $0.01), pooled org-wide for Business and Enterprise. Completions and Next Edit Suggestions stay free. Chat, agent mode, the coding agent, code review and the CLI consume credits.

**Vibe-confidence.** Ben describes a chain reaction. Cost pressure pushes teams toward cheaper models, whose output looks 80% done, and people trust it too much. The real skill is knowing where the 80% ends.

**Subsidies.** By his own estimate, his $200/month plan would cost about $2,680/month at API rates, roughly 13x. So don't plan headcount on today's prices.

**AI as a coach.** "AI Coach In a Box" presents an opinionated Azure DevOps MCP server. It answers "when will we be done?" using flow metrics, Monte Carlo forecasting and aging-work detection ([Flow Metrics](../../delivery-and-flow/flow-metrics/flow-metrics.md), [Forecasting and Service Level Expectations](../../delivery-and-flow/forecasting-and-service-level-expectations/forecasting-and-service-level-expectations.md)).

**Agents on the board.** GitHub lets you assign issues to agents (Copilot, Claude, Codex). In agentic delivery, Ben says he would assign _more_: give the requirement to an agent, discuss its plan, and create tasks for agents. Well-written issues help agents succeed ([Sprints in GitHub Projects](../../tooling/sprints-in-github-projects/sprints-in-github-projects.md), [Reporting and Tool Choice](../../tooling/reporting-and-tool-choice/reporting-and-tool-choice.md)).

## In practice

- **Scrum Master:** add "how was AI output verified?" to the Definition of Done conversation. Watch the PR-review queue and testing as the likely new bottleneck. Bring AI experiments to the retro with a clear hypothesis.
- **Product Owner:** refinement matters more, not less. Write items with clear acceptance criteria, because agents (and people) do better with them.
- **Developers:** keep the code understandable. Treat explanations and tests as part of Done, not optional extras.
- **Managers and budget owners:** set paid-usage toggles, budget caps and model access controls. Default to automatic model selection, which Ben notes carries a 10% discount. Review the first full billing cycle after promotional credits end.
- **Everyone:** before adding AI, ask Ben's question: are we using it to amplify something generative, or to speed up something extractive?

## Pitfalls

- **Scaling AI on a broken process.** You just get the same dysfunction, faster.
- **Trusting output that looks done.** Done means the DoD is met, not that the code compiles.
- **Quoting old prices.** The premium-request model ended on 1 June 2026, and pricing changes quickly. Check GitHub's current pricing.
- **Treating Ben's terms as industry standards.** "Vibe-confidence" and "comprehension debt" are his own terms.
- **Vendor framing.** The forecasting tooling Ben mentions includes his own product, Honest Cheetah.

## Further reading

- [AI: The Most Powerful Extractive Tool Ever Built](https://www.benday.com/blog/ai-most-extractive-tool-ever)
- [GitHub Copilot's Billing Model Changed (current)](https://www.benday.com/blog/copilot-billing-2026-update)
- [What Does GitHub Copilot Actually Cost? (superseded)](https://www.benday.com/blog/copilot-billing-2026)
- [AI economic viability (subsidy math)](https://www.benday.com/blog/ai-economic-viability)
- [Tag with the vibe-confidence and last-mile posts](https://www.benday.com/blog/tag/generative-vs-extractive)

## Videos

- [The AI Applicability Matrix: When Should You Use AI in Tech?](https://www.youtube.com/watch?v=RgmM8NY5csA) (3:11)
- [What Does GitHub Copilot Actually Cost? Premium Requests, Model Multipliers & Real Team Pricing](https://www.youtube.com/watch?v=fHviwRun7tw) (13:24)
- [GitHub Copilot's Billing Model Changed: AI Credits, Token Billing & The 'Vibe Confidence' Risk](https://www.youtube.com/watch?v=_uiCorZ2qkE) (15:34)
- [AI Coach In a Box: An Opinionated Azure DevOps MCP Server](https://www.youtube.com/watch?v=ywdqmAG0QjY) (9:31)

_The Applicability Matrix and AI Coach notes come only from the video descriptions._

### Related videos

- [GitHub Projects in 2026, Part 1: It Can Do Anything...](https://www.youtube.com/watch?v=VmFImmXY7Vo) (12:43) - see [GitHub Projects Setup](../../tooling/github-projects-setup/github-projects-setup.md)
- [GitHub Projects in 2026, Part 7: Standup with WIP Limits, Walking the Board and Assignees](https://www.youtube.com/watch?v=ziEaxOiPv4U) (14:18) - see [Sprints in GitHub Projects](../../tooling/sprints-in-github-projects/sprints-in-github-projects.md)
- [What's New in GitHub Projects & Issues (2026 Q4): My 2025 Wish List, Scored](https://www.youtube.com/watch?v=XEK4MS0emjg) (9:24) - see [Reporting and Tool Choice](../../tooling/reporting-and-tool-choice/reporting-and-tool-choice.md)
