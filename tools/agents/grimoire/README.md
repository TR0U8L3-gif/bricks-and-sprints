# Grimoire Documentation Agent

Grimoire is a self-contained, vendor-neutral documentation agent that combines [OKF v0.3](../../../docs/processes/documenting/open-knowledge-format.md), [LLM Wiki](https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f) conventions, and deterministic Python 3 (`stdlib`-only) validation. Everything the agent needs lives in this folder; the AI client reaches it through `.agents/skills/` symlinks.

This file is the complete reference for how documentation works in this repository. A two-minute overview for humans lives in [Grimoire Documentation Agent](../../../docs/processes/documenting/grimoire.md).

## Naming: Agent vs Handbook

**Grimoire** is both the agent and the human handbook it serves:

- **`docs/projects/grimoire/`**: the human project handbook. Written, reviewed, and moved by humans. The agent may read it and **propose** new files or edits, but it never overwrites them silently.
- **`tools/agents/grimoire/`** (this folder): the agent: rules, config, skills, prompts, and scripts.

Anything the agent drafts for `docs/projects/grimoire/` is a proposal until a human accepts it.

## Requirements

- **Python 3.9+**: scripts use the standard library only (`pathlib`, `json`, `re`, `subprocess`, `unittest`). No `pip install` needed.
- Any OS with a POSIX shell (macOS, Linux, WSL). On Windows, install skills in copy mode (see below).

## Structure

```text
grimoire/
├── AGENTS.md                # Rules the agent follows (read this first)
├── config.json              # The only project-specific file (paths, OKF rules)
├── README.md                # This file
├── prompts/
│   └── guardian.md          # Read-only audit role for grimoire-docs-audit
├── scripts/
│   ├── _common.py           # Shared stdlib helpers (frontmatter, links, git)
│   ├── check_docs.py        # Deterministic docs + OKF v0.3 validator
│   ├── clean_sessions.py    # .session/ lifecycle cleanup
│   ├── doctor.py            # Package health check (config, skills, symlinks, links)
│   ├── install_skills.py    # Install skills as symlinks or copies
│   └── orient.py            # Session-start radar (grimoire, wiki, sessions)
├── skills/
│   ├── grimoire-session-idea/   # Orient & open new .session/<topic>/
│   ├── grimoire-session-dump/   # Checkpoint chat decisions before /plan
│   ├── grimoire-session-curate/ # ETL: sync plan vs reality, write candidates.md
│   ├── grimoire-wiki-ingest/    # Compile candidates into OKF v0.3 wiki pages
│   ├── grimoire-wiki-ask/       # Read-only Q&A from grimoire/ and wiki/
│   ├── grimoire-docs-lint/      # Fast structural check (check_docs.py + orient.py)
│   ├── grimoire-docs-verify/    # Surgical human-verification or deprecation
│   └── grimoire-docs-audit/     # Deep semantic audit (guardian.md role)
└── tests/
    ├── test_scripts.py        # Script unit tests
    └── test_agent_package.py  # Package integrity tests (config, skills, symlinks)
```

## Knowledge Layers

Grimoire moves knowledge through four layers. Paths come from `config.json`, never hardcoded in skills.

| Layer | Path | Who writes | Rule |
| :--- | :--- | :--- | :--- |
| **Scratch** | `.session/<topic-slug>/` | Agent & human | Ephemeral, gitignored, tagged with `session_status` for safe cleanup |
| **Immutable inputs** | `docs/projects/raw/` | Human | Read-only once added; no `type:` frontmatter |
| **Human handbook** | `docs/projects/grimoire/` | Human | The agent may read and **propose** edits; it never overwrites silently |
| **Compiled wiki** | `docs/projects/wiki/` | Agent compiles, human verifies | OKF v0.3 bundle; durable, non-obvious knowledge only |

## Documentation Lifecycle

```text
  grimoire-session-idea ──▶ grimoire-session-dump ──▶ (/plan & build) ──▶ grimoire-session-curate
                                                                                    │
  (read-only Q&A) ──▶ grimoire-wiki-ask             grimoire-wiki-ingest ◀──────────┘
                                                            │
  (fast / surgical / deep checks) ──▶ grimoire-docs-lint | verify | audit
```

