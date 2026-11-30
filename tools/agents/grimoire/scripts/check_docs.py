#!/usr/bin/env python3
"""Deterministic, zero-dependency validator for `docs/` and OKF v0.3 bundles.

Driven by `tools/agents/grimoire/config.json` so the entire `tools/agents/grimoire/` folder can be copied to
any repository (IT, Science, PM) and configured without editing validation logic.

Usage:
    python3 tools/agents/grimoire/scripts/check_docs.py [--config tools/agents/grimoire/config.json] [--json] [--strict]
"""

from __future__ import annotations

import argparse
import re
import sys
from dataclasses import dataclass
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

SCRIPT_DIR = Path(__file__).resolve().parent
if str(SCRIPT_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPT_DIR))

from _common import (  # noqa: E402
    GIT_REF,
    ConfigError,
    Finding,
    extract_at_timestamps,
    extract_section,
    ignored_paths,
    load_config,
    parse_frontmatter,
    parse_moment,
    report,
    scan_document,
    to_utc_datetime,
    unquote,
    yaml_frontmatter_problems,
)


def is_under(path: Path, parent: Path) -> bool:
    """Return True if `path` resides inside `parent`."""
    try:
        path.resolve().relative_to(parent.resolve())
        return True
    except ValueError:
        return False


def check_placement(documents: list[Path], root: Path, cfg: dict[str, Any]) -> list[Finding]:
    """Ensure `docs/` holds only configured areas and allowed root files."""
    docs_dir = root / cfg["docs_root"]
    areas = set(cfg["areas"])
    root_files = set(cfg.get("root_files", ["README.md"]))
    findings: list[Finding] = []

    for path in documents:
        parts = path.relative_to(docs_dir).parts
        if len(parts) == 1:
            if path.name not in root_files:
                findings.append(
                    Finding(
                        "error",
                        str(path.relative_to(root)),
                        f"loose file in {cfg['docs_root']}/ - only {', '.join(sorted(root_files))} allowed; "
                        f"scratch belongs in {cfg.get('session_dir', '.session')}/",
                    )
                )
        elif parts[0] not in areas:
            findings.append(
                Finding(
                    "error",
                    str(path.relative_to(root)),
                    f"`{cfg['docs_root']}/{parts[0]}/` is outside configured areas ({', '.join(sorted(areas))})",
                )
            )
    return findings


def check_links(documents: list[Path], root: Path, cfg: dict[str, Any]) -> list[Finding]:
    """Validate Markdown links: no wikilinks, relative paths only, targets exist."""
    rules = cfg.get("rules", {})
    disallow_wikilinks = rules.get("disallow_wikilinks", True)
    require_relative = rules.get("require_relative_links", True)
    findings: list[Finding] = []

    for path in documents:
        rel_doc = str(path.relative_to(root))
        links, wikilinks = scan_document(path)
        if disallow_wikilinks:
            for line_no, raw_wl in wikilinks:
                findings.append(
                    Finding(
                        "error",
                        f"{rel_doc}:{line_no}",
                        f"wikilink `{raw_wl}` is disallowed - use standard relative Markdown links",
                    )
                )

        for line_no, target in links:
            clean_target = target.split("#", 1)[0].split("?", 1)[0]
            if not clean_target:
                continue
            if clean_target.startswith("/"):
                if require_relative:
                    findings.append(
                        Finding(
                            "error",
                            f"{rel_doc}:{line_no}",
                            f"leading-slash link `{target}` - use a relative path so GitHub and Obsidian resolve it",
                        )
                    )
                continue
            resolved = (path.parent / clean_target).resolve()
            if not resolved.exists():
                findings.append(
                    Finding(
                        "error",
                        f"{rel_doc}:{line_no}",
                        f"broken link target `{target}`",
                    )
                )
    return findings


def check_sources(
    path: Path, rel_doc: str, raw_fm: str, root: Path, cfg: dict[str, Any]
) -> list[Finding]:
    """Validate OKF `sources` entries: never cite scratch, resolve local paths."""
    findings: list[Finding] = []
    block = extract_section(raw_fm, "sources")
    if not block:
        return findings

    session_dir = cfg.get("session_dir", ".session").strip("/")
    if session_dir and (f"{session_dir}/" in block or f"/{session_dir}" in block):
        findings.append(
            Finding(
                "error",
                rel_doc,
                f"sources references untracked scratch (`{session_dir}/`) - cite immutable `raw/` files, URLs, or git commits",
            )
        )

    resources = re.findall(r"resource:\s*(.+)", block)
    for raw_res in resources:
        value = unquote(raw_res.strip())
        if not value or value.startswith(("http://", "https://")):
            continue
        if value.startswith("git:"):
            if not GIT_REF.fullmatch(value):
                findings.append(
                    Finding(
                        "warning",
                        rel_doc,
                        f"source `{value}` does not match `git:[<repo>]@<sha>[:<path>]`",
                    )
                )
            continue
        if value.startswith("/"):
            wiki_dir = root / cfg["project"]["wiki_dir"]
            candidate = (wiki_dir / value.lstrip("/")).resolve()
        else:
            candidate = (path.parent / value).resolve()
        if not candidate.exists():
            findings.append(
                Finding(
                    "error",
                    rel_doc,
                    f"source resource `{value}` does not resolve to an existing file",
                )
            )
    return findings


