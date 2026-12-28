"""785. Is Graph Bipartite? — Medium.
https://leetcode.com/problems/is-graph-bipartite/
Constraints: 1..100 vertices; undirected, no self/parallel edges.
Disconnected graphs are allowed. Both methods preserve the input.
"""
from collections import deque
from itertools import combinations


def straightforward(graph):
    """Build and scan an adjacency matrix: O(n**2) time and space."""
    n = len(graph)
    matrix = [[False] * n for _ in range(n)]
    for node, neighbors in enumerate(graph):
        for neighbor in neighbors:
            matrix[node][neighbor] = True
    colors = [-1] * n
    for start in range(n):
        if colors[start] != -1:
            continue
        colors[start] = 0
        queue = deque([start])
        while queue:
            node = queue.popleft()
            for neighbor in range(n):
                if not matrix[node][neighbor]:
                    continue
                if colors[neighbor] == -1:
                    colors[neighbor] = 1 - colors[node]
                    queue.append(neighbor)
                elif colors[neighbor] == colors[node]:
                    return False
    return True


class Solution:
    def isBipartite(self, graph):
        """Color adjacency lists: O(V+E) time, O(V) extra space."""
        colors = [-1] * len(graph)
        for start in range(len(graph)):
            if colors[start] != -1:
                continue
            colors[start] = 0
            stack = [start]
            while stack:
                node = stack.pop()
                for neighbor in graph[node]:
                    if colors[neighbor] == -1:
                        # Assign on discovery so each vertex is pushed once.
                        colors[neighbor] = colors[node] ^ 1
                        stack.append(neighbor)
                    elif colors[neighbor] == colors[node]:
                        return False
        return True


def main():
    def check(graph, expected):
        before = [row[:] for row in graph]
        assert straightforward(graph) == expected
        assert Solution().isBipartite(graph) == expected
        assert graph == before

    check([[1,2,3],[0,2],[0,1,3],[0,2]], False)
    check([[1,3],[0,2],[1,3],[0,2]], True)
    check([[],[2,3],[1,3],[1,2]], False)
    check([[]], True)
    for n in range(1, 6):
        edges = list(combinations(range(n), 2))
        for mask in range(1 << len(edges)):
            graph = [[] for _ in range(n)]
            selected = [e for i,e in enumerate(edges) if mask >> i & 1]
            for u,v in selected:
                graph[u].append(v)
                graph[v].append(u)
            # Independently try every partition of the vertices.
            expected = any(all(((bits >> u) ^ (bits >> v)) & 1
                               for u,v in selected) for bits in range(1 << n))
            check(graph, expected)
    check([[v for v in range(100) if (u < 50) != (v < 50)] for u in range(100)], True)
    check([[v for v in range(100) if u != v] for u in range(100)], False)
    print('785: examples, all graphs through five vertices, and dense boundaries passed')


if __name__ == '__main__':
    main()
