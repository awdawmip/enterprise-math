"""The publication checker must work when the caller already added the repository."""
import os
from pathlib import Path
import subprocess
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]


class PublicationEntryPath(unittest.TestCase):
    def test_standalone_with_and_without_root_on_pythonpath(self):
        env = os.environ.copy()
        env.pop("PYTHONPATH", None)
        for key, context in (("unset", env), ("root", {**env, "PYTHONPATH": str(ROOT)})):
            with self.subTest(pythonpath=key):
                check = subprocess.run(
                    [sys.executable, "-B", "control_plane/check_publication_fault_isolation.py"],
                    cwd=ROOT, env=context, capture_output=True, text=True, timeout=180,
                )
                self.assertEqual(check.returncode, 0, check.stdout + check.stderr)
                self.assertIn("PASS: strict publication integrity preserved", check.stdout)
                self.assertEqual(check.stderr, "")


if __name__ == "__main__":
    unittest.main()
