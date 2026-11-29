#!/usr/bin/env python3
"""Session-start orientation radar for `.session/`, `grimoire/`, and `wiki/`.

Zero-dependency Python 3 script that prints active session folders, OKF v0.3
trust/freshness flags, and draft concepts so any agent or human can orient fast.

Usage:
    python3 tools/agents/grimoire/scripts/orient.py [--config tools/agents/grimoire/config.json]
"""

from __future__ import annotations

import argparse
import sys
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

SCRIPT_DIR = Path(__file__).resolve().parent
if str(SCRIPT_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPT_DIR))

from _common import (  # noqa: E402
    ConfigError,
    extract_at_timestamps,
    extract_section,
    load_config,
    parse_frontmatter,
    parse_moment,
    session_status,
    to_utc_datetime,
)


def inspect_sessions(session_dir: Path) -> list[str]:
    """Summarize subdirectories inside `session_dir` and their `session_status`."""
    if not session_dir.is_dir():
        return []
    lines: list[str] = []
    for entry in sorted(session_dir.iterdir()):
        if not entry.is_dir():
            continue
        status, updated = session_status(entry)
        lines.append(f"  * {entry.name}/ [{status}, updated: {updated}]")
    return lines


def inspect_wiki(root: Path, cfg: dict[str, Any]) -> tuple[int, list[str]]:
    """Inspect `wiki_dir` concepts for drafts, dropped verifications, and staleness."""
    wiki_rel = cfg.get("project", {}).get("wiki_dir")
    if not wiki_rel:
        return 0, []
    wiki_dir = root / wiki_rel
    if not wiki_dir.is_dir():
        return 0, []

    now_utc = datetime.now(timezone.utc)
    alerts: list[str] = []
    count = 0

    for md in sorted(wiki_dir.rglob("*.md")):
        if md.name in ("index.md", "README.md", "log.md"):
            continue
        count += 1
        rel = str(md.relative_to(root))
        parsed = parse_frontmatter(md)
        if not parsed:
            alerts.append(f"  * {rel} <- missing frontmatter")
            continue

        fields, raw_fm = parsed
        flags: list[str] = []
        if fields.get("status") == "draft":
            flags.append("draft")

        gen_ats = extract_at_timestamps(extract_section(raw_fm, "generated"))
        ver_ats = extract_at_timestamps(extract_section(raw_fm, "verified"))
        if gen_ats and ver_ats:
            gen_m = parse_moment(gen_ats[0], require_offset_for_datetime=True)
            ver_ms = [parse_moment(v, require_offset_for_datetime=True) for v in ver_ats]
            valid_vers = [to_utc_datetime(v) for v in ver_ms if v is not None]
            if gen_m and valid_vers and max(valid_vers) < to_utc_datetime(gen_m):
                flags.append("unverified-after-edit")
        elif not ver_ats:
            flags.append("unverified")

        stale_raw = fields.get("stale_after", "")
        if stale_raw:
            stale_m = parse_moment(stale_raw, require_offset_for_datetime=True)
            if stale_m and now_utc >= to_utc_datetime(stale_m):
                flags.append(f"stale_after({stale_raw})")

        if flags:
            alerts.append(f"  * {rel} [{', '.join(flags)}]")

    return count, alerts


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Print documentation and session orientation.")
    parser.add_argument("--config", type=Path, default=None, help="Path to config.json")
    parser.add_argument("--root", type=Path, default=None, help="Repository root (defaults to cwd)")
    args = parser.parse_args(argv)

    root = (args.root or Path.cwd()).resolve()
    try:
        cfg = load_config(args.config.resolve() if args.config else None)
    except ConfigError as exc:
        print(f"config error: {exc}", file=sys.stderr)
        return 2

    human_rel = cfg.get("project", {}).get("human_dir", "docs/projects/grimoire")
    human_dir = root / human_rel
    human_docs = (
        sorted(str(p.relative_to(root)) for p in human_dir.rglob("*.md"))
        if human_dir.is_dir()
        else []
    )

    session_rel = cfg.get("session_dir", ".session")
    session_lines = inspect_sessions(root / session_rel)
    wiki_count, wiki_alerts = inspect_wiki(root, cfg)

    print(f"Grimoire ({human_rel}): {len(human_docs)} doc(s)")
    for doc in human_docs:
        print(f"  * {doc}")

    print(f"\nWiki ({cfg.get('project', {}).get('wiki_dir', 'docs/projects/wiki')}): {wiki_count} concept(s)")
    if wiki_alerts:
        print("Attention:")
        for line in wiki_alerts:
            print(line)
    else:
        print("  * All concepts verified and fresh (or none compiled yet).")

    print(f"\nSessions ({session_rel}/): {len(session_lines)} folder(s)")
    for line in session_lines:
        print(line)

    return 0


if __name__ == "__main__":
    sys.exit(main())
