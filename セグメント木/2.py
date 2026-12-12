# 遅延セグメント木（区間アフィン更新・区間和）
# 区間 [l, r) の各要素を b*x+c に一括更新し、区間和を求める。
# ACL Practice K - Range Affine Range Sum
# https://atcoder.jp/contests/practice2/tasks/practice2_k
# 構築 O(N)、各クエリ O(log N)、木のメモリ O(N)

from sys import stdin

from atcoder.lazysegtree import LazySegTree

MOD = 998244353


# 各区間は (区間和, 要素数) で表す。
def op(left, right):
    """隣り合う区間を結合する。"""
    left_sum, left_size = left
    right_sum, right_size = right
    return (left_sum + right_sum) % MOD, left_size + right_size


def mapping(update, node):
    """区間の各要素に b*x+c を適用する。"""
    b, c = update
    total, size = node
    # 各要素に c を足すので、区間和には c * size を足す。
    return (b * total + c * size) % MOD, size


def composition(new, old):
    """古い更新のあとに新しい更新を適用する写像を返す。"""
    new_b, new_c = new
    old_b, old_c = old
    # new(old(x)) = new_b * (old_b*x + old_c) + new_c
    return new_b * old_b % MOD, (new_b * old_c + new_c) % MOD


def main():
    _, q = map(int, stdin.readline().split())
    values = [(int(value), 1) for value in stdin.readline().split()]
    seg = LazySegTree(
        op=op,
        e=(0, 0),  # 空区間には要素がない。
        mapping=mapping,
        composition=composition,
        id_=(1, 0),  # 何も変えない写像 x -> x。
        v=values,
    )

    for _ in range(q):
        query_type, left, right, *update = map(int, stdin.readline().split())
        # 入力の [left, right) は 0-indexed の半開区間。
        if query_type == 0:
            b, c = update
            seg.apply(left, right, (b, c))
        else:
            total, _ = seg.prod(left, right)
            print(total)


if __name__ == "__main__":
    main()
