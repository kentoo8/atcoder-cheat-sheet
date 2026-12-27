# オート数字集め迷路（第4章 4.1〜4.3節）
# 3体のキャラクターは、毎ターン隣接する最もポイントの高いマスへ自動で移動する。
# 獲得したポイントと初期配置上のポイントは盤面から消失する。
# ゲーム終了時の合計スコアを最大化する初期配置を探索する。


import math
import random
from collections.abc import Callable, Iterable
from copy import deepcopy
from dataclasses import dataclass
from typing import Any, Literal

type Action = Literal["R", "L", "D", "U"]
type Position = tuple[int, int]
type Direction = tuple[int, int]
type Board = list[list[int]]
type Placement = tuple[Position, ...]

EPS = 1e-8

DIRECTIONS: dict[Action, Direction] = {
    "R": (0, +1),
    "L": (0, -1),
    "D": (+1, 0),
    "U": (-1, 0),
}

N_POSITIONS = 12
END_TURN = 5

random.seed(42)


@dataclass
class BoardState:
    board: Board
    placement: Placement
    score: int
    turn: int = 0


def read_values(
    offset: int = 0,
    type: Callable[[Iterable[Any]], Any] = list,
    cast: Callable[[str], Any] = int,
) -> Any:
    """空白区切りの値を1行読み込む。"""
    values = (cast(x) - offset if cast is int else cast(x) for x in input().split())
    return type(values)


def read_board(
    height: int,
    offset: int = 0,
    type: Callable[[Iterable[Any]], Any] = list,
    cast: Callable[[str], Any] = str,
    split: bool = False,
) -> list[Any]:
    """
    height 行の盤面を読み込み、各行を type でまとめたリストを返す。

    入力例       呼び出し方
    .#.#        read_board(H)
    0123        read_board(H, cast=int)
    10 20 30    read_board(H, cast=int, split=True)
    a b c       read_board(H, split=True)
    """
    if split:
        return [read_values(offset=offset, type=type, cast=cast) for _ in range(height)]

    board = []
    for _ in range(height):
        cells = input().strip()
        values = (cast(x) - offset if cast is int else cast(x) for x in cells)
        board.append(type(values))
    return board


def is_in_board(position: Position) -> bool:
    x0, x1 = position
    return 0 <= x0 < H and 0 <= x1 < W


def get_reward(board: Board, position: Position) -> int:
    """指定位置のリワード(=盤面に書かれている数値)を返す"""
    x0, x1 = position
    return board[x0][x1]


def adjacent_positions(position: Position) -> list[Position]:
    """現在位置から移動できる全ての位置を返す"""
    x0, x1 = position
    adj_positions = []
    for d0, d1 in DIRECTIONS.values():
        adj_position = (x0 + d0, x1 + d1)
        if is_in_board(adj_position):
            adj_positions.append(adj_position)
    return adj_positions


def get_next_position(board: Board, position: Position) -> Position:
    """移動できる位置の中で、一番リワードが高い位置を返す"""
    adj_positions = adjacent_positions(position)
    best_position = max(
        adj_positions,
        key=lambda pos: get_reward(board, pos),
    )
    return best_position


def clear_rewards(board: Board, positions: Iterable[Position]):
    """指定位置のリワードを0に書き換える（破壊的操作）"""
    for x0, x1 in positions:
        board[x0][x1] = 0


def get_initial_state(initial_board: Board, initial_placement: Placement) -> BoardState:
    board = deepcopy(initial_board)
    clear_rewards(board, initial_placement)

    return BoardState(
        board=board,
        placement=initial_placement,
        score=0,
        turn=0,
    )


def is_done(state: BoardState) -> bool:
    return state.turn >= END_TURN


def get_next_state(state: BoardState) -> BoardState:
    if is_done(state):
        raise ValueError("ゲームは既に終了しています")

    next_placement = tuple(
        get_next_position(state.board, pos) for pos in state.placement
    )
    # 同じ位置にあるリワードは1回だけ計上する
    reward = sum(get_reward(state.board, pos) for pos in set(next_placement))

    next_state = deepcopy(state)
    next_state.placement = next_placement
    next_state.score += reward
    next_state.turn += 1

    clear_rewards(next_state.board, next_state.placement)
    return next_state


def evaluate(state: BoardState) -> int:
    while not is_done(state):
        state = get_next_state(state)
    return state.score


def get_random_position() -> Position:
    return random.choice(ALL_POSITIONS)


def get_random_placement(n_positions: int) -> Placement:
    return tuple(random.sample(ALL_POSITIONS, n_positions))


def get_neighbor_placement(placement: Placement) -> Placement:
    """1キャラクターをランダムな位置に移動（動かないケースも含む）した配置を返す"""
    another_position = get_random_position()
    idx_to_replace = random.randrange(len(placement))
    return tuple(
        another_position if idx == idx_to_replace else position
        for idx, position in enumerate(placement)
    )


H, W = read_values()
ALL_POSITIONS = tuple((x0, x1) for x0 in range(H) for x1 in range(W))

initial_board = read_board(H, cast=int)


