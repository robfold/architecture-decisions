from pathlib import Path
import re
import unittest


ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "skills" / "write-adr" / "SKILL.md"
CONVENTION = ROOT / "skills" / "write-adr" / "references" / "convention.md"
OPENAI_YAML = ROOT / "skills" / "write-adr" / "agents" / "openai.yaml"
README = ROOT / "README.md"
README_KO = ROOT / "README.ko.md"
LICENSE = ROOT / "LICENSE"


class WriteAdrSkillTest(unittest.TestCase):
    def test_frontmatter_is_discoverable(self):
        text = SKILL.read_text(encoding="utf-8")
        self.assertRegex(text, r"(?m)^name: write-adr$")
        self.assertRegex(text, r"(?m)^description: Use when .+")
        self.assertNotIn("TODO", text)

    def test_workflow_and_qualification_gate_are_explicit(self):
        text = SKILL.read_text(encoding="utf-8")
        for phrase in (
            "Locate → Qualify → Frame → Compare → Record → Verify",
            "expensive to reverse",
            "Do not write an ADR",
            "repository's existing convention",
        ):
            self.assertIn(phrase, text)

    def test_evidence_and_status_are_not_invented(self):
        text = SKILL.read_text(encoding="utf-8") + CONVENTION.read_text(
            encoding="utf-8"
        )
        for phrase in (
            "confirmed facts",
            "inferences",
            "unknowns",
            "Never invent",
            "Proposed",
            "acceptance evidence",
            "one decision",
        ):
            self.assertIn(phrase, text)

    def test_decision_rationale_and_lifecycle_are_complete(self):
        text = CONVENTION.read_text(encoding="utf-8")
        for phrase in (
            "stakeholder concerns",
            "decision drivers",
            "considered options",
            "positive, negative, and neutral consequences",
            "Confirmation",
            "Review trigger",
            "Superseded",
            "new ADR",
            "ATAM-lite",
            "surprising without its context",
            "one paragraph",
        ):
            self.assertIn(phrase, text)

    def test_ui_metadata_invokes_the_skill(self):
        text = OPENAI_YAML.read_text(encoding="utf-8")
        self.assertIn('display_name: "Write ADR"', text)
        self.assertIn('short_description: "Record architecture decisions with evidence"', text)
        self.assertIn("$write-adr", text)

    def test_skill_stays_small(self):
        words = re.findall(r"\S+", SKILL.read_text(encoding="utf-8"))
        self.assertLessEqual(len(words), 700)


class PublicSurfaceTest(unittest.TestCase):
    def test_public_files_exist(self):
        for path in (README, README_KO, LICENSE):
            self.assertTrue(path.is_file(), path)

    def test_readmes_share_the_promise_and_install_path(self):
        english = README.read_text(encoding="utf-8")
        korean = README_KO.read_text(encoding="utf-8")
        self.assertIn("evidence-backed architecture decision records", english)
        self.assertIn("근거에 기반한 아키텍처 결정 기록", korean)
        self.assertIn("https://github.com/robfold/architecture-decisions.git", english)
        self.assertIn("skills/write-adr", english)
        self.assertIn("$write-adr", english)

    def test_sources_are_attributed(self):
        text = README.read_text(encoding="utf-8") + CONVENTION.read_text(
            encoding="utf-8"
        )
        for phrase in (
            "Michael Nygard",
            "ISO/IEC/IEEE 42010",
            "MADR",
            "ATAM",
            "Matt Pocock",
        ):
            self.assertIn(phrase, text)

    def test_license_is_mit_and_rob_owned(self):
        text = LICENSE.read_text(encoding="utf-8")
        self.assertIn("MIT License", text)
        self.assertIn("Copyright (c) 2026 Rob", text)

    def test_public_files_do_not_leak_private_lanes(self):
        private_lanes = ("Medi" + "builder", "Capi" + "tome")
        forbidden = re.compile(
            "/"
            + r"Users/|[A-Za-z0-9._%+-]+@(gmail|naver|daum)\.com|"
            + "|".join(private_lanes),
            re.IGNORECASE,
        )
        for path in ROOT.rglob("*"):
            if not path.is_file() or ".git" in path.parts or path.suffix == ".pyc":
                continue
            text = path.read_text(encoding="utf-8")
            self.assertIsNone(forbidden.search(text), path)


if __name__ == "__main__":
    unittest.main()
