#!/usr/bin/env python3
"""Package integrity tests for the Grimoire agent (config, skills, symlinks)."""

from __future__ import annotations

import contextlib
import io
import json
import re
import sys
import tempfile
import unittest
from pathlib import Path

PACKAGE_DIR = Path(__file__).resolve().parent.parent
REPO_ROOT = PACKAGE_DIR.parents[2]
SCRIPTS_DIR = PACKAGE_DIR / "scripts"
if str(SCRIPTS_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPTS_DIR))

import _common  # noqa: E402
import doctor  # noqa: E402
import install_skills  # noqa: E402


def package_config() -> dict:
    return json.loads((PACKAGE_DIR / "config.json").read_text(encoding="utf-8"))


def write_skill(folder: Path, name: str, description: str = "A valid description for testing.") -> None:
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "SKILL.md").write_text(
        f"---\nname: {name}\ndescription: {description}\n---\n\n# Body\n",
        encoding="utf-8",
    )


def exact_case_exists(path: Path, root: Path) -> bool:
    """Return True only if every path component matches the on-disk name exactly."""
    try:
        parts = path.relative_to(root).parts
    except ValueError:
        return False
    current = root
    for part in parts:
        try:
            names = {entry.name for entry in current.iterdir()}
        except OSError:
            return False
        if part not in names:
            return False
        current = current / part
    return True


class TestPackageLayout(unittest.TestCase):
    def test_default_config_lives_in_package(self) -> None:
        self.assertEqual(_common.default_config_path(), PACKAGE_DIR / "config.json")
        self.assertTrue(_common.default_config_path().is_file())

    def test_package_markdown_links_resolve(self) -> None:
        errors = [finding for finding in doctor.validate_package_links(REPO_ROOT) if finding.level == "error"]
        self.assertEqual(errors, [])

    def test_doctor_json_report_schema(self) -> None:
        output = io.StringIO()
        with contextlib.redirect_stdout(output):
            rc = doctor.main(["--root", str(REPO_ROOT), "--json"])
        self.assertEqual(rc, 0)
        self.assertEqual(list(json.loads(output.getvalue())), ["errors", "warnings"])

    def test_referenced_repo_paths_match_exact_case(self) -> None:
        """macOS is case-insensitive, Linux/CI is not: `architecture.md` != `ARCHITECTURE.md`."""
        pattern = re.compile(r"\b(?:docs|tools|src)/[A-Za-z0-9_./-]*\.md\b")
        problems: list[str] = []
        for document in sorted(PACKAGE_DIR.rglob("*.md")):
            if "__pycache__" in document.parts:
                continue
            text = document.read_text(encoding="utf-8")
            for token in pattern.findall(text):
                if not exact_case_exists(REPO_ROOT / token, REPO_ROOT):
                    problems.append(f"{document.relative_to(REPO_ROOT)}: {token}")
        self.assertEqual(problems, [])


class TestConfigValidation(unittest.TestCase):
    def test_package_config_is_valid(self) -> None:
        errors = [f for f in doctor.validate_config(package_config(), REPO_ROOT) if f.level == "error"]
        self.assertEqual(errors, [])

    def test_missing_required_keys_are_errors(self) -> None:
        messages = [f.what for f in doctor.validate_config({}, REPO_ROOT) if f.level == "error"]
        for key in ("docs_root", "areas", "session_dir", "project", "okf"):
            self.assertTrue(any(key in message for message in messages), key)

    def test_unknown_top_level_key_warns(self) -> None:
        config = package_config()
        config["unexpected"] = True
        findings = doctor.validate_config(config, REPO_ROOT)
        self.assertTrue(any(f.level == "warning" and "unexpected" in f.what for f in findings))

    def test_unsupported_okf_version_is_an_error(self) -> None:
        config = package_config()
        config["okf"]["version"] = "9.9"
        findings = doctor.validate_config(config, REPO_ROOT)
        self.assertTrue(any("unsupported" in f.what for f in findings if f.level == "error"))

    def test_missing_directory_is_an_error(self) -> None:
        config = package_config()
        config["project"]["wiki_dir"] = "docs/does-not-exist"
        findings = doctor.validate_config(config, REPO_ROOT)
        self.assertTrue(any("missing path" in f.what and "wiki_dir" in f.what for f in findings))

    def test_missing_session_dir_is_not_a_warning(self) -> None:
        """`.session/` is gitignored scratch, so it does not exist on a fresh clone."""
        config = package_config()
        config["session_dir"] = ".session-not-created-yet"
        findings = doctor.validate_config(config, REPO_ROOT)
        self.assertFalse(any(f.level == "warning" and "session_dir" in f.what for f in findings))


