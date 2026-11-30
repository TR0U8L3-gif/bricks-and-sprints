---
name: grimoire-docs-verify
description: 'Surgical 1-5 file action to record human verification (`verified`) on confirmed `wiki/` concepts or retire obsolete concepts (`status: deprecated` + `superseded_by`).'
---

# Docs Verify & Deprecate

Use this skill after reading/confirming specific `wiki/` documents against reality, or when an existing concept has been superseded and needs retirement.

## Rules

- **Honest verification only:** never stamp `verified: { by: "human:<id>", at: "..." }` unless the user explicitly confirmed the document's accuracy and provided (or confirmed) their `<id>`.
- **Preserve history:** keep previous `verified` entries as historical audit trail (append new entries to the YAML list).
- **Never delete retired concepts:** set `status: deprecated`, add `superseded_by` (relative path to replacement), and explain why in the body.

## Procedure

1. Identify the 1–5 target files in `wiki_dir` (from [`config.json`](../../config.json)).
2. Read each file against the relevant source (`raw/`, `src/`, or user confirmation).
3. **If accurate and confirmed by user:**
   - Append `- { by: "human:<id>", at: "<current-UTC-RFC3339>" }` to `verified:`.
   - Do **not** alter `generated.at` (verification is not a content rewrite).
4. **If obsolete / replaced:**
   - Set `status: deprecated` and `superseded_by: <relative-path-to-replacement.md>`.
   - Update `generated.at` only if body meaning changed, and add a short deprecation note linking to the replacement.
5. Run `python3 tools/agents/grimoire/scripts/check_docs.py` to confirm zero errors.
