def detect_cycle(start, next_state):
    """状態遷移を非周期部分と周期部分に分解する。

    状態遷移は決定的であり、いずれ同じ状態に戻ることを仮定する。
    状態はハッシュ可能でなければならない。

    例:
        0 -> 1 -> 2 -> 3 -> 4 -> 2 -> ...

        A = [1, 2, 3, 4, 2]
        prefix, cycle = detect_cycle(0, lambda x: A[x])

        prefix == [0, 1]
        cycle == [2, 3, 4]

    計算量:
        時間・空間ともに O(μ + λ)
        μ: 非周期部分の長さ
        λ: 周期部分の長さ
    """
    seen = {}
    history = []
    state = start

    while state not in seen:
        seen[state] = len(history)
        history.append(state)
        state = next_state(state)

    i = seen[state]
    return history[:i], history[i:]


def get_state(k, prefix, cycle):
    """初期状態から k 回遷移した後の状態を返す（k >= 0）。

    例:
        prefix = [0, 1]
        cycle = [2, 3, 4]

        get_state(0, prefix, cycle)   # 0
        get_state(2, prefix, cycle)   # 2
        get_state(5, prefix, cycle)   # 2
        get_state(10, prefix, cycle)  # 4

    計算量: O(1)
    """
    if k < len(prefix):
        return prefix[k]

    return cycle[(k - len(prefix)) % len(cycle)]