# -------------
# ランダムサーチ
def play_random_search(
    n_trials: int = 1000,
    print_score_update: bool = False,
):
    best_score = -float("inf")
    best_initial_placement = None

    for _ in range(n_trials):
        initial_placement = get_random_placement(n_positions=N_POSITIONS)
        state = get_initial_state(initial_board, initial_placement)
        score = evaluate(state)

        if score > best_score:
            best_score = score
            best_initial_placement = initial_placement
            if print_score_update:
                print(f"Score updated! {best_score}")
    return best_score, best_initial_placement


# print(play_random_search(n_trials=1))  # (79, ((4, 0), (0, 3), (0, 0)))
# print(play_random_search(n_trials=10))  # (77, ((1, 2), (0, 4), (4, 3)))
# print(play_random_search(n_trials=100))  # (91, ((2, 4), (1, 4), (2, 3)))
# print(play_random_search(n_trials=1000))  # (95, ((1, 2), (1, 4), (3, 0)))
# print(play_random_search(n_trials=10000))  # (96, ((1, 4), (3, 0), (2, 3)))
# print(play_random_search(n_trials=100000))  # (96, ((1, 4), (2, 3), (3, 4)))


# -------------
# 山登り法
def play_hill_climb(
    n_steps: int = 1000,
    min_score_diff: int = +1,  # このスコア以上に1ステップで変化したら採用する. マイナスの場合は悪化を受け入れる.
    print_score_update: bool = False,
):
    placement = get_random_placement(n_positions=N_POSITIONS)
    state = get_initial_state(initial_board, placement)
    score = evaluate(state)

    best_placement = placement
    best_score = score

    for _ in range(n_steps):
        neighbor_placement = get_neighbor_placement(placement)
        neighbor_state = get_initial_state(initial_board, neighbor_placement)
        neighbor_score = evaluate(neighbor_state)
        score_diff = neighbor_score - score

        if score_diff >= min_score_diff:
            placement, score = neighbor_placement, neighbor_score

            if score > best_score:
                best_placement, best_score = placement, score
                if print_score_update:
                    print(f"Score updated! {best_score}")
    return best_score, best_placement


# print("\n■山登り法")
# for min_score_diff in (+1, 0, -1, -3, -5, -10):
#     print(f"=== {min_score_diff=}, {(H, W)=}, {N_POSITIONS=}, {END_TURN=}===")
#     print(play_hill_climb(1, min_score_diff))
#     print(play_hill_climb(10, min_score_diff))
#     print(play_hill_climb(100, min_score_diff))
#     print(play_hill_climb(1000, min_score_diff))
#     print(play_hill_climb(10000, min_score_diff))
#     print(play_hill_climb(100000, min_score_diff))
#     print()


# 焼きなまし法
def _temperature_log(
    step: int,
    n_steps: int,
    c: float = 1.0,
) -> float:
    return c / math.log(2 + step)


def _temperature_linear(
    step: int,
    n_steps: int,
    T_start: float = 10.0,
    T_end: float = 1.0,
) -> float:
    return T_start + (T_end - T_start) * (step / n_steps)


def _accept_step(score_diff: int, temperature: float = 1.0) -> bool:
    if score_diff > 0:
        return True

    p = math.exp(score_diff / (temperature + EPS))
    return random.uniform(0, 1) < p


def play_anealing(
    n_steps: int = 1000,
    temperature_fn: Callable[..., float] = _temperature_log,
    *temperature_args: float,
    print_score_update: bool = False,
):
    placement = get_random_placement(n_positions=N_POSITIONS)
    state = get_initial_state(initial_board, placement)
    score = evaluate(state)

    best_placement = placement
    best_score = score

    for step in range(n_steps):
        neighbor_placement = get_neighbor_placement(placement)
        neighbor_state = get_initial_state(initial_board, neighbor_placement)
        neighbor_score = evaluate(neighbor_state)

        score_diff = neighbor_score - score
        temperature = temperature_fn(step, n_steps, *temperature_args)

        if _accept_step(score_diff, temperature):
            placement, score = neighbor_placement, neighbor_score

            if score > best_score:
                best_placement, best_score = placement, score
                if print_score_update:
                    print(f"Score updated! {best_score}")
    return best_score, best_placement


N_STEPS_LIST = (1, 10, 100, 1000, 10000, 100000)


print("\n■焼きなまし法（対数冷却）")
for c in (1.0, 3.0, 5.0, 10.0, 100.0):
    print(f"=== {c=}, {(H, W)=}, {N_POSITIONS=}, {END_TURN=} ===")
    for n_steps in N_STEPS_LIST:
        print(play_anealing(n_steps, _temperature_log, c))
    print()


print("\n■焼きなまし法（線形冷却）")
for T_start, T_end in (
    (3.0, 0.1),
    (5.0, 0.1),
    (10.0, 0.1),
    (10.0, 1.0),
    (20.0, 1.0),
):
    print(f"=== {T_start=}, {T_end=}, {(H, W)=}, {N_POSITIONS=}, {END_TURN=} ===")
    for n_steps in N_STEPS_LIST:
        print(play_anealing(n_steps, _temperature_linear, T_start, T_end))
    print()
