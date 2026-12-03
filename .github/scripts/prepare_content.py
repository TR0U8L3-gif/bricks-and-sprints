#!/usr/bin/env python3
"""Stage the project's process documents for the Quartz build.

Quartz derives a page title from the file name when the frontmatter has no
title. The documents use one `summary.md` per topic, so every summary would be
labelled "summary" in the graph, the explorer and search. This script copies
`docs/processes` into a staging directory and:

- adds a `title` frontmatter entry taken from the first H1,
- adds the " (summary)" suffix to summary pages,
- adds a `modified` frontmatter date from git when the file is tracked,
- renames the root `README.md` to `index.md`,
- unwraps relative Markdown links that point outside the published tree.

The source documents are never modified. Only the Python standard library is
used so the script runs on a stock GitHub Actions runner.
"""

from __future__ import annotations

import argparse
import json
import re
import shutil
import subprocess
import sys
import urllib.parse
from pathlib import Path

H1_RE = re.compile(r"^#\s+(.+?)\s*$")
FRONTMATTER_RE = re.compile(r"\A---[ \t]*\r?\n(.*?)\r?\n---[ \t]*\r?\n", re.S)
TITLE_LINE_RE = re.compile(r"^title\s*:.*$", re.M)
MODIFIED_LINE_RE = re.compile(r"^modified\s*:.*$", re.M)
SCHEME_RE = re.compile(r"^[a-zA-Z][a-zA-Z0-9+.-]*:")
# A Markdown inline link, excluding images. The destination may be wrapped in
# angle brackets and may carry an optional title.
LINK_RE = re.compile(
    r"(?<!!)\[([^\]]*)\]\(\s*(<[^>\n]*>|[^)\s]+)"
    r"(?:\s+(?:\"[^\"]*\"|'[^']*'|\([^)]*\)))?\s*\)"
)


def first_h1(text: str) -> str:
    for line in text.splitlines():
        match = H1_RE.match(line)
        if match:
            return match.group(1)
    return ""


def page_title(path: Path, text: str) -> str:
    title = first_h1(text)
    if title:
        return title
    return path.stem.replace("-", " ").replace("_", " ").strip().title()


def with_title(text: str, title: str, modified: str | None = None) -> str:
    quoted = json.dumps(title, ensure_ascii=False)
    modified_line = (
        f"modified: {json.dumps(modified, ensure_ascii=False)}\n" if modified else ""
    )
    match = FRONTMATTER_RE.match(text)
    if not match:
        return f"---\ntitle: {quoted}\n{modified_line}---\n\n{text}"
    frontmatter = match.group(1)
    if TITLE_LINE_RE.search(frontmatter):
        frontmatter = TITLE_LINE_RE.sub(lambda _: f"title: {quoted}", frontmatter)
    else:
        frontmatter = f"title: {quoted}\n{frontmatter}"
    if modified_line and not MODIFIED_LINE_RE.search(frontmatter):
        frontmatter = f"{modified_line}{frontmatter}"
    return f"---\n{frontmatter}\n---\n{text[match.end():]}"


def git_modified(source_root: Path, source_file: Path) -> str | None:
    """Return the last git commit date of a tracked file, if available."""
    try:
        relative = source_file.relative_to(source_root)
        result = subprocess.run(
            [
                "git",
                "-C",
                str(source_root),
                "log",
                "-1",
                "--format=%cI",
                "--",
                str(relative),
            ],
            check=False,
            capture_output=True,
            text=True,
        )
    except (OSError, ValueError):
        return None
    if result.returncode != 0:
        return None
    value = result.stdout.strip()
    return value or None


def unwrap_escaping_links(text: str, source_file: Path, source_root: Path) -> tuple[str, int]:
    unwrapped = 0

    def replace(match: re.Match[str]) -> str:
        nonlocal unwrapped
        target = match.group(2)
        if target.startswith("<") and target.endswith(">"):
            target = target[1:-1]
        if (
            not target
            or target.startswith("#")
            or target.startswith("/")
            or SCHEME_RE.match(target)
        ):
            return match.group(0)
        path_part = urllib.parse.unquote(target.split("#", 1)[0].split("?", 1)[0])
        if not path_part:
            return match.group(0)
        candidate = (source_file.parent / path_part).resolve()
        if candidate == source_root or source_root in candidate.parents:
            return match.group(0)
        unwrapped += 1
        return match.group(1)

    return LINK_RE.sub(replace, text), unwrapped


def remove_destination(destination: Path) -> None:
    if destination.is_symlink() or destination.is_file():
        destination.unlink()
    elif destination.is_dir():
        shutil.rmtree(destination)


def stage(source: Path, destination: Path) -> tuple[int, int, int]:
    source = source.resolve()
    destination = destination.resolve()

    if not source.is_dir():
        raise SystemExit(f"error: source directory does not exist: {source}")
    if destination == source or source in destination.parents:
        raise SystemExit("error: destination must not be the source or inside it")
    if destination == Path(destination.anchor):
        raise SystemExit("error: refusing to use a filesystem root as destination")
    if (destination / ".git").exists():
        raise SystemExit("error: refusing to replace a directory that holds a git repository")

    remove_destination(destination)
    destination.mkdir(parents=True)

    markdown = 0
    other = 0
    unwrapped = 0
    root_readme = source / "README.md"
    if root_readme.exists() and (source / "index.md").exists():
        raise SystemExit("error: both README.md and index.md exist at the source root")

    for path in sorted(source.rglob("*")):
        relative = path.relative_to(source)
        if any(part.startswith(".") for part in relative.parts):
            continue
        target = destination / relative
        if path.is_dir():
            target.mkdir(parents=True, exist_ok=True)
            continue
        target.parent.mkdir(parents=True, exist_ok=True)
        if path.suffix.lower() != ".md":
            shutil.copy2(path, target)
            other += 1
            continue
        text = path.read_text(encoding="utf-8").lstrip("\ufeff")
        title = page_title(path, text)
        if path.name == "summary.md":
            title = f"{title} (summary)"
        text, count = unwrap_escaping_links(text, path, source)
        text = with_title(text, title, git_modified(source, path))
        if relative == Path("README.md"):
            target = destination / "index.md"
        target.write_text(text, encoding="utf-8")
        markdown += 1
        unwrapped += count

    return markdown, other, unwrapped


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path, help="directory with the Quartz content")
    parser.add_argument("destination", type=Path, help="staging directory to create")
    args = parser.parse_args()

    try:
        markdown, other, unwrapped = stage(args.source, args.destination)
    except OSError as error:
        print(f"error: {error}", file=sys.stderr)
        return 1

    print(
        f"Staged {markdown} Markdown file(s) and {other} other file(s) "
        f"into {args.destination}"
    )
    if unwrapped:
        print(f"Unwrapped {unwrapped} relative link(s) pointing outside the source")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
