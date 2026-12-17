import os
import random
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "lib"))

from prefix_sum_2d import PrefixSum2D  # noqa: E402
from union_find import UnionFind  # noqa: E402


class TestUnionFind(unittest.TestCase):
    def test_example(self):
        uf = UnionFind(5)
        self.assertTrue(uf.union(0, 1))
        self.assertFalse(uf.union(1, 0))
        self.assertTrue(uf.same(0, 1))
        self.assertFalse(uf.same(0, 2))
        self.assertEqual(uf.size(0), 2)
        self.assertEqual(uf.group_count(), 4)
        self.assertEqual(uf.groups(), [[0, 1], [2], [3], [4]])

    def test_random_brute_force(self):
        rng = random.Random(2)
        for _ in range(300):
            n = rng.randint(1, 15)
            uf = UnionFind(n)
            label = list(range(n))  # 素朴な実装: 各頂点のグループ番号
            for _ in range(rng.randint(0, 30)):
                a, b = rng.randrange(n), rng.randrange(n)
                merged = label[a] != label[b]
                self.assertEqual(uf.union(a, b), merged)
                if merged:
                    old = label[b]
                    label = [label[a] if x == old else x for x in label]
                for x in range(n):
                    for y in range(n):
                        self.assertEqual(uf.same(x, y), label[x] == label[y])
                    self.assertEqual(uf.size(x), label.count(label[x]))
                self.assertEqual(uf.group_count(), len(set(label)))
                expected = {}
                for v in range(n):
                    expected.setdefault(label[v], []).append(v)
                self.assertEqual(sorted(uf.groups()), sorted(expected.values()))

    def test_long_chain(self):
        # 再帰を使わないので長い鎖でも落ちない
        n = 200000
        uf = UnionFind(n)
        for i in range(n - 1):
            uf.union(i, i + 1)
        self.assertEqual(uf.size(n - 1), n)
        self.assertEqual(uf.group_count(), 1)


class TestPrefixSum2D(unittest.TestCase):
    def test_example(self):
        ps = PrefixSum2D([[1, 2, 3], [4, 5, 6]])
        self.assertEqual(ps.sum(0, 0, 2, 3), 21)
        self.assertEqual(ps.sum(1, 1, 2, 3), 11)
        self.assertEqual(ps.sum(0, 0, 0, 3), 0)
        self.assertEqual(PrefixSum2D([]).sum(0, 0, 0, 0), 0)

    def test_random_brute_force(self):
        rng = random.Random(3)
        for _ in range(300):
            h, w = rng.randint(1, 6), rng.randint(1, 6)
            g = [[rng.randint(-10**9, 10**9) for _ in range(w)] for _ in range(h)]
            ps = PrefixSum2D(g)
            for r1 in range(h + 1):
                for r2 in range(r1, h + 1):
                    for c1 in range(w + 1):
                        for c2 in range(c1, w + 1):
                            expected = sum(g[i][j] for i in range(r1, r2) for j in range(c1, c2))
                            self.assertEqual(ps.sum(r1, c1, r2, c2), expected)


if __name__ == "__main__":
    unittest.main()
