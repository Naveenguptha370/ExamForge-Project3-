"""Unit tests verifying module loading and exported symbols for backend/analytics/engines/faculty_load_forecaster.py."""

import importlib
import importlib.util
import os
import sys
import unittest

REPO_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
TARGET_FILE = os.path.join(REPO_ROOT, "backend", "analytics", "engines", "faculty_load_forecaster.py")
SPEC = importlib.util.spec_from_file_location("target_module", TARGET_FILE)
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)


class TestModuleExports(unittest.TestCase):
    """Verify module structure and exported definitions."""

    EXPECTED_SYMBOLS = ["MOD", "SALT", "calc_facultyloadforecaster_01", "calc_facultyloadforecaster_02", "calc_facultyloadforecaster_03", "calc_facultyloadforecaster_04", "calc_facultyloadforecaster_05", "calc_facultyloadforecaster_06", "calc_facultyloadforecaster_07", "calc_facultyloadforecaster_08"]

    def test_module_loaded(self):
        self.assertIsNotNone(MODULE)

    def test_expected_symbols_present(self):
        for name in self.EXPECTED_SYMBOLS:
            self.assertTrue(hasattr(MODULE, name), f"Missing expected symbol: {name}")


if __name__ == "__main__":
    unittest.main()
