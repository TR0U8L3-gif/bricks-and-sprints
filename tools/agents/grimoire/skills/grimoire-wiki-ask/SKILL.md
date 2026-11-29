---
name: grimoire-wiki-ask
description: Strictly read-only question answering from `grimoire/` and `wiki/` using OKF v0.3 progressive disclosure, source citations, and trust-tier reporting.
---

# Wiki Ask (Read-Only Query)

Use this skill whenever someone asks a question about the project, rules, past decisions, or pitfalls.

## Hard Rules

- **Strictly read-only:** NEVER edit, create, delete, or re-index any file during `grimoire-wiki-ask`.
- **Progressive disclosure:** read [`config.json`](../../config.json), then `human_dir` overview (`grimoire/README.md` / `ARCHITECTURE.md`) and `wiki_dir/index.md` first: drill into at most 2–4 relevant files.
- **No gap-filling from memory:** if the answer is not in `grimoire/`, `wiki/`, or `raw/`, state clearly what is missing.

## Procedure

1. Read `wiki_dir/index.md` and `human_dir/README.md` (plus `ARCHITECTURE.md` if relevant).
2. Open only the specific concept/decision/raw files needed to answer accurately.
3. Answer concisely, lead with the direct answer, and cite exact relative file paths.
4. Report OKF v0.3 trust & freshness if relevant:
   - `human-reviewed` when the latest `verified` entry is `human:<id>` with `at >= generated.at`.
   - `unverified` or `stale` when `verified` is missing, older than `generated.at`, or `now >= stale_after`.
5. If answering combined multiple concepts into a valuable new insight, suggest running `grimoire-wiki-ingest`: do not write it automatically.
