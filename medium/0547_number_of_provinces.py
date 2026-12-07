"""547. Number of Provinces — Medium.

https://leetcode.com/problems/number-of-provinces/
Constraints: 1 <= n <= 200; an n-by-n symmetric binary matrix with diagonal 1.
"""


def provinces_straightforward(matrix: list[list[int]]) -> int:
    """Compute transitive closure. O(n^3) time, O(n^2) auxiliary space."""
    n = len(matrix)
    reachable = [row.copy() for row in matrix]
    for intermediate in range(n):
        for source in range(n):
            if reachable[source][intermediate]:
                for destination in range(n):
                    if reachable[intermediate][destination]:
                        reachable[source][destination] = 1
    assigned = [False] * n
    count = 0
    for city in range(n):
        if assigned[city]:
            continue
        count += 1
        for other in range(n):
            if reachable[city][other]:
                assigned[other] = True
    return count


def provinces_optimal(matrix: list[list[int]]) -> int:
    """Iterative DFS over matrix rows. O(n^2) time, O(n) auxiliary space."""
    n = len(matrix)
    visited = [False] * n
    count = 0
    for start in range(n):
        if visited[start]:
            continue
        count += 1
        visited[start] = True
        stack = [start]
        while stack:
            city = stack.pop()
            for neighbor, connected in enumerate(matrix[city]):
                if connected and not visited[neighbor]:
                    # Mark on discovery so each city enters the stack once.
                    visited[neighbor] = True
                    stack.append(neighbor)
    return count


class Solution:
    def findCircleNum(self, isConnected: list[list[int]]) -> int:
        return provinces_optimal(isConnected)


def main() -> None:
    from itertools import combinations
    from random import Random

    def check(matrix, expected=None):
        if expected is None:
            # Independent component-label merging oracle.
            labels = list(range(len(matrix)))
            for a in range(len(matrix)):
                for b in range(a):
                    if matrix[a][b]:
                        old, new = labels[b], labels[a]
                        labels = [new if label == old else label for label in labels]
            expected = len(set(labels))
        original = [row.copy() for row in matrix]
        for solve in (provinces_straightforward, provinces_optimal,
                      Solution().findCircleNum):
            assert solve(matrix) == expected, (solve.__name__, matrix)
            assert matrix == original

    check([[1, 1, 0], [1, 1, 0], [0, 0, 1]], 2)
    check([[1, 0, 0], [0, 1, 0], [0, 0, 1]], 3)
    cases = 0
    for n in range(1, 6):
        pairs = list(combinations(range(n), 2))
        for mask in range(1 << len(pairs)):
            matrix = [[int(a == b) for b in range(n)] for a in range(n)]
            for bit, (a, b) in enumerate(pairs):
                if mask >> bit & 1:
                    matrix[a][b] = matrix[b][a] = 1
            check(matrix)
            cases += 1
    rng = Random(547)
    for _ in range(100):
        n = rng.randint(1, 30)
        matrix = [[int(a == b) for b in range(n)] for a in range(n)]
        for a, b in combinations(range(n), 2):
            matrix[a][b] = matrix[b][a] = int(rng.random() < 0.08)
        check(matrix)
    check([[1] * 200 for _ in range(200)], 1)
    check([[int(a == b) for b in range(200)] for a in range(200)], 200)
    check([[int(abs(a - b) <= 1) for b in range(200)] for a in range(200)], 1)
    print(f'Number of Provinces: {cases} exhaustive graphs, 100 random graphs, and bounds passed.')


if __name__ == '__main__':
    main()
