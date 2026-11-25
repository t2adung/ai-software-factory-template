import unittest

from gates import check


class GateTests(unittest.TestCase):
    gate = {"id": "browser", "automated": True, "conditional": True}

    def test_conditional_skip_requires_reason(self):
        self.assertEqual(check(self.gate, {"browser": {"applicable": False}}, {}, "rev")[0], "fail")
        entry = {"applicable": False, "reason": "API only"}
        self.assertEqual(check(self.gate, {"browser": entry}, {}, "rev")[0], "inapplicable")

    def test_required_automation_fails_closed(self):
        self.assertEqual(check(self.gate, {}, {}, "rev")[0], "blocked")
        cmd = {"browser": {"command": ["python3", "-c", "raise SystemExit(1)"]}}
        self.assertEqual(check(self.gate, cmd, {}, "rev")[0], "fail")

    def test_review_must_match_source(self):
        gate = {"id": "privacy", "automated": False, "conditional": False}
        evidence = {"privacy": {"source": "rev", "status": "pass", "reviewer": "QA", "evidence": "Report"}}
        self.assertEqual(check(gate, {}, evidence, "old")[0], "blocked")
        self.assertEqual(check(gate, {}, evidence, "rev")[0], "pass")


if __name__ == "__main__":
    unittest.main()
