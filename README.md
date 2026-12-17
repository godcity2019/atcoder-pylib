# atcoder-pylib

AtCoder 用の自分用 Python ライブラリです。主に PyPy での提出を想定しています。

## 生成AIの利用について

このリポジトリのコードは、生成AI (Claude) の助けを借りてコンテスト開始前に作成しています。
[AtCoder生成AI対策ルール](https://info.atcoder.jp/entry/llm-rules-ja) に従い、

- コンテスト開始前にこのリポジトリで公開したコードだけをコンテストで使います。
- 提出コードには、このリポジトリの URL をコメントで記載します。

```python
# library: https://github.com/godcity2019/atcoder-pylib
```

## 収録内容

| ファイル | 内容 | 計算量 |
| --- | --- | --- |
| [lib/run_length.py](lib/run_length.py) | ランレングス圧縮 `run_length_encode` / 復元 `run_length_decode` | O(N) |
| [lib/coordinate_compress.py](lib/coordinate_compress.py) | 座標圧縮 `compress` | O(N log N) |

### ランレングス圧縮

```python
run_length_encode("aaabcc")   # [('a', 3), ('b', 1), ('c', 2)]
run_length_encode([1, 1, 2])  # [(1, 2), (2, 1)]
"".join(run_length_decode([('a', 3), ('b', 1)]))  # 'aaab'
```

### 座標圧縮

```python
comp, vals = compress([100, 5, 100, 30])
# comp = [2, 0, 2, 1]   小さい方から何番目か (0始まり)
# vals = [5, 30, 100]   vals[comp[i]] で元の値に戻る
```

## テスト

```
python tests/test_basic.py
pypy3 tests/test_basic.py
```

## ライセンス

MIT License
