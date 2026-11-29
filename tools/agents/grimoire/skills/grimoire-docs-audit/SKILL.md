---
name: grimoire-docs-audit
description: Deep periodic semantic audit of `docs/` (read-only analysis via `tools/agents/grimoire/prompts/guardian.md`) checking drift against `git log`, contradictions, `grimoire/` vs `wiki/` duplication, and stale concepts.
---

# Docs Audit (Deep Semantic Sweep)

Use this skill periodically (end of sprint, before a milestone/release, or monthly), **not** on every small edit (use `grimoire-docs-lint` for fast checks).

## Procedure

1. **Follow `tools/agents/grimoire/prompts/guardian.md` strictly in read-only mode first:**
   - Run `python3 tools/agents/grimoire/scripts/check_docs.py` and `python3 tools/agents/grimoire/scripts/orient.py`.
   - Check recent `git log --oneline -20` and `raw/` files to detect semantic drift, contradictions, duplication between `human_dir` (`grimoire/`) and `wiki_dir`, misclassified `Pitfall`s, and unverified/stale docs.
2. **Present the prioritized findings table and STOP:**
   - Do not modify files during the audit pass.
   - Group actionable items clearly:
     - **Apply to `wiki/` (awaiting approval):** contradictions, retired `Pitfall`s, missing `wiki/index.md` links.
     - **For human decision:** updates to `grimoire/`, `processes/`, `products/`, or new `raw/` captures needed.
3. Only after the user approves specific `wiki/` fixes, apply them and re-run `python3 tools/agents/grimoire/scripts/check_docs.py`.
