import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def run(path):
    return subprocess.run(
        [sys.executable, str(ROOT / "planner.py"), str(path)],
        capture_output=True, text=True, check=False,
    )


class PlannerTest(unittest.TestCase):
    def test_demo_including_shared_boundary(self):
        result = run(ROOT / "demo.csv")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(result.stdout, "10:00\n11:30\n")

    def test_reversed_window_rejected_without_partial_output(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "invalid.csv"
            path.write_text("start,end\n1,2\n40,39\n", encoding="utf-8")
            result = run(path)
        self.assertEqual(result.returncode, 2)
        self.assertEqual(result.stdout, "")
        self.assertIn("line 3", result.stderr)
