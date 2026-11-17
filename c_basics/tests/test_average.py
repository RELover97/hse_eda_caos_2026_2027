"""Compare the C algorithm with Python arbitrary-precision arithmetic."""
import os
import pathlib
import random
import subprocess
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]
BIN = ROOT / os.environ.get("SEMINAR_BUILD", "build") / "ceil_average"
MAX = 2**32 - 1


class CeilAverageTest(unittest.TestCase):
    def check(self, a, b):
        result = subprocess.run(
            [str(BIN)], input=f"{a} {b}\n", text=True,
            stdout=subprocess.PIPE, stderr=subprocess.PIPE, check=False,
        )
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(result.stdout, f"{(a + b + 1) // 2}\n")

    def test_edges(self):
        for pair in [
            (0, 0), (0, 1), (1, 2), (2, 2), (7, 9),
            (0, MAX), (1, MAX), (MAX, MAX), (MAX - 1, MAX),
            (123, 456), (2**31, 2**31 - 1),
        ]:
            with self.subTest(pair=pair):
                self.check(*pair)

    def test_random_inputs(self):
        rng = random.Random(2026)
        for _ in range(100):
            self.check(rng.randrange(MAX + 1), rng.randrange(MAX + 1))

    def test_invalid_or_missing_input(self):
        for bad in ["", "hello", "1", "1 frog"]:
            with self.subTest(bad=bad):
                result = subprocess.run(
                    [str(BIN)], input=bad, text=True,
                    capture_output=True, check=False,
                )
                self.assertNotEqual(result.returncode, 0)


if __name__ == "__main__":
    unittest.main()
