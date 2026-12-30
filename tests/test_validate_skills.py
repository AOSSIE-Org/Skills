import tempfile
import unittest
from pathlib import Path

from scripts.validate_skills import (
    discover_skill_dirs,
    validate_repository,
    validate_skill,
)


class ValidateSkillsTests(unittest.TestCase):
    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.root = Path(self.temp_dir.name)

    def tearDown(self):
        self.temp_dir.cleanup()

    def validate(self, content: str) -> list[str]:
        with tempfile.TemporaryDirectory(dir=self.root) as fixture:
            skill_dir = Path(fixture) / "example"
            skill_dir.mkdir()
            (skill_dir / "SKILL.md").write_text(content, encoding="utf-8")
            return validate_skill(skill_dir)

    def test_discovers_skills_and_reports_missing_files(self):
        (self.root / "a-skill").mkdir()
        (self.root / "InteractiveSimulation").mkdir()
        (self.root / "public").mkdir()
        (self.root / "scripts").mkdir()
        (self.root / "tests").mkdir()
        (self.root / ".github").mkdir()

        self.assertEqual([p.name for p in discover_skill_dirs(self.root)], ["a-skill"])
        self.assertIn(
            "a-skill/SKILL.md: missing SKILL.md file", validate_repository(self.root)
        )

    def test_accepts_valid_multiline_description(self):
        content = (
            "---\nname: aossie-example\ndescription: >-\n  Valid description.\n---\n"
        )
        self.assertEqual(self.validate(content), [])

    def test_accepts_indented_delimiter_in_description(self):
        content = "---\ndescription: |\n  ---\n  Example.\nname: aossie-example\n---\n"
        self.assertEqual(self.validate(content), [])

    def test_rejects_duplicate_metadata_keys(self):
        content = "---\nname: invalid_name\nname: aossie-example\ndescription: Example.\n---\n"
        errors = self.validate(content)
        self.assertTrue(any("duplicate key 'name'" in error for error in errors))

    def test_repository_reports_invalid_yaml_date_and_continues(self):
        fixtures = {
            "a-invalid-date": "---\nname: aossie-example\ndescription: 2026-02-30\n---\n",
            "b-missing-file": None,
            "c-quoted-date": "---\nname: aossie-example\ndescription: '2026-02-30'\n---\n",
        }
        for directory, content in fixtures.items():
            skill_dir = self.root / directory
            skill_dir.mkdir()
            if content is not None:
                (skill_dir / "SKILL.md").write_text(content, encoding="utf-8")

        first, second = validate_repository(self.root)
        self.assertTrue(
            first.startswith("a-invalid-date/SKILL.md: invalid YAML frontmatter:")
        )
        self.assertEqual(second, "b-missing-file/SKILL.md: missing SKILL.md file")

    def test_rejects_bad_frontmatter(self):
        cases = [
            ("# no frontmatter\n", "start with ---"),
            ("---\nname: aossie-example\n", "closing ---"),
            ("---\nname: [bad\n---\n", "invalid YAML"),
        ]
        for content, message in cases:
            with self.subTest(message=message):
                errors = self.validate(content)
                self.assertTrue(any(message in error for error in errors))

    def test_requires_nonempty_fields_and_aossie_kebab_case_name(self):
        cases = [
            ("---\ndescription: present\n---\n", "name"),
            ("---\nname: aossie-example\n---\n", "description"),
            ("---\nname: ''\ndescription: present\n---\n", "name"),
            ("---\nname: aossie-ok\ndescription: ''\n---\n", "description"),
            ("---\nname: AOSSIE_bad\ndescription: fine\n---\n", "kebab-case"),
        ]
        for content, message in cases:
            with self.subTest(content=content):
                expected = (
                    "'name' must use lowercase kebab-case and start with 'aossie-'"
                    if message == "kebab-case"
                    else f"'{message}' must be a non-empty string"
                )
                self.assertEqual(
                    self.validate(content), [f"example/SKILL.md: {expected}"]
                )


if __name__ == "__main__":
    unittest.main()
