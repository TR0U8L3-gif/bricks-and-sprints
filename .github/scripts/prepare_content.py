#!/usr/bin/env python3
"""Stage the project's documentation for the Quartz build.

Quartz derives a page title from the file name when the frontmatter has no
title. This script copies `docs` into a staging directory and:

- adds a `title` frontmatter entry taken from the first H1 when missing,
- adds the " (summary)" suffix to summary pages,
- adds a `modified` frontmatter date from git when the file is tracked,
- renames every README.md to index.md,
- rewrites links to renamed README files,
- unwraps relative Markdown links that point outside the published tree,
- adds an index page to folders that have no page, with a Title Case title.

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
    r"(\s+(?:\"[^\"]*\"|'[^']*'|\([^)]*\)))?\s*\)"
)
SMALL_WORDS = {
    "a",
    "an",
    "and",
    "as",
    "at",
    "by",
    "for",
    "in",
    "of",
    "on",
    "or",
    "the",
    "to",
    "with",
}


def first_h1(text: str) -> str:
    for line in text.splitlines():
        match = H1_RE.match(line)
        if match:
            return match.group(1)
    return ""


def page_title(path: Path, text: str) -> str:
    title = first_h1(text)
    if title:
        return title.replace("`", "").strip()
    return path.stem.replace("-", " ").replace("_", " ").strip().title()


def folder_title(name: str) -> str:
    words = [word for word in re.split(r"[-_\s]+", name) if word]
    if not words:
        return name
    result = []
    for index, word in enumerate(words):
        if 0 < index < len(words) - 1 and word.lower() in SMALL_WORDS:
            result.append(word.lower())
        else:
            result.append(f"{word[:1].upper()}{word[1:]}")
    return " ".join(result)


def with_title(text: str, title: str, modified: str | None = None) -> str:
    quoted = json.dumps(title, ensure_ascii=False)
    quoted_modified = json.dumps(modified, ensure_ascii=False) if modified else ""
    match = FRONTMATTER_RE.match(text)
    if match:
        frontmatter = match.group(1)
        additions = []
        if not TITLE_LINE_RE.search(frontmatter):
            additions.append(f"title: {quoted}")
        if quoted_modified and not MODIFIED_LINE_RE.search(frontmatter):
            additions.append(f"modified: {quoted_modified}")
        if additions:
            prefix = "\n".join(additions)
            frontmatter = f"{prefix}\n{frontmatter}"
        return f"---\n{frontmatter}\n---\n{text[match.end():]}"
    modified_line = f"modified: {quoted_modified}\n" if quoted_modified else ""
    return f"---\ntitle: {quoted}\n{modified_line}---\n\n{text}"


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


def folder_modified(source_root: Path, source_dir: Path) -> str | None:
    """Return the newest git commit date among the files in a folder."""
    dates = []
    for path in source_dir.rglob("*.md"):
        if any(part.startswith(".") for part in path.relative_to(source_root).parts):
            continue
        value = git_modified(source_root, path)
        if value:
            dates.append(value)
    return max(dates) if dates else None


def rewrite_links(text: str, source_file: Path, source_root: Path) -> tuple[str, int, int]:
    rewritten = 0
    unwrapped = 0

    def replace(match: re.Match[str]) -> str:
        nonlocal rewritten, unwrapped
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
        path_part, hash_sep, anchor = target.partition("#")
        path_part, query_sep, query = path_part.partition("?")
        decoded = urllib.parse.unquote(path_part)
        if not decoded:
            return match.group(0)
        candidate = (source_file.parent / decoded).resolve()
        if not (candidate == source_root or source_root in candidate.parents):
            unwrapped += 1
            return match.group(1)
        if candidate.name == "README.md" and candidate.exists():
            directory, slash, _ = path_part.rpartition("/")
            path_part = f"{directory}{slash}index.md"
            rewritten += 1
            title_part = match.group(3) or ""
            target_part = f"{path_part}{query_sep}{query}{hash_sep}{anchor}"
            return f"[{match.group(1)}]({target_part}{title_part})"
        return match.group(0)

    return LINK_RE.sub(replace, text), rewritten, unwrapped


def remove_destination(destination: Path) -> None:
    if destination.is_symlink() or destination.is_file():
        destination.unlink()
    elif destination.is_dir():
        shutil.rmtree(destination)


def stage(source: Path, destination: Path) -> tuple[int, int, int, int, int, int]:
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

    directories = [source, *[path for path in source.rglob("*") if path.is_dir()]]
    for directory in directories:
        relative = directory.relative_to(source)
        if any(part.startswith(".") for part in relative.parts):
            continue
        if (directory / "README.md").exists() and (directory / "index.md").exists():
            raise SystemExit(f"error: both README.md and index.md exist in {directory}")

    remove_destination(destination)
    destination.mkdir(parents=True)

    markdown = 0
    other = 0
    renamed = 0
    generated = 0
    rewritten = 0
    unwrapped = 0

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
        text, rewrites, unwraps = rewrite_links(text, path, source)
        text = with_title(text, title, git_modified(source, path))
        if path.name == "README.md":
            target = target.with_name("index.md")
            renamed += 1
        target.write_text(text, encoding="utf-8")
        markdown += 1
        rewritten += rewrites
        unwrapped += unwraps

    for directory in sorted(path for path in destination.rglob("*") if path.is_dir()):
        relative = directory.relative_to(destination)
        if any(part.startswith(".") for part in relative.parts):
            continue
        entries = [entry for entry in directory.iterdir() if not entry.name.startswith(".")]
        if not entries:
            continue
        if (directory / "index.md").exists():
            continue
        if (directory / f"{directory.name}.md").exists():
            continue
        title = folder_title(directory.name)
        source_dir = source / relative
        modified = folder_modified(source, source_dir) if source_dir.is_dir() else None
        page = with_title(f"# {title}\n", title, modified)
        (directory / "index.md").write_text(page, encoding="utf-8")
        generated += 1

    return markdown, other, renamed, generated, rewritten, unwrapped


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path, help="directory with the Quartz content")
    parser.add_argument("destination", type=Path, help="staging directory to create")
    args = parser.parse_args()

    try:
        markdown, other, renamed, generated, rewritten, unwrapped = stage(
            args.source, args.destination
        )
    except OSError as error:
        print(f"error: {error}", file=sys.stderr)
        return 1

    print(
        f"Staged {markdown} Markdown file(s) and {other} other file(s) "
        f"into {args.destination}"
    )
    if renamed:
        print(f"Renamed {renamed} README.md file(s) to index.md")
    if generated:
        print(f"Generated {generated} folder index page(s)")
    if rewritten:
        print(f"Rewrote {rewritten} link(s) to renamed README files")
    if unwrapped:
        print(f"Unwrapped {unwrapped} relative link(s) pointing outside the source")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
