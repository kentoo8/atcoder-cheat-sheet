# 一点加算と区間和（Point Add Range Sum）
# https://judge.yosupo.jp/problem/point_add_range_sum
# 構築 O(N)、各クエリ O(log N)、木のメモリ O(N)

from operator import add
from sys import stdin

from atcoder.segtree import SegTree


def main():
    _, q = map(int, stdin.readline().split())
    values = list(map(int, stdin.readline().split()))

    # 区間同士は加算で結合する。空区間の和（単位元）は 0。
    seg = SegTree(op=add, e=0, v=values)

    for _ in range(q):
        query_type, x, y = map(int, stdin.readline().split())
        if query_type == 0:
            # 0 p x: 位置 p の値に x を加える。set は値を代入する。
            position, delta = x, y
            seg.set(position, seg.get(position) + delta)
        else:
            # 1 l r: 0-indexed の半開区間 [l, r) の和を求める。
            left, right = x, y
            print(seg.prod(left, right))


if __name__ == "__main__":
    main()
