# Pythonでのセグメント木の実行時間

構築は O(N)、クエリは1件 O(log N)、全体は O(N + Q log N)。
遅延セグメント木では、保留した区間更新を子ノードに伝えたり合成したりする処理が加わる。

2026年12月12日に macOS arm64、CPython 3.14.10、ac-library-python 0.1.0 で測定した。
N = Q = 500,000 で更新と区間和を半数ずつ与え、各例を2回測った。一点加算は 1.52〜1.65 秒、区間アフィン更新は 14.72〜15.00 秒だった。
[ACL Practice K](https://atcoder.jp/contests/practice2/tasks/practice2_k) の制限は 5 秒。
この測定では入力生成を計測外とし、実行時の標準出力を破棄した。ジャッジ上の実行時間と PyPy での実行時間は未確認。
同じ計算量でも、制限時間を見積もるときは提出に使う処理系で最大規模の入力を試す。

## 再現

リポジトリのルートで実行する。各例をファイルから入力して、プロセスの起動から終了までを計測する。

```sh
uv run --locked python - <<'PY'
from random import Random
from subprocess import DEVNULL, run
import sys
from tempfile import TemporaryFile
from time import perf_counter

n = q = 500_000
mod = 998244353
for path, lazy in [('セグメント木/1.py', False), ('セグメント木/2.py', True)]:
    rng = Random(42)
    with TemporaryFile(mode='w+t') as source:
        print(n, q, file=source)
        print(' '.join(str(rng.randrange(mod)) for _ in range(n)), file=source)
        for step in range(q):
            left = rng.randrange(n)
            right = rng.randrange(left + 1, n + 1)
            if step % 2:
                print(1, left, right, file=source)
            elif lazy:
                print(0, left, right, rng.randrange(1, mod), rng.randrange(mod), file=source)
            else:
                print(0, left, rng.randrange(mod), file=source)
        source.seek(0)
        start = perf_counter()
        run([sys.executable, path], stdin=source, stdout=DEVNULL, check=True)
        print(f'{path} {perf_counter() - start:.2f}s')
PY
```
