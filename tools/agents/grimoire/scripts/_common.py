#!/usr/bin/env python3
"""Shared stdlib-only helpers for the portable Grimoire documentation agent."""

from __future__ import annotations

import json
import re
import subprocess
from collections.abc import Callable
from dataclasses import asdict, dataclass
from datetime import date, datetime, timezone
from pathlib import Path
from typing import Any

CODE_SPAN = re.compile(r"`[^`]*`")
WIKILINK = re.compile(r"\[\[[^\]]+\]\]")
MD_LINK = re.compile(r"\[[^\]]+\]\(([^)\s]+)\)")
GIT_REF = re.compile(
    r"git:(?P<repo>[^@\s\"']*)@(?P<sha>[0-9a-f]{7,40})(?::(?P<path>[^\s\"']+))?"
)


class ConfigError(RuntimeError):
    """Raised when `config.json` is missing or not valid JSON."""


@dataclass(frozen=True)
class Finding:
    """One diagnostic result emitted by the checkers."""

    level: str
    where: str
    what: str


def split_findings(findings: list[Finding]) -> tuple[list[Finding], list[Finding]]:
    """Split findings into `(errors, warnings)` preserving their original order."""
    return (
        [finding for finding in findings if finding.level == "error"],
        [finding for finding in findings if finding.level == "warning"],
    )


def report(
    findings: list[Finding],
    *,
    json_mode: bool = False,
    json_extra: dict[str, Any] | None = None,
    summary: Callable[[list[Finding], list[Finding]], str] | None = None,
    strict: bool = False,
) -> int:
    """Print findings in the standard format and return the process exit code."""
    errors, warnings = split_findings(findings)
    if json_mode:
        payload = {
            **(json_extra or {}),
            "errors": [asdict(finding) for finding in errors],
            "warnings": [asdict(finding) for finding in warnings],
        }
        print(json.dumps(payload, indent=2))
    else:
        for group, label in ((errors, "ERRORS"), (warnings, "WARNINGS")):
            if not group:
                continue
            print(f"\n{label} ({len(group)})")
            for finding in group:
                print(f"  {finding.where}\n      {finding.what}")
        if summary is not None:
            print(f"\n{summary(errors, warnings)}")
    return 1 if errors or (strict and warnings) else 0


def default_config_path() -> Path:
    """Return the default `config.json` path relative to this script.

    Scripts live at tools/agents/grimoire/scripts/, so config.json is two levels up:
    scripts/ -> grimoire/ -> config.json
    """
    return Path(__file__).resolve().parent.parent / "config.json"


def load_config(config_path: Path | None = None) -> dict[str, Any]:
    """Load `config.json`, raising `ConfigError` with a one-line reason on failure."""
    target = config_path or default_config_path()
    try:
        text = target.read_text(encoding="utf-8")
    except OSError:
        raise ConfigError(f"config not found: {target}") from None
    try:
        return json.loads(text)
    except json.JSONDecodeError as exc:
        raise ConfigError(f"invalid JSON: {exc}") from None


def strip_code_spans(line: str) -> str:
    """Replace inline code spans with equal-length filler so links inside code are skipped."""
    return CODE_SPAN.sub(lambda m: "x" * len(m.group(0)), line)


def iter_non_code_lines(document: Path) -> list[tuple[int, str]]:
    """Return `(line_number, masked_line)` pairs outside fenced code blocks."""
    result: list[tuple[int, str]] = []
    fenced = False
    for number, line in enumerate(
        document.read_text(encoding="utf-8", errors="ignore").splitlines(), start=1
    ):
        if line.lstrip().startswith(("```", "~~~")):
            fenced = not fenced
            continue
        if fenced:
            continue
        result.append((number, strip_code_spans(line)))
    return result


