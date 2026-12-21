# https://atcoder.jp/contests/abc485/tasks/abc485_d: ABC | ABC | ABC

import sys

input = sys.stdin.readline


def read_values(offset=0, type=list, cast=int):
    """空白区切りの値を1行読み込む"""
    values = (cast(x) - offset if cast is int else cast(x) for x in input().split())
    return type(values)


N = int(input())
S = input().strip()


def is_valid(state):
    """do not contain ABC"""
    return not all(state["A"] >= 1 and state["B"] >= 1 and state["C"] >= 1)


def add_right(state, xs, l, r):
    char = xs[r]
    state[char] += 1
    return state


def remove_left(state, xs, l, r):
    char = xs[l]
    state[char] -= 1
    return state


def l0_():
    state = {
        "A": 0,
        "B": 0,
        "C": 0,
    }
    l0 = 0
    while is_valid(state):
        char = S[l0]
        state[char] += 1
        l0 += 1
    return l0


def r0_():
    state = {
        "A": 0,
        "B": 0,
        "C": 0,
    }
    r0 = N - 1
    while is_valid(state):
        char = S[r0]
        state[char] += 1
        r0 -= 1
    return r0


def left_boundaries(xs, state, add_right, remove_left, is_valid):
    """
    尺取り法で lefts を求める.
    lefts[r]: is_valid() を満たす最小の l
    """
    lefts = [0]
    l = r = 0

    while r < len(xs):
        state = add_right(state, xs, l, r)
        r += 1

        while not is_valid(state):
            state = remove_left(state, xs, l, r)
            l += 1

        lefts.append(l)

    return lefts


def main():
    if any(S.count(char) < 3 for char in "ABC"):
        return 0

    l0 = l0_()
    r0 = r0_()

    T = S[l0 : r0 + 1]

    state = {
        "A": 0,
        "B": 0,
        "C": 0,
    }

    lefts = left_boundaries(T, state, add_right, remove_left, is_valid)

    ans = sum(lefts)
    return ans


print(main())
