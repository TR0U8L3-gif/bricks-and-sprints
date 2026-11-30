#!/usr/bin/env python3
"""Unit tests for the portable `tools/agents/grimoire/scripts/` documentation toolkit."""

from __future__ import annotations

import contextlib
import io
import json
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPTS_DIR = Path(__file__).resolve().parent.parent / "scripts"
if str(SCRIPTS_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPTS_DIR))

import check_docs  # noqa: E402
import clean_sessions  # noqa: E402
import orient  # noqa: E402


def base_config() -> dict:
    return json.loads((Path(__file__).resolve().parent.parent / "config.json").read_text(encoding="utf-8"))


def scaffold_valid_repo(root: Path) -> None:
    (root / "docs" / "processes" / "documenting").mkdir(parents=True)
    (root / "docs" / "products").mkdir(parents=True)
    (root / "docs" / "projects" / "grimoire").mkdir(parents=True)
    (root / "docs" / "projects" / "raw").mkdir(parents=True)
    (root / "docs" / "projects" / "wiki" / "concepts").mkdir(parents=True)

    (root / "docs" / "README.md").write_text(
        "# Docs\n- [Processes](processes/README.md)\n- [Products](products/README.md)\n- [Projects](projects/README.md)\n",
        encoding="utf-8",
    )
    (root / "docs" / "processes" / "README.md").write_text(
        "# Processes\n- [Documenting](documenting/doc.md)\n",
        encoding="utf-8",
    )
    (root / "docs" / "processes" / "documenting" / "doc.md").write_text("# Doc\n", encoding="utf-8")
    (root / "docs" / "products" / "README.md").write_text("# Products\n", encoding="utf-8")
    (root / "docs" / "projects" / "README.md").write_text(
        "# Projects\n- [Grimoire](grimoire/README.md)\n- [Raw](raw/brief.md)\n- [Wiki](wiki/index.md)\n",
        encoding="utf-8",
    )
    (root / "docs" / "projects" / "grimoire" / "README.md").write_text(
        "# Grimoire\n- [Architecture](architecture.md)\n",
        encoding="utf-8",
    )
    (root / "docs" / "projects" / "grimoire" / "architecture.md").write_text(
        "# Architecture\nShort map.\n",
        encoding="utf-8",
    )
    (root / "docs" / "projects" / "raw" / "brief.md").write_text("# Raw Brief\n", encoding="utf-8")
    (root / "docs" / "projects" / "wiki" / "index.md").write_text(
        '---\nokf_version: "0.3"\ntitle: Test Wiki\ndescription: Test bundle\n---\n\n# Concepts\n\n* [Sample](concepts/sample.md) - Sample concept\n',
        encoding="utf-8",
    )
    (root / "docs" / "projects" / "wiki" / "concepts" / "sample.md").write_text(
        '---\n'
        'type: Concept\n'
        'title: Sample\n'
        'description: Sample concept for unit tests\n'
        'generated: { by: "antigravity/gemini", at: "2026-11-28T10:00:00Z" }\n'
        'verified:\n'
        '  - { by: "human:tester", at: "2026-11-28T10:05:00Z" }\n'
        'sources:\n'
        '  - id: brief\n'
        '    resource: ../../raw/brief.md\n'
        '---\n\n'
        '# Sample\n\nFact from brief.[^brief]\n\n[^brief]: Raw brief\n',
        encoding="utf-8",
    )


def _quiet(func: object, argv: list[str]) -> int:
    """Run a script entry point while suppressing its console report."""
    with contextlib.redirect_stdout(io.StringIO()):
        return func(argv)  # type: ignore[operator]


