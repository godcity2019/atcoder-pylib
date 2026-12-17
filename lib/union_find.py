# Union-Find (素集合データ構造, DSU)
# https://github.com/godcity2019/atcoder-pylib
#
# 使い方 (頂点番号は 0 始まり):
#   uf = UnionFind(5)
#   uf.union(0, 1)         # 0 と 1 を同じグループにする (新しくつないだら True)
#   uf.same(0, 1)          # True
#   uf.size(0)             # 0 が属するグループの大きさ -> 2
#   uf.group_count()       # グループの数 -> 4
#   uf.groups()            # [[0, 1], [2], [3], [4]]
#
# 計算量: 各操作ほぼ O(1) (経路圧縮 + サイズによる併合)
# PyPy で遅い・落ちやすい再帰を使わず、find はループで書いている。


class UnionFind:
    def __init__(self, n):
        self.n = n
        # parent[x] < 0 なら x は根で、-parent[x] がグループの大きさ
        self.parent = [-1] * n
        self.count = n

    def find(self, x):
        """x が属するグループの代表 (根) を返す。"""
        parent = self.parent
        root = x
        while parent[root] >= 0:
            root = parent[root]
        while parent[x] >= 0 and parent[x] != root:
            parent[x], x = root, parent[x]
        return root

    def union(self, x, y):
        """x と y のグループをつなぐ。すでに同じグループなら False を返す。"""
        x = self.find(x)
        y = self.find(y)
        if x == y:
            return False
        parent = self.parent
        if parent[x] > parent[y]:  # 大きい方 (値がより負) を根にする
            x, y = y, x
        parent[x] += parent[y]
        parent[y] = x
        self.count -= 1
        return True

    def same(self, x, y):
        """x と y が同じグループなら True。"""
        return self.find(x) == self.find(y)

    def size(self, x):
        """x が属するグループの大きさ。"""
        return -self.parent[self.find(x)]

    def group_count(self):
        """グループの数。"""
        return self.count

    def groups(self):
        """グループごとの頂点リストのリスト (各リストは昇順、O(N))。"""
        res = {}
        for v in range(self.n):
            r = self.find(v)
            if r in res:
                res[r].append(v)
            else:
                res[r] = [v]
        return list(res.values())
