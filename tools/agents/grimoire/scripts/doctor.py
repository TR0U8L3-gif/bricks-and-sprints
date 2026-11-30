#!/usr/bin/env python3
"""Health check for the Grimoire agent package.

Validates the project configuration, directory layout, skill metadata, client
symlinks, and Markdown links inside the package. Optionally runs the unit tests.

Usage:
    python3 tools/agents/grimoire/scripts/doctor.py [--root PATH] [--config PATH]
                                                    [--json] [--tests]
"""

from __future__ import annotations

import argparse
import subprocess
import sys
from pathlib import Path
from typing import Any

SCRIPT_DIR = Path(__file__).resolve().parent
if str(SCRIPT_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPT_DIR))

from _common import (  # noqa: E402
    ConfigError,
    Finding,
    default_config_path,
    iter_skills,
    load_config,
    parse_frontmatter,
    relative_links_of,
    report,
    skill_entry_problem,
    yaml_frontmatter_problems,
)

PACKAGE_DIR = SCRIPT_DIR.parent
SKILLS_DIR = PACKAGE_DIR / "skills"

SUPPORTED_OKF = {"0.3"}
REQUIRED_TOP_LEVEL = ("docs_root", "areas", "session_dir", "project", "okf")
KNOWN_TOP_LEVEL = {"docs_root", "areas", "root_files", "session_dir", "project", "okf", "rules"}


def _is_nonempty_str(value: Any) -> bool:
    return isinstance(value, str) and bool(value.strip())


def _require_str(mapping: dict[str, Any], key: str, findings: list[Finding], label: str | None = None) -> None:
    if not _is_nonempty_str(mapping.get(key)):
        findings.append(Finding("error", "config", f"`{label or key}` must be a non-empty string"))


def _require_str_list(mapping: dict[str, Any], key: str, findings: list[Finding], label: str | None = None) -> None:
    value = mapping.get(key)
    if not isinstance(value, list) or not value or not all(_is_nonempty_str(item) for item in value):
        findings.append(Finding("error", "config", f"`{label or key}` must be a non-empty list of strings"))


def _check_dir(path: Path, label: str, findings: list[Finding], level: str) -> None:
    if not path.exists():
        findings.append(Finding(level, "config", f"missing path for {label}: {path}"))


def check_python() -> list[Finding]:
    """Require the interpreter version declared in the package README."""
    if sys.version_info < (3, 9):
        version = ".".join(str(part) for part in sys.version_info[:3])
        return [Finding("error", "python", f"Python 3.9+ required, found {version}")]
    return []


def validate_config(cfg: Any, root: Path) -> list[Finding]:
    """Validate `config.json` shape, types, known keys, and referenced paths."""
    findings: list[Finding] = []
    if not isinstance(cfg, dict):
        return [Finding("error", "config", "top-level value must be a JSON object")]

    for key in REQUIRED_TOP_LEVEL:
        if key not in cfg:
            findings.append(Finding("error", "config", f"missing required key `{key}`"))
    for key in sorted(set(cfg) - KNOWN_TOP_LEVEL):
        findings.append(Finding("warning", "config", f"unknown top-level key `{key}`"))

    _require_str(cfg, "docs_root", findings)
    docs_root = cfg.get("docs_root") if _is_nonempty_str(cfg.get("docs_root")) else None
    _require_str_list(cfg, "areas", findings)
    _require_str(cfg, "session_dir", findings)

    project = cfg.get("project")
    if not isinstance(project, dict):
        findings.append(Finding("error", "config", "`project` must be an object"))
        project = {}
    for key in ("human_dir", "raw_dir", "wiki_dir"):
        _require_str(project, key, findings, label=f"project.{key}")

    okf = cfg.get("okf")
    if not isinstance(okf, dict):
        findings.append(Finding("error", "config", "`okf` must be an object"))
        okf = {}
    version = okf.get("version")
    if not _is_nonempty_str(version):
        findings.append(Finding("error", "config", "`okf.version` must be a non-empty string"))
    elif version not in SUPPORTED_OKF:
        supported = ", ".join(sorted(SUPPORTED_OKF))
        findings.append(
            Finding("error", "config", f"unsupported `okf.version` {version!r} (supported: {supported})")
        )
    for key in ("wiki_types", "required_wiki_fields", "allowed_statuses"):
        _require_str_list(okf, key, findings, label=f"okf.{key}")

    if docs_root:
        _check_dir(root / docs_root, f"docs_root ({docs_root})", findings, "error")
    for key in ("human_dir", "raw_dir", "wiki_dir"):
        value = project.get(key)
        if _is_nonempty_str(value):
            _check_dir(root / value, f"project.{key} ({value})", findings, "error")
    # `session_dir` is gitignored scratch: absent on a fresh clone is expected, not a problem.
    map_files = project.get("map_files")
    if isinstance(map_files, list):
        for index, map_file in enumerate(map_files):
            if _is_nonempty_str(map_file):
                _check_dir(root / map_file, f"project.map_files[{index}] ({map_file})", findings, "warning")

    return findings


def _instruction_body(text: str) -> str:
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        return ""
    for index, line in enumerate(lines[1:], start=1):
        if line.strip() == "---":
            return "\n".join(lines[index + 1 :]).strip()
    return ""