@dataclass(frozen=True)
class WikiRules:
    """OKF v0.3 settings applied to every concept page."""

    types: set[str]
    required_fields: list[str]
    allowed_statuses: set[str]
    stale_after_types: set[str]


def _has_field(fields: dict[str, str], raw_fm: str, field: str) -> bool:
    """True if `field` exists as a scalar OR as a YAML block key in raw frontmatter."""
    if fields.get(field):
        return True
    return bool(extract_section(raw_fm, field).strip())


def _check_wiki_index(index_path: Path, wiki_rel: str, expected_version: str) -> list[Finding]:
    """Validate the bundle root `index.md` and its `okf_version`."""
    if not index_path.is_file():
        return [Finding("error", f"{wiki_rel}/index.md", "wiki bundle root index.md is missing")]
    parsed = parse_frontmatter(index_path)
    if parsed is None:
        return [
            Finding(
                "error",
                f"{wiki_rel}/index.md",
                f'bundle root index.md missing YAML frontmatter (`okf_version: "{expected_version}"`)',
            )
        ]
    version = parsed[0].get("okf_version")
    if version != expected_version:
        return [
            Finding(
                "error",
                f"{wiki_rel}/index.md",
                f"expected okf_version `{expected_version}`, found `{version or 'missing'}`",
            )
        ]
    return []


def _check_wiki_concept(
    path: Path,
    rel_doc: str,
    parsed: tuple[dict[str, str], str],
    rules: WikiRules,
    root: Path,
    cfg: dict[str, Any],
    now_utc: datetime,
) -> list[Finding]:
    """Validate one OKF v0.3 concept page."""
    findings: list[Finding] = []
    fields, raw_fm = parsed

    for line_number, key, problem in yaml_frontmatter_problems(raw_fm):
        findings.append(Finding("error", rel_doc, f"`{key}` {problem} (frontmatter line {line_number})"))

    missing = [field for field in rules.required_fields if not _has_field(fields, raw_fm, field)]
    if missing:
        findings.append(Finding("error", rel_doc, f"frontmatter missing: {', '.join(missing)}"))

    doc_type = fields.get("type", "")
    if doc_type and doc_type not in rules.types:
        findings.append(
            Finding(
                "error",
                rel_doc,
                f"type `{doc_type}` outside configured wiki_types ({', '.join(sorted(rules.types))})",
            )
        )

    status = fields.get("status", "")
    if status and status not in rules.allowed_statuses:
        findings.append(
            Finding(
                "error",
                rel_doc,
                f"status `{status}` invalid - allowed: {', '.join(sorted(rules.allowed_statuses))}",
            )
        )
    if status == "deprecated" and "superseded_by" not in fields:
        findings.append(
            Finding("warning", rel_doc, "deprecated concept has no `superseded_by` link (OKF v0.3 §5.4)")
        )

    findings.extend(_check_wiki_timestamps(rel_doc, doc_type, fields, raw_fm, rules, now_utc))
    findings.extend(check_sources(path, rel_doc, raw_fm, root, cfg))
    return findings


