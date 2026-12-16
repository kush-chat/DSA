"""120. Triangle — Medium.

https://leetcode.com/problems/triangle/
Constraints: 1 <= rows <= 200; row r has r+1 entries; values in [-10000,10000].
Move from column c to c or c+1 in the following row. Inputs are preserved.
"""

from itertools import product
from random import Random


def minimum_total_straightforward(triangle: list[list[int]]) -> int:
    """Full top-down cost table: O(n^2) time and O(n^2) extra space."""
    costs = [[0] * len(row) for row in triangle]
    costs[0][0] = triangle[0][0]
    for row in range(1, len(triangle)):
        for col in range(row + 1):
            if col == 0:
                parent_cost = costs[row - 1][0]
            elif col == row:
                parent_cost = costs[row - 1][col - 1]
            else:
                parent_cost = min(costs[row - 1][col - 1], costs[row - 1][col])
            costs[row][col] = triangle[row][col] + parent_cost
    return min(costs[-1])


def minimum_total_optimal(triangle: list[list[int]]) -> int:
    """Bottom-up rolling row: O(n^2) time and O(n) extra space."""
    costs = triangle[-1].copy()
    for row in range(len(triangle) - 2, -1, -1):
        for col in range(row + 1):
            # Left-to-right updates leave both required children untouched.
            costs[col] = triangle[row][col] + min(costs[col], costs[col + 1])
    return costs[0]


class Solution:
    def minimumTotal(self, triangle: list[list[int]]) -> int:
        return minimum_total_optimal(triangle)


def main() -> None:
    cases = [([[2],[3,4],[6,5,7],[4,1,8,3]], 11), ([[-10]], -10),
             ([[0],[0,0]], 0), ([[1],[-2,3],[4,-5,6]], -6)]
    for triangle, expected in cases:
        assert minimum_total_straightforward(triangle) == expected
        assert minimum_total_optimal(triangle) == expected
        assert Solution().minimumTotal(triangle) == expected

    def check(triangle: list[list[int]]) -> None:
        before = [row.copy() for row in triangle]
        # Enumerate every path as a sequence of left/right choices.
        totals = []
        for moves in product((0, 1), repeat=len(triangle) - 1):
            col = 0
            total = triangle[0][0]
            for row, move in enumerate(moves, 1):
                col += move
                total += triangle[row][col]
            totals.append(total)
        expected = min(totals)
        assert minimum_total_straightforward(triangle) == expected, triangle
        assert minimum_total_optimal(triangle) == expected, triangle
        assert triangle == before

    count = 0
    for size in range(1, 4):
        for values in product((-1, 0, 1), repeat=size * (size + 1) // 2):
            triangle = [list(values[r * (r + 1) // 2:(r + 1) * (r + 2) // 2])
                        for r in range(size)]
            check(triangle)
            count += 1
    rng = Random(120)
    for _ in range(200):
        check([[rng.randint(-10000, 10000) for _ in range(r + 1)]
               for r in range(rng.randint(1, 9))])
    for value in (-10000, 10000):
        triangle = [[value] * (r + 1) for r in range(200)]
        assert minimum_total_straightforward(triangle) == value * 200
        assert minimum_total_optimal(triangle) == value * 200
    print(f'120: examples, {count} exhaustive triangles, 200 random triangles, and bounds passed')


if __name__ == '__main__':
    main()
