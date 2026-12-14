# https://atcoder.jp/contests/abc488/tasks/abc488_d


def read_values(offset=0, type=list, cast=int):
    """空白区切りの値を1行読み込む"""
    values = (cast(x) - offset if cast is int else cast(x) for x in input().split())
    return type(values)


def compose(f: list[int], g: list[int]) -> list[int]:
    """対応表で表現された写像の合成 g ∘ f を返す"""
    dom = range(len(f))  # f の定義域
    return [g[f[x]] for x in dom]


def bin_(x: int, reverse: bool = False) -> list[int]:
    """
    非負整数 x の2進表記を整数のリストとして返す。

    例:
        bin_(6)               => [1, 1, 0]
        bin_(6, reverse=True) => [0, 1, 1]
    """
    s = format(x, "b")
    bits = [int(char) for char in s]
    if reverse:
        return bits[::-1]
    return bits


def compose_pow(f: list[int], m: int) -> list[int]:
    """fのm回合成を返す（計算量: O(N log m) ）"""
    n = len(f)
    id_ = list(range(n))  # 恒等写像

    g = id_
    pow_ = f
    for x in bin_(m, reverse=True):
        if x == 1:
            g = compose(pow_, g)
        pow_ = compose(pow_, pow_)
    return g


N = int(input())
P = read_values(offset=1)


# 2**18 = 262_144 > 2*(10**5) = 200_000
M = 20

lims = compose_pow(P, 2**M)

from collections import Counter

cnts = Counter(lims)

ans = sum(x * (x - 1) // 2 for x in cnts.values())
print(ans)
