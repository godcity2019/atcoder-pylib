# 座標圧縮 (Coordinate Compression)
# https://github.com/godcity2019/atcoder-pylib
#
# 使い方:
#   comp, vals = compress([100, 5, 100, 30])
#   comp -> [2, 0, 2, 1]   各要素が「小さい方から何番目か」(0始まり)
#   vals -> [5, 30, 100]   comp の番号から元の値に戻す表 (vals[comp[i]] == a[i])
#
#   index = {v: i for i, v in enumerate(vals)} で、元の値 -> 番号 の辞書も作れる
#   (後から別の値の番号を引きたいとき用。compress の中でも同じものを使っている)
#
# 計算量: O(N log N)
# 値は比較とハッシュができれば何でもよい (int, str, tuple など)。


def compress(a):
    """a を座標圧縮する。(圧縮後のリスト, ソート済みの重複なし値リスト) を返す。"""
    vals = sorted(set(a))
    index = {v: i for i, v in enumerate(vals)}
    return [index[x] for x in a], vals
