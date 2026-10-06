import unittest
from gate import evaluate


class GateTests(unittest.TestCase):
    def test_accepts_safe_production_release(self):
        self.assertEqual(evaluate({"environment":"production", "approvals":2, "rollback_ref":"v1", "error_budget_consumed":0.1}), [])

    def test_requires_rollback_for_production(self):
        self.assertIn("production releases require rollback_ref", evaluate({"environment":"production", "approvals":2}))

    def test_rejects_unknown_environment(self):
        self.assertIn(
            "environment must be development, staging, or production",
            evaluate({"environment": "preview", "approvals": 2}),
        )

    def test_rejects_non_integer_approvals(self):
        self.assertIn(
            "approvals must be an integer",
            evaluate({"environment": "staging", "approvals": "one"}),
        )
