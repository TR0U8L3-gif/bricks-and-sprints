#!/usr/bin/env python3
"""Safe cleanup utility for `.session/<topic-slug>/` scratch folders.

By default runs in `--dry-run` mode and only targets directories whose Markdown
frontmatter explicitly declares `session_status: curated` or `disposable`.

Usage:
    python3 tools/agents/grimoire/scripts/clean_sessions.py [--dry-run | --apply] [--status curated,disposable]
"""

from __future__ import annotations

import argparse
import shutil
import sys
from pathlib import Path

SCRIPT_DIR = Path(__file__).resolve().parent
if str(SCRIPT_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPT_DIR))

from _common import ConfigError, load_config, session_status  # noqa: E402

DEFAULT_CLEANABLE = ("curated", "disposable")


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Clean finished `.session/<topic>/` directories.")
    parser.add_argument("--config", type=Path, default=None, help="Path to config.json")
    parser.add_argument("--root", type=Path, default=None, help="Repository root (defaults to cwd)")
    parser.add_argument(
        "--status",
        default=",".join(DEFAULT_CLEANABLE),
        help="Comma-separated session_status values eligible for removal (default: curated,disposable)",
    )
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--dry-run", action="store_true", help="Preview deletions without removing files (default)")
    mode.add_argument("--apply", action="store_true", help="Actually delete eligible session directories")
    args = parser.parse_args(argv)

    root = (args.root or Path.cwd()).resolve()
    try:
        cfg = load_config(args.config.resolve() if args.config else None)
    except ConfigError as exc:
        print(f"config error: {exc}", file=sys.stderr)
        return 2
    session_dir = root / cfg.get("session_dir", ".session")

    if not session_dir.is_dir():
        print(f"No {session_dir.relative_to(root)} directory found - nothing to clean.")
        return 0

    targets = {s.strip().lower() for s in args.status.split(",") if s.strip()}
    kept: list[tuple[str, str]] = []
    removed: list[tuple[Path, str]] = []

    for entry in sorted(session_dir.iterdir()):
        if not entry.is_dir():
            continue
        status, _updated_at = session_status(entry)
        if status in targets:
            removed.append((entry, status))
        else:
            kept.append((entry.name, status))

    action_label = "DELETED" if args.apply else "WOULD DELETE (dry-run)"
    print(f"Session cleanup in {session_dir.relative_to(root)}/:")
    for folder, status in removed:
        if args.apply:
            shutil.rmtree(folder)
        print(f"  [{action_label}] {folder.name}/ (session_status: {status})")

    for name, status in kept:
        print(f"  [KEEP] {name}/ (session_status: {status})")

    if not removed:
        print("  No session folders eligible for cleanup.")

    return 0


if __name__ == "__main__":
    sys.exit(main())
