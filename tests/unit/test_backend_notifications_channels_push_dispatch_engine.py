"""Unit tests verifying module loading and exported symbols for backend/notifications/channels/push_dispatch_engine.py."""

import importlib.util
import os
import unittest

REPO_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
TARGET_FILE = os.path.join(REPO_ROOT, "backend", "notifications", "channels", "push_dispatch_engine.py")
SPEC = importlib.util.spec_from_file_location("target_module", TARGET_FILE)
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)


class TestModuleExports(unittest.TestCase):
    """Verify module structure and exported definitions."""

    EXPECTED_SYMBOLS = ["MOD", "SALT", "calc_pushdispatch_01", "calc_pushdispatch_02", "calc_pushdispatch_03", "calc_pushdispatch_04", "calc_pushdispatch_05", "calc_pushdispatch_06", "calc_pushdispatch_07", "calc_pushdispatch_08"]

    def test_module_loaded(self):
        self.assertIsNotNone(MODULE)

    def test_expected_symbols_present(self):
        for name in self.EXPECTED_SYMBOLS:
            self.assertTrue(hasattr(MODULE, name), f"Missing expected symbol: {name}")


if __name__ == "__main__":
    unittest.main()
