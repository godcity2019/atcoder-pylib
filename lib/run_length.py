# ランレングス圧縮 (Run-Length Encoding)
# https://github.com/godcity2019/atcoder-pylib
#
# 使い方:
#   run_length_encode("aaabcc")     -> [('a', 3), ('b', 1), ('c', 2)]
#   run_length_encode([1, 1, 2])    -> [(1, 2), (2, 1)]
#   run_length_decode([('a', 3)])   -> ['a', 'a', 'a']
#   "".join(run_length_decode(...)) で文字列に戻せる
#
# 計算量: O(N)
# PyPy で速く動くよう、itertools.groupby を使わず単純なループで書いている。


def run_length_encode(seq):
    """seq (文字列・リストなど) を [(値, 連続する個数), ...] に変換する。"""
    res = []
    n = len(seq)
    i = 0
    while i < n:
        v = seq[i]
        j = i + 1
        while j < n and seq[j] == v:
            j += 1
        res.append((v, j - i))
        i = j
    return res


def run_length_decode(pairs):
    """[(値, 個数), ...] を元のリストに戻す。"""
    res = []
    for v, c in pairs:
        res.extend([v] * c)
    return res
