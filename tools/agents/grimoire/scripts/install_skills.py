#!/usr/bin/env python3
"""Install Grimoire skills into the client's skills directory.

Supports symlinks (POSIX) and copies (Windows, archives, restricted environments),
plus a read-only `--check` mode suitable for CI or `doctor.py`.

Usage:
    python3 tools/agents/grimoire/scripts/install_skills.py [--root PATH]
        [--target .agents/skills] [--mode auto|symlink|copy] [--force] [--check] [--prune]
"""

from __future__ import annotations

import argparse
import json
import os
import shutil
import sys
from pathlib import Path

SCRIPT_DIR = Path(__file__).resolve().parent
PACKAGE_DIR = SCRIPT_DIR.parent
SKILLS_DIR = PACKAGE_DIR / "skills"

if str(SCRIPT_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPT_DIR))

from _common import iter_skills, skill_entry_problem  # noqa: E402


def _remove(path: Path) -> None:
    if path.is_symlink() or path.is_file():
        path.unlink()
    elif path.is_dir():
        shutil.rmtree(path)


def install_one(source: Path, destination: Path, mode: str, force: bool) -> str:
    """Install a single skill and return a human-readable action."""
    if destination.is_symlink() or destination.exists():
        if not force:
            return "exists"
        _remove(destination)

    destination.parent.mkdir(parents=True, exist_ok=True)
    if mode == "copy":
        shutil.copytree(source, destination)
        return "copied"

    relative = os.path.relpath(source, destination.parent)
    try:
        destination.symlink_to(relative, target_is_directory=True)
    except OSError as exc:
        if mode != "auto":
            raise
        shutil.copytree(source, destination)
        return f"copied (symlink unavailable: {exc.__class__.__name__})"
    return f"linked -> {relative}"


def verify_one(source: Path, destination: Path) -> str | None:
    """Return a problem description, or `None` when the entry is correct."""
    problem = skill_entry_problem(source, destination)
    if problem is None:
        return None
    code, detail = problem
    messages = {
        "missing": "missing",
        "broken": "broken symlink",
        "wrong_target": f"points to {detail}",
        "no_skill_md": "missing SKILL.md",
        "bad_type": "unexpected file type",
    }
    return messages[code]


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Install Grimoire skills for the AI client.")
    parser.add_argument("--root", type=Path, default=None, help="Repository root (defaults to cwd)")
    parser.add_argument("--target", type=Path, default=Path(".agents/skills"), help="Skills install directory")
    parser.add_argument(
        "--mode",
        choices=("auto", "symlink", "copy"),
        default="auto",
        help="auto tries symlinks and falls back to copies",
    )
    parser.add_argument("--force", action="store_true", help="Replace existing entries")
    parser.add_argument("--check", action="store_true", help="Verify installation without changing files")
    parser.add_argument("--prune", action="store_true", help="Remove stale grimoire-* entries")
    parser.add_argument("--json", action="store_true", help="Emit JSON output")
    args = parser.parse_args(argv)

    root = (args.root or Path.cwd()).resolve()
    target = args.target if args.target.is_absolute() else root / args.target
    skills = iter_skills()
    if not skills:
        print(f"No skills found in {SKILLS_DIR}", file=sys.stderr)
        return 1

    results: dict[str, str] = {}
    problems: dict[str, str] = {}

    if args.check:
        for skill in skills:
            problem = verify_one(skill, target / skill.name)
            if problem:
                problems[skill.name] = problem
            else:
                results[skill.name] = "ok"
    else:
        for skill in skills:
            destination = target / skill.name
            results[skill.name] = install_one(skill, destination, args.mode, args.force)
        if args.prune and target.is_dir():
            expected = {skill.name for skill in skills}
            for entry in sorted(target.iterdir()):
                if entry.name.startswith("grimoire-") and entry.name not in expected:
                    _remove(entry)
                    results[entry.name] = "pruned"

    if args.json:
        print(json.dumps({"results": results, "problems": problems}, indent=2))
    else:
        for name, action in sorted(results.items()):
            print(f"{action.upper():<8} {name}")
        for name, problem in sorted(problems.items()):
            print(f"PROBLEM  {name}: {problem}")

    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