class TestFrontmatterYaml(unittest.TestCase):
    """Strict-YAML guard for values that zero-dependency parsing would miss."""

    def test_quoted_block_scalars_and_urls_are_accepted(self) -> None:
        raw = (
            "description: 'A: b'\n"
            'title: "C: d"\n'
            "body: >-\n"
            "  x: y\n"
            "home: https://example.com/a\n"
            "time: 12:30\n"
            'verified: { by: "human:tester", at: "2026-01-01T00:00:00Z" }\n'
        )
        self.assertEqual(_common.yaml_frontmatter_problems(raw), [])

    def test_unquoted_colon_space_is_reported(self) -> None:
        problems = _common.yaml_frontmatter_problems("name: demo\ndescription: Demo: broken\n")
        self.assertEqual([(line, key) for line, key, _ in problems], [(3, "description")])
        self.assertIn("single quotes", problems[0][2])

    def test_unquoted_comment_marker_is_reported(self) -> None:
        problems = _common.yaml_frontmatter_problems("description: demo # note\n")
        self.assertEqual([key for _line, key, _ in problems], ["description"])

    def test_indented_and_quoted_lines_are_ignored(self) -> None:
        raw = "sources:\n  - id: a: b\n  note: c: d\n"
        self.assertEqual(_common.yaml_frontmatter_problems(raw), [])


