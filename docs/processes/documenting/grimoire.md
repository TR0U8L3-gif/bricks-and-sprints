# Grimoire Documentation Agent

Grimoire is the agent that keeps documentation in this repository consistent. It captures working notes in `.session/`, compiles durable knowledge into the OKF v0.3 wiki, and keeps `docs/` linked and verified.

## Naming: Agent vs Handbook

**Grimoire** is both the agent and the human handbook it serves:

- `docs/projects/grimoire/` - the human project handbook. Written and approved by people. The agent may read it and **propose** changes, never overwrite it.
- `tools/agents/grimoire/` - the agent itself: rules, config, skills, prompts, and scripts.

## Knowledge Layers

| Layer | Path | Ownership |
| :--- | :--- | :--- |
| Scratch | `.session/<topic-slug>/` | Agent & human |
| Immutable inputs | `docs/projects/raw/` | Human |
| Human handbook | `docs/projects/grimoire/` | Human |
| Compiled wiki | `docs/projects/wiki/` | Agent compiles, human verifies |

## How It Works

1. **Explore**: orient in the handbook and wiki, open a `.session/` topic.
2. **Checkpoint**: save decisions, rejected options, and open questions before `/plan`.
3. **Build**: implement; documentation stays untouched.
4. **Curate**: compare plan vs reality, strip noise, keep durable candidates.
5. **Compile**: propose and write OKF v0.3 wiki pages, then verify or deprecate.

## Where the Details Live

The agent is portable and self-contained, so all documentation knowledge lives in its package [`tools/agents/grimoire`](../../../tools/agents/grimoire)