def _check_wiki_timestamps(
    rel_doc: str,
    doc_type: str,
    fields: dict[str, str],
    raw_fm: str,
    rules: WikiRules,
    now_utc: datetime,
) -> list[Finding]:
    """Check `generated`, `verified`, and `stale_after` trust signals."""
    findings: list[Finding] = []

    gen_block = extract_section(raw_fm, "generated")
    gen_ats = extract_at_timestamps(gen_block)
    gen_moment = None
    if gen_block and not gen_ats:
        findings.append(Finding("warning", rel_doc, "`generated` block missing `at` timestamp"))
    elif gen_ats:
        gen_moment = parse_moment(gen_ats[0], require_offset_for_datetime=True)
        if gen_moment is None:
            findings.append(
                Finding("error", rel_doc, f"invalid RFC 3339 timestamp in generated.at: `{gen_ats[0]}`")
            )

    ver_block = extract_section(raw_fm, "verified")
    if ver_block:
        ver_ats = extract_at_timestamps(ver_block)
        if not ver_ats:
            findings.append(Finding("warning", rel_doc, "`verified` block has no `at` timestamp"))
        else:
            parsed_ver = []
            for timestamp in ver_ats:
                moment = parse_moment(timestamp, require_offset_for_datetime=True)
                if moment is None:
                    findings.append(
                        Finding("error", rel_doc, f"invalid RFC 3339 timestamp in verified.at: `{timestamp}`")
                    )
                else:
                    parsed_ver.append(to_utc_datetime(moment))
            if gen_moment is not None and parsed_ver:
                latest_ver = max(parsed_ver)
                if latest_ver < to_utc_datetime(gen_moment):
                    findings.append(
                        Finding(
                            "warning",
                            rel_doc,
                            "verification is older than generated.at - trust tier dropped to unverified (OKF v0.3 §5.3)",
                        )
                    )

    stale_raw = fields.get("stale_after", "")
    if doc_type in rules.stale_after_types and not stale_raw:
        findings.append(Finding("warning", rel_doc, f"type `{doc_type}` should specify `stale_after`"))
    if stale_raw:
        stale_moment = parse_moment(stale_raw, require_offset_for_datetime=True)
        if stale_moment is None:
            findings.append(Finding("error", rel_doc, f"invalid RFC 3339 `stale_after`: `{stale_raw}`"))
        elif now_utc >= to_utc_datetime(stale_moment):
            findings.append(Finding("warning", rel_doc, f"stale_after ({stale_raw}) has passed - review content"))

    return findings


def _check_index_coverage(
    concept_files: list[Path], wiki_dir: Path, root: Path, wiki_rel: str, root_index: Path
) -> list[Finding]:
    """Warn on concepts missing from the wiki index."""
    if not root_index.is_file():
        return []
    index_texts = root_index.read_text(encoding="utf-8", errors="ignore")
    for sub_index in wiki_dir.rglob("index.md"):
        if sub_index != root_index:
            index_texts += "\n" + sub_index.read_text(encoding="utf-8", errors="ignore")
    findings: list[Finding] = []
    for concept in concept_files:
        rel_to_wiki = concept.relative_to(wiki_dir).as_posix()
        if rel_to_wiki not in index_texts and concept.name not in index_texts:
            findings.append(
                Finding(
                    "warning",
                    str(concept.relative_to(root)),
                    f"concept `{rel_to_wiki}` is not listed in {wiki_rel}/index.md",
                )
            )
    return findings


def check_wiki_bundle(documents: list[Path], root: Path, cfg: dict[str, Any]) -> list[Finding]:
    """Validate the OKF v0.3 wiki bundle (`wiki_dir`) structure, frontmatter, trust, and index."""
    project_cfg = cfg.get("project", {})
    okf_cfg = cfg.get("okf", {})
    wiki_rel = project_cfg.get("wiki_dir")
    if not wiki_rel:
        return []

    wiki_dir = root / wiki_rel
    if not wiki_dir.is_dir():
        return [Finding("error", wiki_rel, "configured wiki_dir does not exist")]

    root_index = wiki_dir / "index.md"
    expected_version = str(okf_cfg.get("version", "0.3"))
    findings = _check_wiki_index(root_index, wiki_rel, expected_version)

    rules = WikiRules(
        types=set(okf_cfg.get("wiki_types", ["Concept", "Playbook", "Pitfall", "Reference"])),
        required_fields=list(
            okf_cfg.get("required_wiki_fields", ["type", "title", "description", "generated", "sources"])
        ),
        allowed_statuses=set(okf_cfg.get("allowed_statuses", ["draft", "stable", "deprecated"])),
        stale_after_types=set(okf_cfg.get("stale_after_types", ["Reference"])),
    )
    now_utc = datetime.now(timezone.utc)
    concept_files: list[Path] = []

    for path in documents:
        if not is_under(path, wiki_dir):
            continue
        rel_doc = str(path.relative_to(root))
        if path == root_index:
            continue
        if path.name == "index.md":
            if parse_frontmatter(path) is not None:
                findings.append(
                    Finding("warning", rel_doc, "subdirectory index.md must not carry frontmatter (OKF v0.3 §8)")
                )
            continue
        if path.name == "log.md":
            if parse_frontmatter(path) is not None:
                findings.append(
                    Finding("warning", rel_doc, "log.md must not carry frontmatter (OKF v0.3 §9)")
                )
            continue
        if path.name == "README.md":
            continue

        concept_files.append(path)
        parsed = parse_frontmatter(path)
        if parsed is None:
            findings.append(Finding("error", rel_doc, "missing YAML frontmatter in wiki concept"))
            continue
        findings.extend(_check_wiki_concept(path, rel_doc, parsed, rules, root, cfg, now_utc))

    if cfg.get("rules", {}).get("require_index_coverage", True):
        findings.extend(_check_index_coverage(concept_files, wiki_dir, root, wiki_rel, root_index))
    return findings


