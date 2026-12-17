# 2次元累積和 (2D Prefix Sum)
# https://github.com/godcity2019/atcoder-pylib
#
# 使い方 (H 行 W 列のグリッド、添字は 0 始まり):
#   ps = PrefixSum2D([[1, 2, 3],
#                     [4, 5, 6]])
#   ps.sum(0, 0, 2, 3)   # 全体の和 -> 21
#   ps.sum(1, 1, 2, 3)   # 行 1、列 1..2 の和 -> 5 + 6 = 11
#
#   sum(r1, c1, r2, c2) は「r1 <= 行 < r2, c1 <= 列 < c2」の長方形の和
#   (右端と下端は含まない、半開区間。Python の range やスライスと同じ)
#   1 始まりの閉区間 [a, b] x [c, d] なら sum(a - 1, c - 1, b, d)
#
# 計算量: 前計算 O(HW)、1 回の質問 O(1)
# ps.s[i][j] には「行 < i, 列 < j」の和が入っている (サイズ (H+1) x (W+1))。


class PrefixSum2D:
    def __init__(self, grid):
        h = len(grid)
        w = len(grid[0]) if h else 0
        s = [[0] * (w + 1) for _ in range(h + 1)]
        for i in range(h):
            row = grid[i]
            prev = s[i]
            cur = s[i + 1]
            acc = 0
            for j in range(w):
                acc += row[j]
                cur[j + 1] = prev[j + 1] + acc
        self.h = h
        self.w = w
        self.s = s

    def sum(self, r1, c1, r2, c2):
        """r1 <= 行 < r2, c1 <= 列 < c2 の範囲の和を返す。"""
        s = self.s
        return s[r2][c2] - s[r1][c2] - s[r2][c1] + s[r1][c1]
