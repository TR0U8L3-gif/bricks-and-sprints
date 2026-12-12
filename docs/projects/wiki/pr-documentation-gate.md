---
type: Reference
title: "Pull request documentation gate"
description: "Which validators run on a pull request, what each one enforces, how to reproduce them locally, and which half of the merge block lives outside the repository."
generated:
  by: "deepseek-harness/deepseek-flash"
  at: "2026-12-12T15:45:00Z"
sources:
  - id: issue-3
    resource: "https://github.com/TR0U8L3-gif/bricks-and-sprints/issues/3"
  - id: workflow
    resource: "https://github.com/TR0U8L3-gif/bricks-and-sprints/blob/main/.github/workflows/docs-check.yml"
  - id: grimoire-rules
    resource: "https://github.com/TR0U8L3-gif/bricks-and-sprints/blob/main/tools/agents/grimoire/AGENTS.md"
  - id: path-filter
    resource: "https://github.com/rjmurillo/ai-agents/issues/606"
tags:
  - github
  - ci
  - documentation
status: draft
stale_after: "2027-06-01"
---

# Pull request documentation gate

Every pull request runs the same documentation validators that the team runs locally, plus a Markdown style and spelling check. The workflow reports one aggregate status check named `Gate`.[^issue-3][^workflow]

## What runs

| Job | Validator | What it enforces |
| :--- | :--- | :--- |
| Docs structure and tests | `check_docs.py --strict` | File placement, relative links, OKF v0.3 frontmatter, `index.md` coverage, warnings treated as errors |
| Docs structure and tests | `doctor.py --tests` | Grimoire config, skill frontmatter, `.agents/skills` symlinks, unit tests |
| Docs structure and tests | `prepare_content.py` | The staging step of the published site, so a change that would break the Pages build fails on the pull request |
| Markdown and spelling | `markdownlint-cli2` | Style rules from `.markdownlint.jsonc` |
| Markdown and spelling | `cspell` | Spelling with the English and Polish dictionaries from `.cspell.json` |
| Gate | none | Fails when any validator job failed or was cancelled, and reports the single check the ruleset requires |

The validators are the same ones described in [the Grimoire rules][^grimoire-rules]. Nothing is reimplemented in the workflow.

## The merge block is not in the repository

The workflow only reports a result. Merging is blocked by a repository ruleset on `main` that lists `Gate` as a required status check, which is the separate branch protection task.[^issue-3]

Order matters:

1. Merge the workflow.
2. Let it run once on `main`, so the check exists.
3. Add the ruleset that requires `Gate`.

A required check that has never reported shows as "Expected, waiting for status to be reported" and blocks every pull request, including a correct one.

## Running the same checks locally

| Check | Command |
| :--- | :--- |
| Docs structure and OKF | `python3 tools/agents/grimoire/scripts/check_docs.py --strict` |
| Grimoire package and tests | `python3 tools/agents/grimoire/scripts/doctor.py --tests` |
| Markdown style | `npx --yes markdownlint-cli2@0.24.2 "**/*.md" "#node_modules" "#.session"` |
| Spelling | `npx --yes -p cspell@10.7.0 -p @cspell/dict-pl_pl@3.0.8 cspell --no-progress --gitignore "**/*.md" "**/*.py" "**/*.yml"` |

The pinned versions in the two `npx` commands are the versions the workflow uses. When the editor and the command line disagree, the command line is authoritative, because that is what the gate runs.

## Pitfalls

### Required check stuck in pending

A `paths:` filter on the job that feeds a required check leaves every pull request that does not touch those paths waiting forever. The workflow therefore has no path filter, and the Python job runs on every pull request for about a second.[^path-filter]

### A silent duplicate `import` key

The cspell configuration is shared by the command line and the editor extension. It used to be `.cspell.yaml` and ended with `import: []`. Adding an `import:` block at the top created a duplicate YAML key, the parser kept the last one, and every imported dictionary was dropped without an error. The symptom looks like a broken editor: the command line flags Polish words that the editor accepts. `cspell trace <word>` names the dictionaries that answer a word, which is the fastest diagnosis. The configuration is now `.cspell.json`, where a duplicate key is invalid instead of silently ignored, and the editor quick fix can write into the shared file.

### Editor and CI disagree on Polish words

In the editor the Polish dictionary comes from the Polish dictionary extension, in CI from the npm package that the configuration imports. Both sides read the same `.cspell.json`, so the word list is shared. A word added only through the editor settings is invisible to CI and the next pull request fails for a reason the author cannot see. Add words to `words` in `.cspell.json` and commit the change.

If the editor still flags Polish words after the extension is installed, run the command "Enable Polish Spell Checker Dictionary in Workspace" from the command palette.

## Related

- [Issue templates: features, tasks, and bugs](issue-templates.md): what a new issue sets before any pull request exists.
- [GitHub Projects board model and views](github-projects-board.md): the board the work comes from.
- [Documenting](../../processes/documenting/documenting.md): where documentation belongs and which language it uses.

[^issue-3]: Issue #3, "Konfiguracja GitHub Actions sprawdzających stan dokumentacji przy PR", <https://github.com/TR0U8L3-gif/bricks-and-sprints/issues/3>.

[^workflow]: Workflow file, `.github/workflows/docs-check.yml`, <https://github.com/TR0U8L3-gif/bricks-and-sprints/blob/main/.github/workflows/docs-check.yml>.

[^grimoire-rules]: Grimoire agent rules, `tools/agents/grimoire/AGENTS.md`, <https://github.com/TR0U8L3-gif/bricks-and-sprints/blob/main/tools/agents/grimoire/AGENTS.md>.

[^path-filter]: Report of the same failure mode, "Validate Generated Files required check blocks PRs when path filters do not match", <https://github.com/rjmurillo/ai-agents/issues/606>.
