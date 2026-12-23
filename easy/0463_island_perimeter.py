"""463. Island Perimeter — Easy.
https://leetcode.com/problems/island-perimeter/
Constraints: 1..100 rows/columns, binary cells, one island without lakes.
Both methods also count all land/water boundaries on general binary grids.
"""
from itertools import product


def straightforward(grid: list[list[int]]) -> int:
    """Traverse land, count exposed sides: O(m*n) time and O(m*n) space."""
    m, n = len(grid), len(grid[0])
    visited = set()
    perimeter = 0
    for r in range(m):
        for c in range(n):
            if not grid[r][c] or (r,c) in visited:
                continue
            stack = [(r,c)]
            visited.add((r,c))
            while stack:
                x, y = stack.pop()
                for a, b in ((x-1,y),(x+1,y),(x,y-1),(x,y+1)):
                    if not (0 <= a < m and 0 <= b < n) or grid[a][b] == 0:
                        perimeter += 1
                    elif (a,b) not in visited:
                        visited.add((a,b))
                        stack.append((a,b))
    return perimeter


def optimal(grid: list[list[int]]) -> int:
    """Count cells and shared edges: O(m*n) time, O(1) extra space."""
    perimeter = 0
    for r in range(len(grid)):
        for c in range(len(grid[0])):
            if grid[r][c]:
                perimeter += 4
                # Each shared edge removes two sides; inspect it only once.
                if r > 0 and grid[r-1][c]:
                    perimeter -= 2
                if c > 0 and grid[r][c-1]:
                    perimeter -= 2
    return perimeter


class Solution:
    def islandPerimeter(self, grid: list[list[int]]) -> int:
        return optimal(grid)


def main() -> None:
    def check(grid: list[list[int]], expected: int) -> None:
        before = [row[:] for row in grid]
        assert straightforward(grid) == expected
        assert optimal(grid) == expected
        assert Solution().islandPerimeter(grid) == expected
        assert grid == before
    check([[0,1,0,0],[1,1,1,0],[0,1,0,0],[1,1,0,0]], 16)
    check([[1]], 4)
    check([[1,0]], 4)
    count = 0
    for m in range(1,4):
        for n in range(1,4):
            for cells in product((0,1), repeat=m*n):
                grid = [list(cells[r*n:(r+1)*n]) for r in range(m)]
                # Independent geometry oracle cancels duplicated unit edges.
                edges = set()
                for r in range(m):
                    for c in range(n):
                        if grid[r][c]:
                            for edge in [((r,c),(r,c+1)), ((r+1,c),(r+1,c+1)),
                                         ((r,c),(r+1,c)), ((r,c+1),(r+1,c+1))]:
                                edges.symmetric_difference_update({edge})
                check(grid, len(edges))
                count += 1
    check([[1]*100 for _ in range(100)], 400)
    check([[1]*100], 202)
    print(f'463: {count} exhaustive grids, examples and boundaries passed')


if __name__ == '__main__':
    main()
