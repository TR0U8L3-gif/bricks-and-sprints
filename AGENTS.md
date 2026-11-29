# AGENTS instructions

Follow [`tools/agents/grimoire/AGENTS.md`](tools/agents/grimoire/AGENTS.md) and [`tools/agents/grimoire/config.json`](tools/agents/grimoire/config.json) for all documentation and session workflows in this repository.

## Language Policy

- **100% English:** all committed documentation, comments, and templates in this repository are written in English.
- **No em dashes:** never use `—` in committed documentation. Use `:` or `-` instead, depending on the context.

## Documenting Policy

- **Scratch stays out of `docs/`:** place temporary plans, brainstorms, and checkpoints in `.session/<topic-slug>/` with `session_status: active | curated | disposable`.
- **Project knowledge boundaries:**
  - `docs/processes/`: human-owned process documentation (never overwrite without explicit confirmation).
  - `docs/products/`: human-owned product documentation (never overwrite without explicit confirmation).
  - `docs/projects/grimoire/`: human-owned project handbook (never overwrite without explicit confirmation).
  - `docs/projects/raw/`: immutable external inputs (never edit).
  - `docs/projects/wiki/`: LLM-compiled **OKF** knowledge bundle for this project (verified by humans).