class TestSkillValidation(unittest.TestCase):
    def test_package_skills_are_valid(self) -> None:
        errors = [f for f in doctor.validate_skills() if f.level == "error"]
        self.assertEqual(errors, [])

    def test_packaged_skills_have_yaml_safe_frontmatter(self) -> None:
        offending: dict[str, list[tuple[int, str, str]]] = {}
        for skill in _common.iter_skills():
            parsed = _common.parse_frontmatter(skill / "SKILL.md")
            self.assertIsNotNone(parsed, f"{skill.name} has no frontmatter")
            problems = _common.yaml_frontmatter_problems(parsed[1])
            if problems:
                offending[skill.name] = problems
        self.assertEqual(offending, {})

    def test_unquoted_colon_in_description_is_an_error(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            write_skill(Path(tmp) / "demo", "demo", "Demo: broken")
            errors = [f for f in doctor.validate_skills(Path(tmp)) if f.level == "error"]
            self.assertTrue(any("single quotes" in f.what for f in errors))

    def test_name_must_match_folder(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            write_skill(Path(tmp) / "wrong-name", "other")
            errors = [f for f in doctor.validate_skills(Path(tmp)) if f.level == "error"]
            self.assertTrue(any("but folder is" in f.what for f in errors))

    def test_missing_description_is_an_error(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp) / "demo"
            folder.mkdir()
            (folder / "SKILL.md").write_text("---\nname: demo\n---\n\n# Body\n", encoding="utf-8")
            errors = [f for f in doctor.validate_skills(Path(tmp)) if f.level == "error"]
            self.assertTrue(any("description" in f.what for f in errors))


class TestSymlinkValidation(unittest.TestCase):
    def test_real_installation_is_healthy(self) -> None:
        errors = [f for f in doctor.validate_symlinks(REPO_ROOT) if f.level == "error"]
        self.assertEqual(errors, [])

    def test_missing_installation_is_reported(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            skills = root / "skills"
            write_skill(skills / "demo", "demo")
            errors = [f for f in doctor.validate_symlinks(root, skills_dir=skills) if f.level == "error"]
            self.assertTrue(any("not installed" in f.what for f in errors))

    def test_installed_symlink_is_accepted(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            skills = root / "skills"
            write_skill(skills / "demo", "demo")
            target = root / ".agents" / "skills"
            target.mkdir(parents=True)
            (target / "demo").symlink_to(skills / "demo", target_is_directory=True)
            errors = [f for f in doctor.validate_symlinks(root, skills_dir=skills) if f.level == "error"]
            self.assertEqual(errors, [])

    def test_wrong_symlink_target_is_reported(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            skills = root / "skills"
            write_skill(skills / "demo", "demo")
            other = root / "other"
            write_skill(other / "demo", "demo")
            target = root / ".agents" / "skills"
            target.mkdir(parents=True)
            (target / "demo").symlink_to(other / "demo", target_is_directory=True)
            errors = [f for f in doctor.validate_symlinks(root, skills_dir=skills) if f.level == "error"]
            self.assertTrue(any("points to" in f.what for f in errors))


class TestSkillEntries(unittest.TestCase):
    def test_missing_entry(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            source = root / "skills" / "demo"
            write_skill(source, "demo")
            self.assertEqual(
                _common.skill_entry_problem(source, root / "installed" / "demo"), ("missing", "")
            )

    def test_copy_with_skill_md_is_valid(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            source = root / "skills" / "demo"
            write_skill(source, "demo")
            copy = root / "installed" / "demo"
            copy.mkdir(parents=True)
            (copy / "SKILL.md").write_text("# Copied\n", encoding="utf-8")
            self.assertIsNone(_common.skill_entry_problem(source, copy))

    def test_wrong_target_code(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            source = root / "skills" / "demo"
            write_skill(source, "demo")
            other = root / "other"
            write_skill(other, "demo")
            link = root / "installed" / "demo"
            link.parent.mkdir(parents=True)
            link.symlink_to(other, target_is_directory=True)
            problem = _common.skill_entry_problem(source, link)
            self.assertIsNotNone(problem)
            assert problem is not None
            self.assertEqual(problem[0], "wrong_target")


class TestSessionStatus(unittest.TestCase):
    def test_prefers_brief_file(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp) / "topic"
            folder.mkdir()
            (folder / "aaa.md").write_text("---\nsession_status: disposable\n---\n", encoding="utf-8")
            (folder / "brief.md").write_text(
                '---\nsession_status: active\nupdated_at: "2026-01-02"\n---\n', encoding="utf-8"
            )
            self.assertEqual(_common.session_status(folder), ("active", "2026-01-02"))

    def test_untagged_folder(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp) / "topic"
            folder.mkdir()
            (folder / "notes.md").write_text("# Notes\n", encoding="utf-8")
            self.assertEqual(_common.session_status(folder), ("untagged", "-"))


class TestInstallSkills(unittest.TestCase):
    def _run(self, argv: list[str]) -> int:
        with contextlib.redirect_stdout(io.StringIO()):
            return install_skills.main(argv)

    def test_copy_mode_then_check(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            self.assertEqual(self._run(["--root", str(root), "--mode", "copy"]), 0)
            installed = root / ".agents" / "skills"
            self.assertTrue((installed / "grimoire-docs-lint" / "SKILL.md").is_file())
            self.assertEqual(self._run(["--root", str(root), "--check"]), 0)

    def test_prune_removes_stale_entries(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            self._run(["--root", str(root), "--mode", "copy"])
            stale = root / ".agents" / "skills" / "grimoire-old"
            stale.mkdir()
            self.assertEqual(self._run(["--root", str(root), "--mode", "copy", "--prune"]), 0)
            self.assertFalse(stale.exists())


if __name__ == "__main__":
    unittest.main()
