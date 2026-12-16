"""931. Minimum Falling Path Sum — Medium.

https://leetcode.com/problems/minimum-falling-path-sum/
Constraints: square matrix of size 1 <= n <= 100; values in [-100,100].
Start anywhere in row zero; each next column differs by at most one.
"""

from itertools import product
from random import Random


def min_falling_straightforward(matrix: list[list[int]]) -> int:
    """Full cost table: O(n^2) time and O(n^2) extra space."""
    size = len(matrix)
    costs = [[0] * size for _ in range(size)]
    for col in range(size):
        costs[0][col] = matrix[0][col]
    for row in range(1, size):
        for col in range(size):
            best_parent = costs[row - 1][col]
            if col > 0:
                best_parent = min(best_parent, costs[row - 1][col - 1])
            if col + 1 < size:
                best_parent = min(best_parent, costs[row - 1][col + 1])
            costs[row][col] = matrix[row][col] + best_parent
    return min(costs[-1])


def min_falling_optimal(matrix: list[list[int]]) -> int:
    """One rolling row with a saved neighbor: O(n^2) time, O(n) space."""
    size = len(matrix)
    costs = matrix[0].copy()
    for row in range(1, size):
        old_left = float('inf')
        for col in range(size):
            old_current = costs[col]
            old_right = costs[col + 1] if col + 1 < size else float('inf')
            # costs[col-1] is already overwritten; old_left preserves its
            # previous-row value. The right neighbor is still untouched.
            costs[col] = matrix[row][col] + min(old_left, old_current, old_right)
            old_left = old_current
    return min(costs)


class Solution:
    def minFallingPathSum(self, matrix: list[list[int]]) -> int:
        return min_falling_optimal(matrix)


def main() -> None:
    cases = [([[2,1,3],[6,5,4],[7,8,9]], 13), ([[-19,57],[-40,-5]], -59),
             ([[100]], 100), ([[-100]], -100), ([[0,0],[0,0]], 0),
             ([[1,100,100],[100,1,100],[100,100,1]], 3)]
    for matrix, expected in cases:
        assert min_falling_straightforward(matrix) == expected
        assert min_falling_optimal(matrix) == expected
        assert Solution().minFallingPathSum(matrix) == expected

    def check(matrix: list[list[int]]) -> None:
        before = [row.copy() for row in matrix]
        # Independent exhaustive path search, with no memoized subproblems.
        def paths(row: int, col: int, total: int) -> list[int]:
            total += matrix[row][col]
            if row == len(matrix) - 1:
                return [total]
            results = []
            for nxt in range(max(0, col - 1), min(len(matrix), col + 2)):
                results.extend(paths(row + 1, nxt, total))
            return results
        expected = min(total for col in range(len(matrix)) for total in paths(0, col, 0))
        assert min_falling_straightforward(matrix) == expected, matrix
        assert min_falling_optimal(matrix) == expected, matrix
        assert matrix == before

    count = 0
    for size in range(1, 4):
        for values in product((-1, 1), repeat=size * size):
            check([list(values[r * size:(r + 1) * size]) for r in range(size)])
            count += 1
    rng = Random(931)
    for _ in range(200):
        size = rng.randint(1, 7)
        check([[rng.randint(-100, 100) for _ in range(size)] for _ in range(size)])
    for value in (-100, 100):
        matrix = [[value] * 100 for _ in range(100)]
        assert min_falling_straightforward(matrix) == value * 100
        assert min_falling_optimal(matrix) == value * 100
    print(f'931: examples, {count} exhaustive matrices, 200 random matrices, and bounds passed')


if __name__ == '__main__':
    main()