def check_grimoire(root: Path, cfg: dict[str, Any]) -> list[Finding]:
    """Check map line ceilings (maps point, wiki explains)."""
    project_cfg = cfg.get("project", {})
    ceiling = int(project_cfg.get("map_ceiling", 120))
    hard_ceiling = int(project_cfg.get("map_hard_ceiling", 250))
    findings: list[Finding] = []

    map_targets: set[Path] = set()
    for pattern in project_cfg.get("map_files", []):
        for match in root.glob(pattern):
            if match.is_file():
                map_targets.add(match.resolve())

    for map_path in sorted(map_targets):
        line_count = len(map_path.read_text(encoding="utf-8", errors="ignore").splitlines())
        rel_doc = str(map_path.relative_to(root))
        if line_count > hard_ceiling:
            findings.append(
                Finding(
                    "error",
                    rel_doc,
                    f"{line_count} lines exceeds hard ceiling ({hard_ceiling}) - maps point, wiki explains",
                )
            )
        elif line_count > ceiling:
            findings.append(
                Finding(
                    "warning",
                    rel_doc,
                    f"{line_count} lines exceeds soft ceiling ({ceiling}) - keep maps concise",
                )
            )

    return findings


def check_raw(documents: list[Path], root: Path, cfg: dict[str, Any]) -> list[Finding]:
    """Ensure immutable `raw/` documents do not carry OKF `type:` concept frontmatter."""
    raw_rel = cfg.get("project", {}).get("raw_dir")
    if not raw_rel or not (root / raw_rel).is_dir():
        return []
    raw_dir = root / raw_rel
    findings: list[Finding] = []
    for path in documents:
        if not is_under(path, raw_dir) or path.name == "README.md":
            continue
        parsed = parse_frontmatter(path)
        if parsed and "type" in parsed[0]:
            findings.append(
                Finding(
                    "warning",
                    str(path.relative_to(root)),
                    "raw/ source carries `type:` frontmatter - raw inputs should remain non-concept sources",
                )
            )
    return findings


def run_checks(root: Path, cfg: dict[str, Any]) -> tuple[list[Path], list[Finding]]:
    """Run all deterministic documentation checks and return `(documents, findings)`."""
    root = root.resolve()
    docs_dir = root / cfg["docs_root"]
    if not docs_dir.is_dir():
        return [], [Finding("error", cfg["docs_root"], f"{cfg['docs_root']}/ directory not found")]

    everything = [p for p in docs_dir.rglob("*") if p.is_file()]
    skip = ignored_paths(everything, cwd=root)
    documents = sorted(p for p in everything if p.suffix == ".md" and p not in skip)

    findings = [
        *check_placement(documents, root, cfg),
        *check_links(documents, root, cfg),
        *check_wiki_bundle(documents, root, cfg),
        *check_grimoire(root, cfg),
        *check_raw(documents, root, cfg),
    ]
    return documents, findings


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Validate repository docs and OKF v0.3 bundle.")
    parser.add_argument("--config", type=Path, default=None, help="Path to config.json")
    parser.add_argument("--root", type=Path, default=None, help="Repository root (defaults to cwd)")
    parser.add_argument("--json", action="store_true", help="Emit JSON output")
    parser.add_argument("--strict", action="store_true", help="Exit 1 on warnings as well as errors")
    args = parser.parse_args(argv)

    root = (args.root or Path.cwd()).resolve()
    cfg_path = args.config.resolve() if args.config else None
    try:
        cfg = load_config(cfg_path)
    except ConfigError as exc:
        print(f"config error: {exc}", file=sys.stderr)
        return 2

    documents, findings = run_checks(root, cfg)
    return report(
        findings,
        json_mode=args.json,
        json_extra={"documents_checked": len(documents)},
        summary=lambda errors, warnings: (
            f"{len(documents)} documents checked - {len(errors)} errors, {len(warnings)} warnings"
        ),
        strict=args.strict,
    )


if __name__ == "__main__":
    sys.exit(main())
