"""73. Set Matrix Zeroes — Medium.
https://leetcode.com/problems/set-matrix-zeroes/
Constraints: 1..200 rows and columns; signed 32-bit integers.
Both functions mutate the supplied matrix and return None.
"""
from itertools import product


def straightforward(matrix: list[list[int]]) -> None:
    """Record affected rows/columns: O(m*n) time, O(m+n) space."""
    rows = set()
    columns = set()
    for r in range(len(matrix)):
        for c in range(len(matrix[0])):
            if matrix[r][c] == 0:
                rows.add(r)
                columns.add(c)
    # Do not write zeroes until all original zeroes have been recorded.
    for r in range(len(matrix)):
        for c in range(len(matrix[0])):
            if r in rows or c in columns:
                matrix[r][c] = 0


def optimal(matrix: list[list[int]]) -> None:
    """Use the first row/column as markers: O(m*n) time, O(1) space."""
    m, n = len(matrix), len(matrix[0])
    first_row = any(matrix[0][c] == 0 for c in range(n))
    first_column = any(matrix[r][0] == 0 for r in range(m))
    for r in range(1, m):
        for c in range(1, n):
            if matrix[r][c] == 0:
                matrix[r][0] = matrix[0][c] = 0
    for r in range(1, m):
        for c in range(1, n):
            if matrix[r][0] == 0 or matrix[0][c] == 0:
                matrix[r][c] = 0
    # Consume markers before changing their own row or column.
    if first_row:
        for c in range(n):
            matrix[0][c] = 0
    if first_column:
        for r in range(m):
            matrix[r][0] = 0


class Solution:
    def setZeroes(self, matrix: list[list[int]]) -> None:
        optimal(matrix)


def main() -> None:
    def check(source: list[list[int]], expected: list[list[int]]) -> None:
        for solve in (straightforward, optimal, Solution().setZeroes):
            actual = [row[:] for row in source]
            row_ids = [id(row) for row in actual]
            assert solve(actual) is None
            assert actual == expected
            assert [id(row) for row in actual] == row_ids
    check([[1,1,1],[1,0,1],[1,1,1]], [[1,0,1],[0,0,0],[1,0,1]])
    check([[0,1,2,0],[3,4,5,2],[1,3,1,5]], [[0,0,0,0],[0,4,5,0],[0,3,1,0]])
    count = 0
    for m in range(1, 4):
        for n in range(1, 4):
            for cells in product((0, 1), repeat=m*n):
                source = [list(cells[r*n:(r+1)*n]) for r in range(m)]
                # Independent per-cell oracle reads only the original matrix.
                expected = [[0 if 0 in source[r] or any(source[k][c] == 0 for k in range(m))
                             else source[r][c] for c in range(n)] for r in range(m)]
                check(source, expected)
                count += 1
    check([[-2**31, 2**31-1]], [[-2**31, 2**31-1]])
    source = [[1] * 200 for _ in range(200)]
    source[199][199] = 0
    expected = [[0 if r == 199 or c == 199 else 1 for c in range(200)] for r in range(200)]
    check(source, expected)
    print(f'73: {count} exhaustive matrices, examples and boundaries passed')


if __name__ == '__main__':
    main()
