"""240. Search a 2D Matrix II — Medium.
https://leetcode.com/problems/search-a-2d-matrix-ii/
Constraints: 1..300 rows/columns; values and target in [-10^9, 10^9].
Rows and columns are sorted in ascending order.
"""
from itertools import product
from random import Random


def straightforward(matrix: list[list[int]], target: int) -> bool:
    """Scan every cell: O(m*n) time and O(1) extra space."""
    for row in range(len(matrix)):
        for column in range(len(matrix[row])):
            value = matrix[row][column]
            if value == target:
                return True
    return False


def optimal(matrix: list[list[int]], target: int) -> bool:
    """Staircase search: O(m+n) time, O(1) space; optimal for square matrices."""
    row, column = 0, len(matrix[0]) - 1
    while row < len(matrix) and column >= 0:
        value = matrix[row][column]
        if value == target:
            return True
        if value > target:
            # Everything below this cell is also too large.
            column -= 1
        else:
            # Everything to its left is also too small.
            row += 1
    return False


class Solution:
    def searchMatrix(self, matrix: list[list[int]], target: int) -> bool:
        return optimal(matrix, target)


def main() -> None:
    def check(matrix: list[list[int]], target: int, expected: bool) -> None:
        before = [row[:] for row in matrix]
        assert straightforward(matrix, target) == expected
        assert optimal(matrix, target) == expected
        assert Solution().searchMatrix(matrix, target) == expected
        assert matrix == before
    example = [[1,4,7,11,15],[2,5,8,12,19],[3,6,9,16,22],
               [10,13,14,17,24],[18,21,23,26,30]]
    check(example, 5, True)
    check(example, 20, False)
    count = 0
    for m, n in ((1,1), (1,4), (4,1), (2,2), (2,3), (3,2)):
        for cells in product((-1, 0, 1), repeat=m*n):
            matrix = [list(cells[r*n:(r+1)*n]) for r in range(m)]
            if any(matrix[r][c] > matrix[r][c+1] for r in range(m) for c in range(n-1)):
                continue
            if any(matrix[r][c] > matrix[r+1][c] for r in range(m-1) for c in range(n)):
                continue
            for target in range(-2, 3):
                check(matrix, target, target in cells)
                count += 1
    rng = Random(240)
    for _ in range(200):
        m, n = rng.randint(1,20), rng.randint(1,20)
        matrix = [[0]*n for _ in range(m)]
        for r in range(m):
            for c in range(n):
                matrix[r][c] = max(matrix[r-1][c] if r else -100,
                                   matrix[r][c-1] if c else -100) + rng.randrange(4)
        target = rng.randint(-110, 30)
        check(matrix, target, any(target in row for row in matrix))
    check([[-10**9, 10**9]], 10**9, True)
    large = [[r*300+c for c in range(300)] for r in range(300)]
    check(large, 89999, True)
    check(large, 90000, False)
    print(f'240: {count} exhaustive searches, 200 random matrices and boundaries passed')


if __name__ == '__main__':
    main()
