import random
from collections.abc import Callable, Iterable
from copy import deepcopy
from dataclasses import dataclass
from typing import Any, Literal

type Action = Literal["U", "D", "L", "R"]
type Position = tuple[int, int]
type Direction = tuple[int, int]
type Board = list[list[int]]

DIRECTIONS: dict[Action, Direction] = {
    "U": (-1, 0),
    "D": (+1, 0),
    "L": (0, -1),
    "R": (0, +1),
}


H, W = 3, 4
START: Position = (1, 1)
END_TURN = 4


@dataclass
class State:
    board: Board
    position: Position
    score: int
    turn: int = 0


@dataclass
class SearchNode:
    state: State
    path: list[Action]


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
    board = []
    for _ in range(height):
        line = input()
        cells = line.split() if split else line.strip()
        values = (cast(x) - offset if cast is int else cast(x) for x in cells)
        board.append(type(values))
    return board


def is_in_board(position: Position) -> bool:
    x0, x1 = position
    return 0 <= x0 < H and 0 <= x1 < W


def legal_actions(state: State) -> list[Action]:
    x0, x1 = state.position
    return [
        action
        for action, (d0, d1) in DIRECTIONS.items()
        if is_in_board((x0 + d0, x1 + d1))
    ]


def is_done(state: State) -> bool:
    return state.turn == END_TURN


def look_at(state: State, action: Action) -> tuple[Position, int]:
    """action 方向に進んだ時の (position, reward=新たに得る得点) を返す"""
    d0, d1 = DIRECTIONS[action]
    x0, x1 = state.position
    n0, n1 = x0 + d0, x1 + d1

    if not is_in_board((n0, n1)):
        raise ValueError(f"Illegal action {action}")

    reward = state.board[n0][n1]
    return (n0, n1), reward


def look_around(state: State) -> list[tuple[Action, Position, int]]:
    """進行可能な方向の (action, position, reward) のリストを返す"""
    return [(action, *look_at(state, action)) for action in legal_actions(state)]


def get_next_state(state: State, action: Action) -> State:
    """action 方向に進んだ時のゲームの状態を返す"""
    next_board = deepcopy(state.board)

    (n0, n1), reward = look_at(state, action)
    next_position = (n0, n1)
    next_score = state.score + reward
    next_board[n0][n1] = 0
    next_turn = state.turn + 1

    return State(
        board=next_board,
        position=next_position,
        score=next_score,
        turn=next_turn,
    )


def expand(node: SearchNode) -> list[SearchNode]:
    """現在の探索ノードから、1手で到達可能な全ての子ノードを生成する"""
    child_nodes = []
    for action in legal_actions(node.state):
        next_state = get_next_state(node.state, action)
        next_path = node.path + [action]
        child_nodes.append(
            SearchNode(
                state=next_state,
                path=next_path,
            )
        )
    return child_nodes


def select_top_nodes(
    candidates: list[SearchNode],
    n_keep: int,
) -> list[SearchNode]:
    """探索候補から、累積得点の上位 n_keep 個までを降順に返す"""
    sorted_candidates = sorted(
        candidates,
        key=lambda node: node.state.score,
        reverse=True,
    )
    return sorted_candidates[:n_keep]


def play_game(
    state: State,
    choose_next_action: Callable[[State], Action],
) -> SearchNode:
    """指定された行動選択関数でゲームを最後まで進め、最終状態と行動履歴を返す"""
    path = []
    while not is_done(state):
        action = choose_next_action(state)
        state = get_next_state(state, action)
        path.append(action)

    return SearchNode(state, path)


board = read_board(H, cast=int)
initial_state = State(
    board=board,
    position=START,
    score=0,
)


# -------------
# ランダムサーチ


def choose_random_action(state: State) -> Action:
    return random.choice(legal_actions(state))


def play_random_search(
    initial_state: State,
    n_trials: int = 1000,
) -> SearchNode:
    if n_trials <= 0:
        raise ValueError("n_trials must be positive")

    best_score = -float("inf")
    best_node = None

    for _ in range(n_trials):
        node = play_game(initial_state, choose_random_action)

        if best_score < node.state.score:
            best_score = node.state.score
            best_node = node

    return best_node


print("== random search ==")
print(play_random_search(initial_state))
print()

# -------------
# 貪欲法


def choose_greedy_action(state: State) -> Action:
    """
    進行可能な方向の中で、reward が最大な方向の action を返す
    同じrewardの場合は U, D, L, Rの順に方向を選ぶ
    """
    around = look_around(state)
    return max(around, key=lambda x: x[2])[0]


def play_greedy_search(initial_state: State) -> SearchNode:
    return play_game(initial_state, choose_greedy_action)


print("== greedy search ==")
print(play_greedy_search(initial_state))
print()


# -------------
# ビームサーチ


def play_beam_search(
    initial_state: State,
    beam_width: int = 2,
) -> SearchNode:
    if beam_width <= 0:
        raise ValueError("beam_width must be positive")

    initial_node = SearchNode(state=initial_state, path=[])
    beam: list[SearchNode] = [initial_node]

    for _ in range(initial_state.turn, END_TURN):
        candidates = []
        for node in beam:
            child_nodes = expand(node)
            candidates.extend(child_nodes)
        beam = select_top_nodes(candidates=candidates, n_keep=beam_width)

    best_node = beam[0]
    return best_node


print("== beam search ==")
print(1, play_beam_search(initial_state, beam_width=1))
print(2, play_beam_search(initial_state, beam_width=2))
print(3, play_beam_search(initial_state, beam_width=3))
print(4, play_beam_search(initial_state, beam_width=4))
print(5, play_beam_search(initial_state, beam_width=5))
print()
