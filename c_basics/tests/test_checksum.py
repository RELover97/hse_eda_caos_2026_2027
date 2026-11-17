"""Tests on raw bytes, intentionally including NUL and non-ASCII data."""
import os
import pathlib
import random
import subprocess
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]
BIN = ROOT / os.environ.get("SEMINAR_BUILD", "build") / "digit_checksum"


def oracle(raw):
    return sum(c - 48 for c in raw if 48 <= c <= 57) % 10


class ChecksumTest(unittest.TestCase):
    def check(self, raw):
        got = subprocess.run([str(BIN)], input=raw, capture_output=True, check=False)
        self.assertEqual(got.returncode, 0, got.stderr.decode(errors="replace"))
        self.assertEqual(got.stdout, f"{oracle(raw)}\n".encode("ascii"))

    def test_cases(self):
        for raw in [
            b"", b"hello", b"9", b"1abcd2", b"\x00", b"\xff",
            b"A9\x008\xff7", bytes(range(256)), b"9" * 80000,
            b"\x00\x80\x81\xfe\xff0123456789", b"\xe2\x91\xa09",
        ]:
            with self.subTest(input=raw[:15]):
                self.check(raw)

    def test_random_binary_streams(self):
        rng = random.Random(22)
        for length in (1, 2, 3, 9, 100, 4096):
            self.check(bytes(rng.randrange(256) for _ in range(length)))


if __name__ == "__main__":
    unittest.main()
