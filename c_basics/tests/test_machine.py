"""Small cross-platform checks of the lecture baseline example."""
import pathlib
import os
import subprocess
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]
BIN = ROOT / os.environ.get("SEMINAR_BUILD", "build") / "machine"


class MachineDemoTest(unittest.TestCase):
    def test_runs_and_explains_array_length(self):
        output = subprocess.check_output([str(BIN)], text=True)
        self.assertIn("sizeof(char) = 1", output)
        self.assertIn("count = 4", output)
        self.assertIn("sum = 17", output)
        self.assertIn("sizeof(editable) = 4", output)


if __name__ == "__main__":
    unittest.main()
