"""One legacy watch desk contract using the existing end-to-end fixture."""
from pathlib import Path
import runpy
import unittest

suite_path = Path(__file__).resolve().parents[1] / "tests" / "test_watchdesk.py"
case = runpy.run_path(str(suite_path))["WatchDeskTest"]

if __name__ == "__main__":
    suite = unittest.TestSuite([case("test_missing_middle_ack_splits_legal_intervals")])
    result = unittest.TextTestRunner(verbosity=2).run(suite)
    raise SystemExit(0 if result.wasSuccessful() else 1)
