# https://atcoder.jp/contests/typical-algorithm/tasks/typical_algorithm_d
import sys
from heapq import heappop, heappush

input = sys.stdin.readline


def read_values(offset=0, type=list, cast=int):
    """空白区切りの値を1行読み込む"""
    values = (cast(x) - offset if cast is int else cast(x) for x in input().split())
    return type(values)


def dijkstra_shortest_distances(graph, start_vertex):
    """
    非負整数の重み付きグラフについて、start_vertex から各頂点への最短距離のリストを返す。

    graph[u] は頂点uから出る辺の
            (距離 dist, 行き先 v) のリスト。

    計算量: O(V + E log(E + 1))
    """
    n_vertices = len(graph)

    heap = []
    heappush(heap, (0, start_vertex))

    INF = float("inf")
    dists = [INF] * n_vertices
    dists[start_vertex] = 0

    while heap:
        dist, v = heappop(heap)
        nbds = graph[v]

        # すでにもっと短い経路が見つかっているなら、
        # このヒープ要素は古いので捨てる
        if dist > dists[v]:
            continue

        for next_dist, next_v in nbds:
            if dists[next_v] > dist + next_dist:
                dists[next_v] = dist + next_dist
                heappush(heap, (dist + next_dist, next_v))

    return dists


n_vertices, n_edges = read_values()

graph = [[] for _ in range(n_vertices)]

for _ in range(n_edges):
    u, v, dist = read_values()
    graph[u].append((dist, v))


start = 0
goal = n_vertices - 1

dists = dijkstra_shortest_distances(graph, start)
ans = dists[goal]
print(ans)
