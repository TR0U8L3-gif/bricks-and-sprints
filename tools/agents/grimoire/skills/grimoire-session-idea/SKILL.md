---
name: grimoire-session-idea
description: 'Start a new topic or sprint exploration: orient against existing grimoire/ and wiki/ knowledge, create `.session/<topic-slug>/`, and brainstorm requirements without editing `src/` or `docs/`.'
---

# Session Idea & Orientation

Use this skill at the start of a new task, feature, sprint, or problem exploration, **before** `/plan` or implementation.

## Rules

- **Do not edit `src/` or `docs/`** during exploration. All notes stay in `session_dir` (default `.session/`).
- Resolve `human_dir`, `wiki_dir`, `raw_dir`, and `session_dir` from [`config.json`](../../config.json); see [`AGENTS.md`](../../AGENTS.md).

## Procedure

1. **Orient first (zero guesswork):**

   ```bash
   python3 tools/agents/grimoire/scripts/orient.py
   ```

   Note active `.session/` folders, stale/unverified wiki concepts, and relevant `grimoire/` docs.

2. **Read relevant existing knowledge:**
   - Check `human_dir` (e.g. `docs/projects/grimoire/ARCHITECTURE.md`) and `wiki_dir/index.md`.
   - Read only the 1–3 pages related to the topic. If you spot anything wrong in an existing doc, flag it to the user immediately.
3. **Open or resume `.session/<topic-slug>/`:**
   - Choose a lowercase kebab-case `<topic-slug>` (e.g. `sprint-1-script` or `lighting-setup`).
   - Create `.session/<topic-slug>/notes.md` with YAML frontmatter:

     ```yaml
     ---
     session_status: active
     topic: <topic-slug>
     created_at: "<YYYY-MM-DD>"
     updated_at: "<YYYY-MM-DD>"
     ---
     ```

4. **Explore collaboratively:**
   - Clarify goals, constraints, edge cases, and options with the user.
   - Record agreed points and **rejected alternatives** in `.session/<topic-slug>/notes.md` as you go.
5. **Hand off cleanly:**
   - When ready to plan or build, suggest running `grimoire-session-dump` before `/plan`.
