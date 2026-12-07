"""1971. Find if Path Exists in Graph — Easy.

https://leetcode.com/problems/find-if-path-exists-in-graph/
Constraints: 1 <= n <= 200000; 0 <= len(edges) <= 200000; vertices in 0..n-1.
Edges are undirected, unique, and have distinct endpoints; query vertices are valid.
"""


def path_straightforward(n: int, edges: list[list[int]], source: int,
                         destination: int) -> bool:
    """Repeatedly scan edges. O(n*(m+1)) time, O(n) auxiliary space."""
    reached = [False] * n
    reached[source] = True
    if source == destination:
        return True
    changed = True
    while changed:
        changed = False
        for left, right in edges:
            if reached[left] and not reached[right]:
                reached[right] = True
                changed = True
            if reached[right] and not reached[left]:
                reached[left] = True
                changed = True
        if reached[destination]:
            return True
    # A full pass with no changes means the source component is complete.
    return False


def path_optimal(n: int, edges: list[list[int]], source: int,
                 destination: int) -> bool:
    """Adjacency-list DFS: O(n+m) time and auxiliary space."""
    if source == destination:
        return True
    neighbors = [[] for _ in range(n)]
    for left, right in edges:
        neighbors[left].append(right)
        neighbors[right].append(left)
    visited = [False] * n
    visited[source] = True
    stack = [source]
    while stack:
        vertex = stack.pop()
        for neighbor in neighbors[vertex]:
            if neighbor == destination:
                return True
            if not visited[neighbor]:
                visited[neighbor] = True
                stack.append(neighbor)
    return False


class Solution:
    def validPath(self, n: int, edges: list[list[int]], source: int,
                  destination: int) -> bool:
        return path_optimal(n, edges, source, destination)


def main() -> None:
    from itertools import combinations
    from random import Random

    def check(n, edges, source, destination, expected):
        original = [edge.copy() for edge in edges]
        for solve in (path_straightforward, path_optimal, Solution().validPath):
            assert solve(n, edges, source, destination) is expected, (
                solve.__name__, n, source, destination)
            assert edges == original

    def check_graph(n, edges):
        # Floyd-Warshall is an independent all-pairs reachability oracle.
        reach = [[a == b for b in range(n)] for a in range(n)]
        for a, b in edges:
            reach[a][b] = reach[b][a] = True
        for k in range(n):
            for a in range(n):
                for b in range(n):
                    reach[a][b] |= reach[a][k] and reach[k][b]
        for a in range(n):
            for b in range(n):
                check(n, edges, a, b, reach[a][b])

    check(3, [[0, 1], [1, 2], [2, 0]], 0, 2, True)
    check(6, [[0, 1], [0, 2], [3, 5], [5, 4], [4, 3]], 0, 5, False)
    cases = 0
    for n in range(1, 6):
        pairs = list(combinations(range(n), 2))
        for mask in range(1 << len(pairs)):
            edges = [list(pair) for bit, pair in enumerate(pairs) if mask >> bit & 1]
            check_graph(n, edges)
            cases += n * n
    rng = Random(1971)
    for _ in range(50):
        n = rng.randint(1, 12)
        edges = [list(pair) for pair in combinations(range(n), 2)
                 if rng.random() < 0.2]
        rng.shuffle(edges)
        check_graph(n, edges)
    # Reversed edges force the baseline to make many passes on a small chain.
    check(100, [[i, i + 1] for i in reversed(range(99))], 0, 99, True)
    # Ordered chain tests maximum vertex count with both implementations.
    chain = [[i, i + 1] for i in range(199999)]
    check(200000, chain, 0, 199999, True)
    check(200000, chain + [[0, 199999]], 0, 199999, True)
    check(200000, [], 0, 199999, False)
    check(1, [], 0, 0, True)
    print(f'Find if Path Exists: {cases} exhaustive queries, 50 random graphs, and bounds passed.')


if __name__ == '__main__':
    main()
