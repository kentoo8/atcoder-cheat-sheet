# https://atcoder.jp/contests/abc241/tasks/abc241_c
# C - Connect 6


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


DIRECTIONS = {
    "R": (0, 1),
    "D": (1, 0),
    "DR": (1, 1),
    "DL": (1, -1),
}


def get_lines(board, directions=None, min_length=0):
    """
    盤面の横・縦・斜め2方向の全直線をリストとして返す。
    """
    H, W = len(board), len(board[0])
    lines = []

    if directions is None:
        directions = ["R", "D", "DR", "DL"]

    def add_line(x0, x1, d0, d1):
        line = []
        while 0 <= x0 < H and 0 <= x1 < W:
            line.append(board[x0][x1])
            x0 += d0
            x1 += d1
        if len(line) >= min_length:
            lines.append(line)

    # 横 →
    if "R" in directions:
        d0, d1 = DIRECTIONS["R"]
        for x0 in range(H):
            add_line(x0, 0, d0, d1)

    # 縦 ↓
    if "D" in directions:
        d0, d1 = DIRECTIONS["D"]
        for x1 in range(W):
            add_line(0, x1, d0, d1)

    # 斜め ↘
    if "DR" in directions:
        d0, d1 = DIRECTIONS["DR"]
        for x1 in range(W):
            add_line(0, x1, d0, d1)
        for x0 in range(1, H):
            add_line(x0, 0, d0, d1)

    # 斜め ↙
    if "DL" in directions:
        d0, d1 = DIRECTIONS["DL"]
        for x1 in range(W):
            add_line(0, x1, d0, d1)
        for x0 in range(1, H):
            add_line(x0, W - 1, d0, d1)

    return lines


N = int(input())
board = read_board(N)
lines = get_lines(board, min_length=6)


def is_valid(line):
    return any(line[i : i + 6].count("#") >= 4 for i in range(len(line) - 5))


judge = any(is_valid(line) for line in lines)
print("Yes" if judge else "No")