def validate_skills(skills_dir: Path = SKILLS_DIR) -> list[Finding]:
    """Validate skill folders, frontmatter, names, and non-empty instructions."""
    findings: list[Finding] = []
    if not skills_dir.is_dir():
        return [Finding("error", "skills", f"missing skills directory: {skills_dir}")]
    skills = iter_skills(skills_dir)
    if not skills:
        return [Finding("error", "skills", "no SKILL.md files found")]

    seen: dict[str, str] = {}
    for skill in skills:
        skill_file = skill / "SKILL.md"
        where = f"skills/{skill.name}/SKILL.md"
        parsed = parse_frontmatter(skill_file)
        if parsed is None:
            findings.append(Finding("error", where, "missing YAML frontmatter"))
            continue
        fields, raw_fm = parsed
        for line_number, key, problem in yaml_frontmatter_problems(raw_fm):
            findings.append(
                Finding("error", where, f"`{key}` {problem} (frontmatter line {line_number})")
            )
        name = fields.get("name", "").strip()
        description = fields.get("description", "").strip()
        if not name:
            findings.append(Finding("error", where, "missing `name` in frontmatter"))
        elif name != skill.name:
            findings.append(Finding("error", where, f"`name` is {name!r} but folder is {skill.name!r}"))
        if name:
            if name in seen:
                findings.append(Finding("error", where, f"duplicate skill name {name!r} (also in {seen[name]})"))
            else:
                seen[name] = where
        if not description:
            findings.append(Finding("error", where, "missing `description` in frontmatter"))
        elif not 20 <= len(description) <= 400:
            findings.append(
                Finding("warning", where, f"`description` length {len(description)} is outside 20-400 characters")
            )
        if not _instruction_body(skill_file.read_text(encoding="utf-8")):
            findings.append(Finding("error", where, "missing instruction body after frontmatter"))

    return findings


def validate_symlinks(
    root: Path,
    target: Path | None = None,
    skills_dir: Path = SKILLS_DIR,
) -> list[Finding]:
    """Verify that every skill is installed in the client's skills directory."""
    findings: list[Finding] = []
    skills = iter_skills(skills_dir)
    if not skills:
        return [Finding("error", "skills", "no skills to install")]
    target = target or root / ".agents" / "skills"
    try:
        label = str(target.relative_to(root))
    except ValueError:
        label = str(target)
    if not target.is_dir():
        return [Finding("error", label, "skills directory not installed; run install_skills.py")]

    expected = {skill.name: skill.resolve() for skill in skills}
    for name, source in expected.items():
        link = target / name
        where = f"{label}/{name}"
        problem = skill_entry_problem(source, link)
        if problem is None:
            continue
        code, detail = problem
        if code == "missing":
            findings.append(Finding("error", where, "missing skill entry; run install_skills.py"))
        elif code == "broken":
            findings.append(Finding("error", where, "broken symlink"))
        elif code == "wrong_target":
            findings.append(Finding("error", where, f"points to {detail}, expected {source}"))
        elif code == "no_skill_md":
            findings.append(Finding("error", where, "copied skill is missing SKILL.md"))
        else:
            findings.append(Finding("error", where, "unexpected file type"))

    for extra in sorted(path for path in target.iterdir() if path.name not in expected):
        if extra.name.startswith("grimoire-"):
            findings.append(
                Finding("warning", f"{label}/{extra.name}", "stale grimoire entry; run install_skills.py --prune")
            )

    return findings


def validate_package_links(root: Path, package_dir: Path = PACKAGE_DIR) -> list[Finding]:
    """Check relative Markdown links inside the agent package."""
    findings: list[Finding] = []
    for document in sorted(package_dir.rglob("*.md")):
        if "__pycache__" in document.parts:
            continue
        try:
            where = str(document.relative_to(root))
        except ValueError:
            where = str(document)
        for line, target in relative_links_of(document):
            cleaned = target.split("#", 1)[0]
            if not cleaned:
                continue
            if not (document.parent / cleaned).exists():
                findings.append(Finding("error", f"{where}:{line}", f"broken link -> {target}"))
    return findings


def run_tests(package_dir: Path = PACKAGE_DIR) -> list[Finding]:
    """Run the package unit test suite."""
    tests_dir = package_dir / "tests"
    if not tests_dir.is_dir():
        return [Finding("error", "tests", "missing tests directory")]
    completed = subprocess.run(
        [sys.executable, "-m", "unittest", "discover", "-s", str(tests_dir)],
        capture_output=True,
        text=True,
        check=False,
    )
    if completed.returncode != 0:
        output = (completed.stderr or completed.stdout).strip().splitlines()
        tail = "\n".join(output[-5:]) if output else "no output"
        return [Finding("error", "tests", f"unit tests failed:\n{tail}")]
    return []


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Validate the Grimoire agent package and its wiring.")
    parser.add_argument("--root", type=Path, default=None, help="Repository root (defaults to cwd)")
    parser.add_argument("--config", type=Path, default=None, help="Path to config.json")
    parser.add_argument("--skills-target", type=Path, default=None, help="Skills install directory")
    parser.add_argument("--json", action="store_true", help="Emit JSON output")
    parser.add_argument("--tests", action="store_true", help="Also run the unit test suite")
    args = parser.parse_args(argv)

    root = (args.root or Path.cwd()).resolve()
    config_path = args.config.resolve() if args.config else default_config_path()

    findings = check_python()
    try:
        config = load_config(config_path)
    except ConfigError as exc:
        findings.append(Finding("error", "config", str(exc)))
    else:
        findings.extend(validate_config(config, root))

    findings.extend(validate_skills())
    target = args.skills_target.resolve() if args.skills_target else None
    findings.extend(validate_symlinks(root, target))
    findings.extend(validate_package_links(root))
    if args.tests:
        findings.extend(run_tests())

    return report(
        findings,
        json_mode=args.json,
        summary=lambda errors, warnings: f"Doctor: {len(errors)} errors, {len(warnings)} warnings",
    )


if __name__ == "__main__":
    sys.exit(main())