def parse_frontmatter(document: Path) -> tuple[dict[str, str], str] | None:
    """Parse top-level YAML frontmatter scalars plus the raw frontmatter text.

    Uses zero external dependencies; nested blocks (e.g. `sources`, `verified`)
    are inspected via the returned raw frontmatter string.
    """
    lines = document.read_text(encoding="utf-8", errors="ignore").splitlines()
    if not lines or lines[0].strip() != "---":
        return None

    fields: dict[str, str] = {}
    raw: list[str] = []
    for line in lines[1:]:
        if line.strip() == "---":
            return fields, "\n".join(raw)
        raw.append(line)
        if ":" in line and not line.startswith((" ", "\t", "-")):
            key, _, value = line.partition(":")
            fields[key.strip()] = unquote(value.strip())
    return None


def unquote(value: str) -> str:
    """Strip matching surrounding single or double quotes from a YAML scalar."""
    if len(value) >= 2 and value[0] == value[-1] and value[0] in ('"', "'"):
        return value[1:-1]
    return value


# Characters that cannot start a valid YAML node in any form. Flow collections
# (`[`, `{`), anchors (`&`), aliases (`*`), and tags (`!`) are deliberately
# absent: those open valid YAML constructs and would be false positives.
INVALID_PLAIN_SCALAR_STARTS = "#,%@`]}"


def yaml_scalar_problem(value: str) -> str | None:
    """Explain why a bare YAML scalar would break a strict parser, or return `None`.

    `value` is the text after `key:` with surrounding whitespace removed. Quoted
    scalars, block scalars, flow collections, and empty values are accepted as
    written. This is a targeted guard for the mistakes that make the whole
    frontmatter block invalid, not a YAML grammar implementation.
    """
    if not value or value[0] in ('"', "'") or value[0] in ("|", ">", "{", "["):
        return None
    if "\t" in value:
        return "unquoted YAML scalar contains a tab"
    for marker in (": ", " #"):
        if marker in value:
            return f'unquoted YAML scalar contains "{marker}"; wrap the value in single quotes'
    if value.endswith(":"):
        return 'unquoted YAML scalar ends with ":"; wrap the value in single quotes'
    if value[0] in INVALID_PLAIN_SCALAR_STARTS:
        return f'unquoted YAML scalar starts with the indicator "{value[0]}"; wrap the value in quotes'
    return None


def yaml_frontmatter_problems(raw: str) -> list[tuple[int, str, str]]:
    """Return `(line, key, problem)` for top-level scalars a strict parser rejects.

    `raw` is the frontmatter body returned by `parse_frontmatter`. `line` is the
    1-based line number in the source document, so the report points at the
    offending line without re-reading the file.
    """
    problems: list[tuple[int, str, str]] = []
    for offset, line in enumerate(raw.splitlines(), start=1):
        if not line or line.startswith((" ", "\t", "-", "#")) or ":" not in line:
            continue
        key, _, value = line.partition(":")
        key = key.strip()
        if not key:
            continue
        problem = yaml_scalar_problem(value.strip())
        if problem is not None:
            problems.append((offset + 1, key, problem))
    return problems


def parse_moment(value: str, require_offset_for_datetime: bool = False) -> datetime | date | None:
    """Parse an RFC 3339 date-time or `YYYY-MM-DD` date, returning `None` if invalid."""
    cleaned = unquote(value.strip())
    if not cleaned:
        return None
    try:
        if "T" not in cleaned and "t" not in cleaned:
            return date.fromisoformat(cleaned)
        if require_offset_for_datetime:
            has_offset = cleaned.endswith(("Z", "z")) or bool(
                re.search(r"[+-]\d{2}:\d{2}$", cleaned)
            )
            if not has_offset:
                return None
        parsed = datetime.fromisoformat(cleaned.replace("Z", "+00:00").replace("z", "+00:00"))
    except ValueError:
        return None
    return parsed if parsed.tzinfo else parsed.replace(tzinfo=timezone.utc)


def to_utc_datetime(moment: datetime | date) -> datetime:
    """Convert a date or datetime to an aware UTC datetime (dates map to 00:00:00Z)."""
    if isinstance(moment, datetime):
        return moment.astimezone(timezone.utc)
    return datetime(moment.year, moment.month, moment.day, tzinfo=timezone.utc)


