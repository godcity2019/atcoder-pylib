import os
import random
import sys
import unittest
from itertools import groupby

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "lib"))

from coordinate_compress import compress  # noqa: E402
from run_length import run_length_decode, run_length_encode  # noqa: E402


class TestRunLength(unittest.TestCase):
    def test_examples(self):
        self.assertEqual(run_length_encode("aaabcc"), [("a", 3), ("b", 1), ("c", 2)])
        self.assertEqual(run_length_encode([1, 1, 2]), [(1, 2), (2, 1)])
        self.assertEqual(run_length_encode(""), [])
        self.assertEqual(run_length_encode([]), [])
        self.assertEqual(run_length_encode("z"), [("z", 1)])
        self.assertEqual("".join(run_length_decode([("a", 3), ("b", 1)])), "aaab")

    def test_random_against_groupby(self):
        rng = random.Random(0)
        for _ in range(2000):
            n = rng.randint(0, 30)
            a = [rng.randint(0, 2) for _ in range(n)]
            expected = [(k, len(list(g))) for k, g in groupby(a)]
            self.assertEqual(run_length_encode(a), expected)
            self.assertEqual(run_length_decode(run_length_encode(a)), a)


class TestCompress(unittest.TestCase):
    def test_examples(self):
        comp, vals = compress([100, 5, 100, 30])
        self.assertEqual(comp, [2, 0, 2, 1])
        self.assertEqual(vals, [5, 30, 100])
        self.assertEqual(compress([]), ([], []))
        self.assertEqual(compress(["b", "a", "b"]), ([1, 0, 1], ["a", "b"]))

    def test_random_brute_force(self):
        rng = random.Random(1)
        for _ in range(2000):
            n = rng.randint(0, 20)
            a = [rng.randint(-10**18, 10**18) if rng.random() < 0.3 else rng.randint(-3, 3) for _ in range(n)]
            comp, vals = compress(a)
            for i in range(n):
                # 番号 = 自分より小さい異なる値の個数
                self.assertEqual(comp[i], len({x for x in a if x < a[i]}))
                self.assertEqual(vals[comp[i]], a[i])
            self.assertEqual(vals, sorted(set(a)))


if __name__ == "__main__":
    unittest.main()
