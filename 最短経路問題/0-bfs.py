import sys
from collections import deque


def bfs_shortest_distances(graph, start_vertex):
    """
    重みなしグラフについて、BFS（幅優先探索）を用いて
    start_vertex から各頂点への最短距離のリストを返す。

    graph[u] は頂点 u から出る辺の行き先 v のリスト。
    有向グラフ・無向グラフの両方に対応。
    到達不可能な頂点の距離は float("inf")。

    計算量: O(V + E)
    """
    n_vertices = len(graph)

    queue = deque([start_vertex])

    INF = float("inf")
    dists = [INF] * n_vertices
    dists[start_vertex] = 0

    while queue:
        v = queue.popleft()

        for next_v in graph[v]:
            if dists[next_v] == INF:
                dists[next_v] = dists[v] + 1
                queue.append(next_v)

    return dists


def main():
    # 先頭行は頂点数と辺数。続く各行は有向辺 u v（頂点は 0 始まり）。
    n_vertices, n_edges = map(int, sys.stdin.readline().split())
    graph = [[] for _ in range(n_vertices)]

    for _ in range(n_edges):
        u, v = map(int, sys.stdin.readline().split())
        graph[u].append(v)

    start = 0
    goal = n_vertices - 1
    dists = bfs_shortest_distances(graph, start)
    print(dists[goal])


if __name__ == "__main__":
    main()
