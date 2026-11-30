---
name: grimoire-session-curate
description: 'Post-plan and post-build session sync + ETL normalization: compare `.session/<topic-slug>/` against the actual implementation/git diff, strip raw code and chat noise, and produce clean `candidates.md` ready for `grimoire-wiki-ingest`.'
---

# Session Curate (Sync & Normalize)

Use this skill **after** `/plan` and implementation/work are finished, before compiling durable knowledge into `wiki/`.

## Purpose

Raw sessions accumulate code snippets, false starts, and trial-and-error logs. This skill performs an ETL pass: **Sync reality** -> **Strip noise** -> **Normalize candidates**.

## Procedure

1. **Gather reality vs initial session notes:**
   - Read `.session/<topic-slug>/` (`brief.md`, `notes.md`).
   - Inspect recent `git log -n 10 --oneline`, `git status`, and relevant `git diff` (or changed files in `src/` / `docs/products/`).
2. **Sync what changed:**
   - Record any deviations from the original plan, unexpected failures encountered, workarounds adopted, and alternatives rejected during execution.
3. **Normalize & filter (strip code and ephemera):**
   - **Remove** raw code blocks, stack traces, temporary command outputs, and step-by-step narration ("first we tried A, then B").
   - **Keep only durable abstractions** and classify each item into one bucket:
     - `wiki:Concept`: recurring domain rule or synthesized insight.
     - `wiki:Pitfall`: trap framed as **Symptom -> Cause -> How to spot -> Mitigation**.
     - `wiki:Playbook` / `wiki:Reference`: repeatable workflow or external constraint.
     - `grimoire:Map`: handbook update for a human to review (proposal only; ADRs are not used in this project).
     - `drop`: one-off task detail already obvious from `src/` or commits.
4. **Write `.session/<topic-slug>/candidates.md`:**
   - Use frontmatter `session_status: active`, `topic: <topic-slug>`, `updated_at: "<YYYY-MM-DD>"`.
   - Include concrete source references (exact commit SHAs `git:@<sha>:<path>` or `raw/` paths) for every kept candidate: never cite `.session/` as a future `wiki/` source.
5. **Report:** summarize kept candidates vs dropped items and ask if the user wants to proceed with `grimoire-wiki-ingest` (or mark the session `disposable` if nothing durable emerged).