1. **Explore**: `grimoire-session-idea` runs `orient.py`, reads the existing handbook and wiki, and opens `.session/<topic-slug>/`. It does not touch `src/` or `docs/`.
2. **Checkpoint**: `grimoire-session-dump` writes decisions, rejected alternatives, constraints, and open questions into `.session/<topic-slug>/brief.md` before `/plan` or `/compact`.
3. **Build**: planning and implementation happen; documentation stays untouched during this stage.
4. **Curate**: `grimoire-session-curate` compares the plan against what was actually built (git diff), strips raw code and chat noise, and produces `.session/<topic-slug>/candidates.md`.
5. **Compile**: `grimoire-wiki-ingest` proposes a change table, then writes approved OKF v0.3 pages, updates `wiki/index.md`, and marks the session `curated`.
6. **Verify**: `grimoire-docs-verify` stamps `verified` entries on 1–5 confirmed pages, or retires superseded concepts with `status: deprecated` + `superseded_by`.
7. **Guard**: `grimoire-docs-lint` runs after edits and before commits; `grimoire-docs-audit` performs a periodic semantic sweep.
8. **Clean up**: `clean_sessions.py --apply` removes sessions already marked `curated` or `disposable`.

### Skills

| Skill | Trigger | Output |
| :--- | :--- | :--- |
| `grimoire-session-idea` | New task, sprint, or problem | Oriented `.session/<topic-slug>/` |
| `grimoire-session-dump` | Before `/plan`, implementation, or `/compact` | `brief.md` with decisions and risks |
| `grimoire-session-curate` | After planning and building | Normalized `candidates.md` |
| `grimoire-wiki-ingest` | Durable knowledge is ready | OKF v0.3 pages + updated `wiki/index.md` |
| `grimoire-wiki-ask` | A question about the project | Read-only answer with file citations and trust tiers |
| `grimoire-docs-lint` | After edits, before commits | Structural findings (links, frontmatter, orphans) |
| `grimoire-docs-verify` | A human confirmed 1–5 pages | `verified` stamps or deprecations |
| `grimoire-docs-audit` | End of sprint, milestone, or monthly | Semantic audit report (drift, contradictions, duplication) |

## What Enters the Wiki

A fact is compiled into `wiki/` only when **all three** hold:

1. It will still matter in six months.
2. It cannot be recovered quickly by reading `src/` or live project files.
3. Someone on the team or a future agent will look for it.

**Keep:** intent and rejected alternatives (_why not X_), pitfalls named after their symptom (_Symptom → Cause → How to spot → Mitigation_), cross-source domain rules, and external constraints.

**Leave out:** raw code, file listings, session narration ("first we tried A, then B"), and current task lists.

## OKF v0.3 Contract

Every wiki page carries required frontmatter (`type`, `title`, `description`, `generated`, `sources`) and cites its evidence:

- Sources are immutable: a file in `raw/`, a URL, or a git commit (`git:@<sha>:<path>`).
- `.session/` is **never** cited from `docs/`; it is scratch, not evidence.
- Prose cites sources with footnotes (`[^id]`) matching `sources[].id`.
- Links are relative Markdown links: never `[[wikilinks]]` or leading `/`.
- Trust tiers (`unverified`, `machine-confirmed`, `human-reviewed`) are derived from verification events at or after `generated.at`.
- Human verification is never forged: `verified: { by: "human:<id>", at: "..." }` is only written when that person explicitly confirmed the content.

See [Open Knowledge Format](../../../docs/processes/documenting/open-knowledge-format.md) for the format itself.

## Deterministic Checks

Run from the **repository root**; standard library only:

