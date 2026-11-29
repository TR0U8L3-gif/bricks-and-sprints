---
name: grimoire-wiki-ingest
description: Compile normalized session candidates (`.session/<topic>/candidates.md`), new immutable `raw/` inputs, or explicit takeaways into OKF v0.3 pages in `wiki/`, update `wiki/index.md`, and mark curated sessions.
---

# Wiki Ingest (Compile to OKF v0.3)

Resolve `project.wiki_dir`, `project.raw_dir`, `project.human_dir`, and the `okf` rules from [`config.json`](../../config.json); see [`AGENTS.md`](../../AGENTS.md).

## Non-Negotiable Rules

1. **Write only inside `project.wiki_dir` (`wiki/`).** Never modify `raw/` or overwrite `grimoire/` (`human_dir`), `processes/`, or `products/` autonomously: report proposals for those instead.
2. **Apply the 6-month filter:** keep only intent, rejections, pitfalls (by symptom), cross-source concepts, and external realities not obvious from `src/`.
3. **Propose before writing:** present a concise table of planned file changes and wait for user confirmation.
4. **Never fake human verification:** stamp `generated: { by: "<tool>/<model>", at: "<RFC3339>" }` only on meaningful content edits; never add `verified: { by: "human:..." }` unless the human explicitly confirms it.
5. **Never cite `.session/`** inside `sources[].resource`. Cite `raw/` files (relative path), external URLs, or `git:@<sha>:<path>`.

## Procedure

1. **Collect inputs:**
   - Read target `.session/<topic>/candidates.md` (or new files in `raw/`, or explicit user takeaway), plus `wiki_dir/index.md`.
2. **Propose changes and stop:**

   | File | Action | OKF `type` | Why |
   | :--- | :----- | :--------- | :-- |

   Wait for user approval before writing.

3. **Write OKF v0.3 concept files:**
   - Required YAML keys (from `config.json`): `type`, `title`, `description` (one sentence), `generated`, `sources` (each with `id` and `resource`).
   - Add `tags` list and `stale_after` (for `Reference` docs with a known review horizon).
   - Cite specific claims using `[^source-id]` footnotes matching `sources[].id`.
   - Use relative Markdown links (`../other.md`): never `[[wikilinks]]` or leading `/`.
   - Update `wiki_dir/index.md` (preserving its `okf_version: "0.3"` bundle frontmatter). Never add frontmatter to subdirectory `index.md` files.
4. **Validate and mark session curated:**
   - Run `python3 tools/agents/grimoire/scripts/check_docs.py` and fix any errors.
   - If ingesting from `.session/<topic>/`, update that folder's `session_status` to `curated` (with `updated_at`) so `clean_sessions.py` can safely clean it later.
5. **Close:** report updated `wiki/` files, any `grimoire/` proposals left for a human, and `check_docs.py` output.
