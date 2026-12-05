"""One legacy watch desk contract using the existing end-to-end fixture."""
from pathlib import Path
import runpy
import unittest

suite_path = Path(__file__).resolve().parents[1] / "tests" / "test_watchdesk.py"
case = runpy.run_path(str(suite_path))["WatchDeskTest"]

if __name__ == "__main__":
    suite = unittest.TestSuite([case("test_heartbeat_alone_is_not_coverage")])
    result = unittest.TextTestRunner(verbosity=2).run(suite)
    raise SystemExit(0 if result.wasSuccessful() else 1)