```bash
python3 tools/agents/grimoire/scripts/orient.py                        # Session & wiki radar
python3 tools/agents/grimoire/scripts/check_docs.py                    # Validate docs/ + OKF v0.3
python3 tools/agents/grimoire/scripts/check_docs.py --strict           # Same, but warnings fail the gate
python3 tools/agents/grimoire/scripts/clean_sessions.py --dry-run      # Preview session cleanup
python3 tools/agents/grimoire/scripts/doctor.py                        # Agent package health check
python3 tools/agents/grimoire/scripts/install_skills.py --check        # Verify .agents/skills
python3 -m unittest discover -s tools/agents/grimoire/tests -v         # Unit tests
```

- `check_docs.py` is the gate for `docs/`: it fails on broken links, invalid frontmatter, missing index coverage, oversized maps, and `.session/` citations. `--strict` also fails on warnings (use it before commits).
- All scripts exit `0` on success, `1` when findings block the gate, and `2` on a missing or invalid `config.json`.
- Navigation is folder-based: `docs/README.md` links areas only, and each directory owns its `README.md`. There is deliberately no per-file table of contents to maintain.
- `orient.py` is the cheap radar used at session start.
- `clean_sessions.py` never deletes `active` or untagged sessions.
- `doctor.py` is the gate for this package: it validates `config.json`, directory layout, skill metadata, `.agents/skills` entries, and Markdown links inside `tools/agents/grimoire/`. Add `--tests` to run the suite in one command.

## Guardrails

**Write envelope:** the agent writes **only** inside `session_dir` (`.session/`) and `project.wiki_dir` (`docs/projects/wiki/`). Everything else, including `docs/projects/grimoire/`, `docs/processes/`, and `docs/products/`, receives proposals, never silent writes.

The agent never:

- overwrites `docs/projects/grimoire/` or any other human-owned area without explicit approval;
- edits `docs/projects/raw/` (immutable) or drafts into human-owned docs on its own;
- cites `.session/` from committed documentation;
- invents human verification or backdates timestamps;
- writes `[[wikilinks]]` or absolute links;
- commits raw code dumps or chat transcripts into the wiki.

When a rule and a request conflict, the agent stops and asks rather than guessing.

> ADRs are not part of this setup. If a project needs them, add `project.adr_dir` to `config.json`, a placement rule to `check_docs.py`, and describe the convention in that directory's `README.md`.

## Installing Skills

The AI client discovers skills through `.agents/skills/`. Install or refresh them with:

```bash
python3 tools/agents/grimoire/scripts/install_skills.py            # auto: symlink, copy fallback
python3 tools/agents/grimoire/scripts/install_skills.py --mode copy  # Windows / archives
python3 tools/agents/grimoire/scripts/install_skills.py --check      # verify only
```

Re-run after adding, renaming, or removing a skill. `--force` replaces existing entries; `--prune` removes stale `grimoire-*` entries from the target.

## Configuration

Edit **only** [`config.json`](config.json):

- `areas` & `docs_root`: match your directory names (e.g. `["process", "product", "project"]`).
- `project.human_dir`, `project.raw_dir`, `project.wiki_dir`: map the human handbook, immutable inputs, and OKF v0.3 wiki bundle.
- `okf.wiki_types`: adjust concept types to your domain (e.g. `feature`, `module`, `pitfall` for IT; `Protocol`, `Dataset`, `Experiment` for Science).
- `session_dir`: scratchpad directory excluded from git (`.session`).

`doctor.py` fails on missing keys, wrong types, unknown top-level keys, missing directories, or an unsupported OKF version.

## Wiring

1. Root `AGENTS.md` points to `tools/agents/grimoire/AGENTS.md`.
2. `.agents/skills/` contains one entry per skill, installed by `install_skills.py`.
3. `config.json` maps this repository's paths and OKF types.

No `CLAUDE.md`, no vendor-specific setup, no CI required.

## Porting to Another Repository

1. Copy `tools/agents/grimoire/` into the target repository.
2. Edit `config.json` to match that repository's paths and domain types.
3. Run `python3 tools/agents/grimoire/scripts/install_skills.py` from the target root.
4. Point the root `AGENTS.md` to `tools/agents/grimoire/AGENTS.md`.

No `pip install`. No vendor lock-in. Python 3 stdlib only.
