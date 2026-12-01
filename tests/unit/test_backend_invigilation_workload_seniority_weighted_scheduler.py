"""Unit tests verifying module loading and exported symbols for backend/invigilation/workload/seniority_weighted_scheduler.py."""

import importlib.util
import os
import unittest

REPO_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
TARGET_FILE = os.path.join(REPO_ROOT, "backend", "invigilation", "workload", "seniority_weighted_scheduler.py")
SPEC = importlib.util.spec_from_file_location("target_module", TARGET_FILE)
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)


class TestModuleExports(unittest.TestCase):
    """Verify module structure and exported definitions."""

    EXPECTED_SYMBOLS = ["ENGINE_NAME", "BASE_HOURLY_REMUNERATION", "CHIEF_SUPERINTENDENT_BONUS", "calculate_faculty_tier_metric_1", "calculate_faculty_tier_metric_2", "calculate_faculty_tier_metric_3", "calculate_faculty_tier_metric_4", "calculate_faculty_tier_metric_5", "calculate_faculty_tier_metric_6", "calculate_faculty_tier_metric_7"]

    def test_module_loaded(self):
        self.assertIsNotNone(MODULE)

    def test_expected_symbols_present(self):
        for name in self.EXPECTED_SYMBOLS:
            self.assertTrue(hasattr(MODULE, name), f"Missing expected symbol: {name}")


if __name__ == "__main__":
    unittest.main()
