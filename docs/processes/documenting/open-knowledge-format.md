# Open Knowledge Format (OKF) & LLM Wiki Inspiration

Our knowledge system combines two complementary open patterns: **LLM Wiki** for how knowledge is compiled from immutable sources over time, and **Open Knowledge Format (OKF v0.3)** for structuring Markdown + YAML frontmatter so both humans and AI agents can trust and traverse it without vendor lock-in.

## Core References

- **LLM Wiki (Andrej Karpathy):** <https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f>
  - Introduces the three-layer architecture (_Raw sources_ -> _LLM-compiled Wiki_ -> _Schema/AGENTS.md_) and the core operations (`Ingest`, `Query`, `Lint`) so knowledge compounds instead of being re-derived on every prompt.
- **OKF v0.3 Announcement (Google Cloud Blog):** <https://cloud.google.com/blog/products/data-analytics/introducing-okf-v0-3>
- **OKF v0.2 Hardening (Google Cloud Blog):** <https://cloud.google.com/blog/products/data-analytics/okf-v0-2-adds-trust-signals>
- **OKF Introduction (Google Cloud Blog):** <https://cloud.google.com/blog/products/data-analytics/how-the-open-knowledge-format-can-improve-data-sharing>
- **Open Knowledge Format Repository:** <https://github.com/open-knowledge-format/open-knowledge-format/>
  - Open, vendor-neutral specification, conformance validator, static HTML graph visualizer (`viz.html`), and official `okf-generate` / `okf-consume` Agent Skills.

## How This Repository Applies Them

- `docs/projects/wiki/` is an **OKF v0.3 bundle** (`index.md` declares `okf_version: "0.3"`), while `log.md` is intentionally omitted because Git supplies our chronological log.
- `docs/projects/raw/` provides the immutable input layer from LLM Wiki without `type:` frontmatter.
- `docs/projects/grimoire/` keeps concise human-authored maps and guides separate from LLM-compiled pages.
