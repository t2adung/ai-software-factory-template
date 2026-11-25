import re
import unittest
from pathlib import Path

from validate_idea import SECTIONS, section_errors

ROOT = Path(__file__).resolve().parents[1]
MODES = {"QUICK", "INTERACTIVE", "RESEARCH"}
WORKFLOW = "docs/workflows/idea-discovery.md"
SKILL = ".agents/skills/idea-builder/SKILL.md"


class IdeaDiscoveryTests(unittest.TestCase):
    def read(self, path):
        return (ROOT / path).read_text(encoding="utf-8")

    def test_templates(self):
        self.assertEqual([], section_errors(self.read("docs/templates/idea-template.md"), SECTIONS))
        review = self.read("docs/templates/idea-review.md")
        self.assertEqual([], section_errors(review, (
            "Checkpoint", "Clarifications and assumptions", "Research and review evidence",
            "Vietnamese approval summary", "Approval record",
        )))
        for field in ("Raw idea blob", "Draft blob", "Approved draft blob", "Decision",
                      "Approver", "Date", "Evidence"):
            self.assertIn(f"- {field}: pending", review)
        self.assertIn("## Discovery mode\n\nINTERACTIVE\n", self.read("RAW_IDEA.md"))

    def test_workflow_and_skill_structure(self):
        workflow = self.read(WORKFLOW)
        self.assertEqual([], section_errors(workflow, (
            "Intake and discovery modes", "Draft and review",
            "Approval gate and handoff", "Checkpoint and resume",
        )))
        self.assertEqual(MODES, set(re.findall(r"^\| ([A-Z]+) \|", workflow, re.MULTILINE)))
        stages = ("RAW_IDEA.md", "Idea Discovery", "Clarification", "Research", "Draft IDEA.md",
                  "User Approval", "Project Planning", "Autonomous Development", "Testing",
                  "Evaluation", "Delivery")
        self.assertIn(" → ".join(stages), workflow)
        self.assertRegex(self.read(SKILL), r"^---\nname: idea-builder\ndescription: .+\n---\n")

    def test_integration_links_resolve(self):
        for source in ("README.md", "AGENTS.md", SKILL, WORKFLOW,
                       "docs/templates/idea-review.md",
                       ".agents/skills/orchestrator/SKILL.md",
                       "examples/idea-discovery/README.md"):
            for target in re.findall(r"\]\(([^) ]+)\)", self.read(source)):
                if "://" not in target and not target.startswith("#"):
                    with self.subTest(source=source, target=target):
                        self.assertTrue((ROOT / Path(source).parent / target.split("#")[0]).exists())

    def test_worked_examples(self):
        modes = set()
        examples = sorted((ROOT / "examples/idea-discovery").glob("*/IDEA.md"))
        self.assertGreaterEqual(len(examples), 3)
        for spec in examples:
            with self.subTest(example=spec.parent.name):
                raw = self.read(spec.parent / "RAW_IDEA.md")
                self.assertEqual([], section_errors(raw, ("Idea", "Discovery mode")))
                modes.add(raw.split("## Discovery mode\n", 1)[1].strip())
                idea = self.read(spec)
                self.assertEqual([], section_errors(idea, SECTIONS))
                requirements = set(re.findall(r"^- (MVP-\d+)", idea, re.MULTILINE))
                acceptance = re.findall(r"^- (AC-\d+) \((MVP-\d+)\)", idea, re.MULTILINE)
                self.assertTrue(requirements)
                self.assertEqual(requirements, {requirement for _, requirement in acceptance})
                self.assertEqual(len(acceptance), len({check for check, _ in acceptance}))
                self.assertIn("Tóm tắt duyệt", idea)
        self.assertEqual(MODES, modes)

    def test_invalid_specification_reports_structural_errors(self):
        invalid = "## Input contract\n<!-- fill this in -->\n## Other\nA\n## Other\nB"
        self.assertCountEqual(
            ["Missing section: Output contract", "Empty section: Input contract",
             "Duplicate section: Other"],
            section_errors(invalid, ("Input contract", "Output contract")),
        )