def extract_at_timestamps(block: str) -> list[str]:
    """Extract `at:` timestamp values from inline mappings or YAML list items."""
    matches = re.findall(r"""\bat:\s*(?:"([^"]+)"|'([^']+)'|([^\s,}\]]+))""", block)
    return [next(group for group in groups if group) for groups in matches]


def extract_section(raw_frontmatter: str, key: str) -> str:
    """Extract a top-level YAML key's lines (including indented/list continuation lines)."""
    lines = raw_frontmatter.splitlines()
    captured: list[str] = []
    collecting = False
    prefix = f"{key}:"
    for line in lines:
        if not collecting:
            if line.startswith(prefix):
                collecting = True
                captured.append(line)
        else:
            if line and not line.startswith((" ", "\t", "-")):
                break
            captured.append(line)
    return "\n".join(captured)


def git(*args: str, cwd: Path | None = None) -> str | None:
    """Run a git command, failing open with `None` if git is unavailable."""
    try:
        done = subprocess.run(
            ["git", *args],
            cwd=str(cwd) if cwd else None,
            capture_output=True,
            text=True,
            timeout=10,
            check=False,
        )
    except Exception:
        return None
    return done.stdout if done.returncode == 0 else None


def ignored_paths(paths: list[Path], cwd: Path | None = None) -> set[Path]:
    """Return the subset of `paths` ignored by git (fails open to empty set)."""
    if not paths:
        return set()
    try:
        done = subprocess.run(
            ["git", "check-ignore", "--stdin"],
            cwd=str(cwd) if cwd else None,
            input="\n".join(str(p) for p in paths),
            capture_output=True,
            text=True,
            timeout=10,
            check=False,
        )
    except Exception:
        return set()
    return {Path(line) for line in done.stdout.splitlines() if line}


def scan_document(document: Path) -> tuple[list[tuple[int, str]], list[tuple[int, str]]]:
    """Return `(links, wikilinks)` for one document in a single read."""
    links: list[tuple[int, str]] = []
    wikilinks: list[tuple[int, str]] = []
    for number, masked in iter_non_code_lines(document):
        for match in MD_LINK.finditer(masked):
            target = match.group(1)
            if target.startswith(("http://", "https://", "mailto:", "#")):
                continue
            links.append((number, target))
        for match in WIKILINK.finditer(masked):
            wikilinks.append((number, match.group(0)))
    return links, wikilinks


def relative_links_of(document: Path) -> list[tuple[int, str]]:
    """Return `(line_number, target)` for local Markdown links outside code."""
    return scan_document(document)[0]


def iter_skills(skills_dir: Path | None = None) -> list[Path]:
    """Return skill directories that contain a `SKILL.md` (defaults to this package)."""
    target = skills_dir or (Path(__file__).resolve().parent.parent / "skills")
    if not target.is_dir():
        return []
    return sorted(path for path in target.iterdir() if path.is_dir() and (path / "SKILL.md").is_file())


def skill_entry_problem(source: Path, destination: Path) -> tuple[str, str] | None:
    """Return `(code, detail)` for a broken skill entry, or `None` when it is valid.

    Codes: `missing`, `broken`, `wrong_target`, `no_skill_md`, `bad_type`.
    """
    if not destination.exists() and not destination.is_symlink():
        return ("missing", "")
    if destination.is_symlink():
        try:
            resolved = destination.resolve()
        except OSError:
            return ("broken", "")
        if resolved != source.resolve():
            return ("wrong_target", str(resolved))
        return None
    if destination.is_dir():
        if not (destination / "SKILL.md").is_file():
            return ("no_skill_md", "")
        return None
    return ("bad_type", "")


def session_status(folder: Path) -> tuple[str, str]:
    """Return `(session_status, updated_at)` from the first tagged Markdown file."""
    preferred = [folder / "brief.md", folder / "README.md"]
    ordered = [path for path in preferred if path.is_file()]
    ordered.extend(path for path in sorted(folder.glob("*.md")) if path not in ordered)
    for document in ordered:
        parsed = parse_frontmatter(document)
        if parsed and "session_status" in parsed[0]:
            fields = parsed[0]
            return fields["session_status"].strip().lower(), fields.get("updated_at", "-")
    return "untagged", "-"
