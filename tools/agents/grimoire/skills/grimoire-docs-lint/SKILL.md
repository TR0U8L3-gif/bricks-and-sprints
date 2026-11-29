---
name: grimoire-docs-lint
description: Fast, low-token deterministic health check running `tools/agents/grimoire/scripts/check_docs.py --strict` and `orient.py` to catch broken links, invalid OKF v0.3 frontmatter, dropped verifications, and stale concepts.
---

# Docs Lint (Fast Structural Check)

Use this skill frequently (before commits, after edits, or when checking if `docs/` is clean) without triggering an expensive semantic audit.

## Procedure

1. Run the zero-dependency checker in strict mode (warnings fail the gate) and the orientation summary:

   ```bash
   python3 tools/agents/grimoire/scripts/check_docs.py --strict
   python3 tools/agents/grimoire/scripts/orient.py
   ```

2. Report:
   - Any **errors** (broken links, `[[wikilinks]]`, missing OKF fields, `.session/` cited in `sources`, map hard ceiling exceeded): offer to fix mechanical issues in `wiki/` or report issues in human-owned directories.
   - Any **warnings** (concepts missing from `wiki/index.md`, `verified.at < generated.at`, expired `stale_after`, oversized maps).
3. Do not perform a full repository or `git log` semantic audit unless the user asks for `grimoire-docs-audit`.
