# Documentation & Knowledge Agent Rules

Read [`config.json`](config.json) first to resolve this repository's exact directory paths, allowed `wiki_types`, and `session_dir`. Never hardcode paths that `config.json` defines.

## 0. Naming: Agent vs Handbook

**Grimoire** names both the agent (this folder) and the human handbook it serves (`docs/projects/grimoire/`). The overlap is intentional:

- **This folder** (`tools/agents/grimoire/`) contains the engine: rules, config, skills, prompts, and scripts.
- **`docs/projects/grimoire/`** is the human handbook. The agent may read it and **propose** new files or edits, but a human reads, approves, and moves them into place.

Anything the agent drafts for `docs/projects/grimoire/` is a proposal, never a silent write.

## 1. Layer Boundaries (Non-Negotiable)

| Layer                | Path (from `config.json`)                         | Who writes                     | Mutability                                                           |
| :------------------- | :------------------------------------------------ | :----------------------------- | :------------------------------------------------------------------- |
| **Scratch**          | `session_dir` (`.session/<topic>/`)               | Agent & human                  | Ephemeral, untracked, disposable via `session_status`                |
| **Immutable Inputs** | `project.raw_dir`                                 | Human drops files in           | Read-only for agents; no `type:` frontmatter                         |
| **Human Handbook**   | `project.human_dir` (`grimoire/`) & other `areas` | Human                          | Agents may read and **propose** edits; never overwrite silently      |
| **Compiled Wiki**    | `project.wiki_dir` (`wiki/`)                      | Agent compiles, human verifies | OKF v0.3 Markdown bundle; only durable non-obvious knowledge         |

**Write envelope:** agents write only to `session_dir` and `project.wiki_dir`. Every other path receives proposals, never writes.

## 2. What Belongs in `wiki/`

A fact enters `wiki/` only if **all three** hold:

1. It will still matter in six months.
2. It cannot be recovered quickly by reading `src/` or live project files.
3. Someone on the team or a future agent will go looking for it.

Keep: **intent & rejected alternatives**, **pitfalls named after their symptom**, **cross-source domain rules**, and **external constraints**.
Drop: raw code dumps, file trees, session narration, and current task lists.

## 3. Formatting & Linking Rules

- Use **relative Markdown links** (`[Title](../other.md)`). Never use `[[wikilinks]]` or leading `/` links in Markdown bodies.
- Follow OKF v0.3 in `wiki/`: required frontmatter (`type`, `title`, `description`, `generated`, `sources`), RFC 3339 timestamps with `Z` or offset, `sources[].id` matched with `[^id]` footnotes in prose.
- **Never forge human verification:** only stamp `verified: { by: "human:<id>", at: "..." }` when that person explicitly confirmed the content and provided their ID.
- Never cite `session_dir` in `docs/`. Cite immutable `raw/` files, URLs, or git commits (`git:@<sha>:<path>`).
- **Quote values with YAML markers:** wrap a `description` (skill or OKF) in single quotes when it contains `": "` or `" #"`. An unquoted value makes strict YAML parsers reject the whole frontmatter, and clients that parse it with a real YAML library (such as the DeepSeek Harness skill loader) then skip the file silently. `doctor.py` and `check_docs.py` report it as an error.

## 4. Standard Workflow (`grimoire-*` Skills)

1. `grimoire-session-idea`: orient (`tools/agents/grimoire/scripts/orient.py`), open `.session/<topic>/`, explore without editing `src/` or `docs/`.
2. `grimoire-session-dump`: checkpoint chat decisions and rejections into `.session/<topic>/` before `/plan` or `/compact`.
3. `grimoire-session-curate`: after planning/building, sync reality vs plan and normalize clean candidates (strip code/noise).
4. `grimoire-wiki-ingest`: propose and compile durable knowledge into `wiki/`, update `wiki/index.md`, mark session `curated`.
5. `grimoire-wiki-ask`: strictly read-only lookup from `grimoire/` and `wiki/`.
6. `grimoire-docs-lint` / `grimoire-docs-verify` / `grimoire-docs-audit`: fast structural check, surgical verification/deprecation, and deep semantic review.

## 5. Deterministic Tooling

All scripts are Python 3.9+ standard library only. Run them from the repository root:

| Command | Purpose |
| :--- | :--- |
| `python3 tools/agents/grimoire/scripts/orient.py` | Session-start radar: handbook, wiki, sessions |
| `python3 tools/agents/grimoire/scripts/check_docs.py` | Gate for `docs/`: links, placement, OKF v0.3, index coverage (`--strict` fails on warnings) |
| `python3 tools/agents/grimoire/scripts/doctor.py --tests` | Gate for this package: config, layout, skills, symlinks, package links, unit tests |
| `python3 tools/agents/grimoire/scripts/install_skills.py` | Install or refresh `.agents/skills` entries (symlink or copy) |
| `python3 tools/agents/grimoire/scripts/clean_sessions.py --dry-run` | Preview cleanup of `curated` / `disposable` sessions |

`doctor.py` validates `config.json` (required keys, types, unknown keys, OKF version, referenced directories), skill frontmatter, `.agents/skills` integrity, and relative Markdown links inside this package. Use `--json` for machine-readable output.
