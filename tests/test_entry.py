import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MAIN = ROOT / "main.py"

EXPECTED = "revert Friday 5pm deploy: checkout down, save weekend"


class TestEntryGate(unittest.TestCase):
    def run_main(self):
        out = Path(tempfile.mkdtemp()) / "entry.txt"
        env = dict(os.environ, OUTPUT=str(out))
        r = subprocess.run([sys.executable, str(MAIN)], capture_output=True, text=True, env=env)
        self.assertEqual(r.returncode, 0, r.stderr)
        return out

    def test_writes_valid_one_line(self):
        text = self.run_main().read_bytes().decode("utf-8")
        self.assertEqual(text, EXPECTED)
        self.assertTrue(1 <= len(text) <= 100, len(text))
        self.assertTrue(text.strip(), "blank only whitespace")
        self.assertNotIn("\n", text)
        self.assertNotIn("\r", text)

    def test_deterministic(self):
        a = self.run_main().read_bytes()
        b = self.run_main().read_bytes()
        self.assertEqual(a, b)


if __name__ == "__main__":
    unittest.main(verbosity=2)