class TestDocsScripts(unittest.TestCase):
    def test_valid_bundle_passes_cleanly(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            scaffold_valid_repo(root)
            _, findings = check_docs.run_checks(root, base_config())
            self.assertEqual(findings, [])

    def test_unquoted_colon_description_is_reported(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            scaffold_valid_repo(root)
            concept = root / "docs" / "projects" / "wiki" / "concepts" / "sample.md"
            text = concept.read_text(encoding="utf-8")
            concept.write_text(
                text.replace(
                    "description: Sample concept for unit tests",
                    "description: Sample: broken",
                ),
                encoding="utf-8",
            )
            _, findings = check_docs.run_checks(root, base_config())
            self.assertTrue(any("single quotes" in finding.what for finding in findings))

    def test_unlinked_document_is_not_a_warning(self) -> None:
        """Navigation is folder-based: docs do not need a link from docs/README.md."""
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            scaffold_valid_repo(root)
            extra = root / "docs" / "processes" / "git" / "detached.md"
            extra.parent.mkdir(parents=True)
            extra.write_text("# Detached\n", encoding="utf-8")
            _, findings = check_docs.run_checks(root, base_config())
            self.assertFalse(any("reachable" in finding.what for finding in findings))

    def test_strict_mode_fails_on_warnings(self) -> None:
        with tempfile.TemporaryDirectory() as tmp, contextlib.redirect_stdout(io.StringIO()):
            root = Path(tmp)
            scaffold_valid_repo(root)
            concept = root / "docs" / "projects" / "wiki" / "concepts" / "sample.md"
            text = concept.read_text(encoding="utf-8")
            concept.write_text(
                text.replace('at: "2026-11-28T10:05:00Z"', 'at: "2026-11-28T09:00:00Z"'),
                encoding="utf-8",
            )
            self.assertEqual(check_docs.main(["--root", str(root)]), 0)
            self.assertEqual(check_docs.main(["--root", str(root), "--strict"]), 1)

    def test_config_error_is_reported_not_raised(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            scaffold_valid_repo(root)
            stderr = io.StringIO()
            with contextlib.redirect_stderr(stderr):
                rc = check_docs.main(["--root", str(root), "--config", str(root / "missing.json")])
            self.assertEqual(rc, 2)
            self.assertIn("config not found", stderr.getvalue())

    def test_json_report_schema(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            scaffold_valid_repo(root)
            output = io.StringIO()
            with contextlib.redirect_stdout(output):
                rc = check_docs.main(["--root", str(root), "--json"])
            self.assertEqual(rc, 0)
            self.assertEqual(list(json.loads(output.getvalue())), ["documents_checked", "errors", "warnings"])

    def test_only_session_dir_is_treated_as_scratch(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            scaffold_valid_repo(root)
            concept = root / "docs" / "projects" / "wiki" / "concepts" / "sample.md"
            text = concept.read_text(encoding="utf-8")
            concept.write_text(text.replace("../../raw/brief.md", "../../.legacy/notes.md"), encoding="utf-8")
            _, findings = check_docs.run_checks(root, base_config())
            messages = [finding.what for finding in findings]
            self.assertFalse(any("untracked scratch" in message for message in messages))
            self.assertTrue(any("does not resolve" in message for message in messages))

    def test_catches_wikilinks_broken_links_and_session_sources(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            scaffold_valid_repo(root)
            concept = root / "docs" / "projects" / "wiki" / "concepts" / "sample.md"
            concept.write_text(
                '---\n'
                'type: Concept\n'
                'title: Broken\n'
                'description: Broken sample\n'
                'generated: { by: "antigravity/gemini", at: "2026-11-28T12:00:00Z" }\n'
                'verified: { by: "human:tester", at: "2026-11-28T10:00:00Z" }\n'
                'sources:\n'
                '  - id: scratch\n'
                '    resource: ../../../../../.session/tmp/notes.md\n'
                '---\n\n'
                'See [[SomePage]] and [missing](missing.md).\n',
                encoding="utf-8",
            )
            _, findings = check_docs.run_checks(root, base_config())
            messages = [f.what for f in findings]
            levels = {f.what: f.level for f in findings}
            self.assertTrue(any("wikilink" in m for m in messages))
            self.assertTrue(any("broken link target" in m for m in messages))
            self.assertTrue(any("untracked scratch" in m for m in messages))
            stale_msgs = [m for m in messages if "older than generated.at" in m]
            self.assertTrue(stale_msgs)
            self.assertEqual(levels[stale_msgs[0]], "warning")

    def test_clean_sessions_respects_status_and_dry_run(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            cfg_path = root / "config.json"
            cfg_path.write_text(json.dumps(base_config()), encoding="utf-8")

            s_active = root / ".session" / "feat-a"
            s_curated = root / ".session" / "feat-b"
            s_untagged = root / ".session" / "feat-c"
            for d in (s_active, s_curated, s_untagged):
                d.mkdir(parents=True)

            (s_active / "brief.md").write_text("---\nsession_status: active\n---\n", encoding="utf-8")
            (s_curated / "brief.md").write_text("---\nsession_status: curated\n---\n", encoding="utf-8")
            (s_untagged / "notes.md").write_text("# Scratch\n", encoding="utf-8")

            rc_dry = _quiet(clean_sessions.main, ["--config", str(cfg_path), "--root", str(root), "--dry-run"])
            self.assertEqual(rc_dry, 0)
            self.assertTrue(s_curated.exists())

            rc_apply = _quiet(clean_sessions.main, ["--config", str(cfg_path), "--root", str(root), "--apply"])
            self.assertEqual(rc_apply, 0)
            self.assertTrue(s_active.exists())
            self.assertTrue(s_untagged.exists())
            self.assertFalse(s_curated.exists())

    def test_orient_runs_without_error(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            scaffold_valid_repo(root)
            cfg_path = root / "config.json"
            cfg_path.write_text(json.dumps(base_config()), encoding="utf-8")
            rc = _quiet(orient.main, ["--config", str(cfg_path), "--root", str(root)])
            self.assertEqual(rc, 0)


if __name__ == "__main__":
    unittest.main()
