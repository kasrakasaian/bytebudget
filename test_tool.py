import unittest
from tempfile import TemporaryDirectory
from pathlib import Path
from bytebudget import oversized


class Tests(unittest.TestCase):
    def test_basic(self):
        with TemporaryDirectory() as folder:
            root = Path(folder)
            (root / "a.txt").write_bytes(b"abc")
            self.assertTrue(oversized(root, 3) == [])

    def test_boundary(self):
        with TemporaryDirectory() as folder:
            root = Path(folder)
            (root / "a.txt").write_bytes(b"abc")
            self.assertTrue(oversized(root, 2) == [(3, "a.txt")])

    def test_additional(self):
        with TemporaryDirectory() as folder:
            root = Path(folder)
            (root / "a.txt").write_bytes(b"abc")
            self.assertTrue(oversized(root, 0)[0][0] == 3)
