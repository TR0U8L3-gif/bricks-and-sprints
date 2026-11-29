---
name: grimoire-session-dump
description: Checkpoint key decisions, rejected options, constraints, and open questions from the current chat into `.session/<topic-slug>/brief.md` before running `/plan`, implementation, or `/compact`.
---

# Session Dump (Memory Checkpoint)

Use this skill right after brainstorming or whenever a long conversation is about to transition into `/plan`, implementation, or `/compact`.

## Rules

- Write **only** inside `session_dir/<topic-slug>/` (from [`config.json`](../../config.json)). Never modify `docs/` or `src/`.
- Capture **decisions and rejections**, not verbatim chat transcripts.

## Procedure

1. **Locate the active session folder:**
   - Check `session_dir` (default `.session/`). Use the active `<topic-slug>/` folder, or create one if starting from an unlogged discussion.
2. **Extract structured memory from the conversation:**
   - **Goal & scope:** what is being built or decided.
   - **Agreed decisions:** concrete choices (paths, formats, constraints, naming).
   - **Rejected options (with why):** what was ruled out so `/plan` or future sessions do not re-propose it.
   - **Open questions / risks:** anything unresolved that needs user input during `/plan`.
3. **Write `.session/<topic-slug>/brief.md`:**
   Include standard cleanup frontmatter:

   ```yaml
   ---
   session_status: active
   topic: <topic-slug>
   created_at: "<YYYY-MM-DD>"
   updated_at: "<YYYY-MM-DD>"
   ---
   ```

   Also update `updated_at` in any existing frontmatter file in that folder so `orient.py` reflects the checkpoint date.

4. **Confirm:** reply with the clickable path to `brief.md` and a 2-line readiness note for `/plan`.
