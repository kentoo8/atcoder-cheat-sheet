# 参照元（コード・スニペット）: https://github.com/kentoo8/atcoder-cheat-sheet

# 左上から右下に行く最短歩数（到達できないなら -1）を返す問題。


def read_values(offset=0, type=list, cast=int):
    """空白区切りの値を1行読み込む"""
    values = (cast(x) - offset if cast is int else cast(x) for x in input().split())
    return type(values)


def read_board(height, offset=0, type=list, cast=str, split=False):
    """
    height 行の盤面を読み込み、各行を type でまとめたリストを返す。

    入力例       呼び出し方
    .#.#        read_board(H)
    0123        read_board(H, cast=int)
    10 20 30    read_board(H, cast=int, split=True)
    a b c       read_board(H, split=True)
    """
    board = []
    for _ in range(height):
        line = input()
        cells = line.split() if split else line.strip()
        values = (cast(x) - offset if cast is int else cast(x) for x in cells)
        board.append(type(values))
    return board


DIRECTIONS = [
    (-1, 0),  # U
    (+1, 0),  # D
    (0, -1),  # L
    (0, +1),  # R
]


H, W = read_values()
A = read_board(H)

B = [[-1] * W for _ in range(H)]  # 左上から各マスまでの最小歩数
goal_h, goal_w = H - 1, W - 1

from collections import deque

queue = deque()
B[0][0] = 0
queue.append((0, 0))


while queue:
    h, w = queue.popleft()

    if (h, w) == (goal_h, goal_w):
        break

    for dh, dw in DIRECTIONS:
        next_h = h + dh
        next_w = w + dw

        if not (0 <= next_h < H and 0 <= next_w < W):
            continue

        if A[next_h][next_w] == "#":
            continue

        if B[next_h][next_w] != -1:
            continue

        B[next_h][next_w] = B[h][w] + 1
        queue.append((next_h, next_w))


# print(B)
ans = B[goal_h][goal_w]

print(ans)
