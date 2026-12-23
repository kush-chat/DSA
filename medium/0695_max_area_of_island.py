"""695. Max Area of Island — Medium.
https://leetcode.com/problems/max-area-of-island/
Constraints: 1..50 rows and columns; binary cells. Four-way connectivity.
Both implementations preserve the input.
"""
from itertools import product


def straightforward(grid: list[list[int]]) -> int:
    """Explore from every land cell: O((m*n)^2) time, O(m*n) space."""
    m, n = len(grid), len(grid[0])
    largest = 0
    for r in range(m):
        for c in range(n):
            if grid[r][c] == 0:
                continue
            visited = {(r,c)}
            stack = [(r,c)]
            while stack:
                x, y = stack.pop()
                for a, b in ((x-1,y),(x+1,y),(x,y-1),(x,y+1)):
                    if 0 <= a < m and 0 <= b < n and grid[a][b] and (a,b) not in visited:
                        visited.add((a,b))
                        stack.append((a,b))
            largest = max(largest, len(visited))
    return largest


def optimal(grid: list[list[int]]) -> int:
    """Visit each cell once: O(m*n) time and O(m*n) space."""
    m, n = len(grid), len(grid[0])
    visited = set()
    largest = 0
    for r in range(m):
        for c in range(n):
            if not grid[r][c] or (r,c) in visited:
                continue
            visited.add((r,c))
            stack = [(r,c)]
            area = 0
            while stack:
                x, y = stack.pop()
                area += 1
                for a, b in ((x-1,y),(x+1,y),(x,y-1),(x,y+1)):
                    if 0 <= a < m and 0 <= b < n and grid[a][b] and (a,b) not in visited:
                        visited.add((a,b))  # Mark when queued, preventing duplicates.
                        stack.append((a,b))
            largest = max(largest, area)
    return largest


class Solution:
    def maxAreaOfIsland(self, grid: list[list[int]]) -> int:
        return optimal(grid)


def main() -> None:
    def check(grid: list[list[int]], expected: int) -> None:
        before = [row[:] for row in grid]
        assert straightforward(grid) == expected
        assert optimal(grid) == expected
        assert Solution().maxAreaOfIsland(grid) == expected
        assert grid == before
    example = [[0,0,1,0,0,0,0,1,0,0,0,0,0],[0,0,0,0,0,0,0,1,1,1,0,0,0],
               [0,1,1,0,1,0,0,0,0,0,0,0,0],[0,1,0,0,1,1,0,0,1,0,1,0,0],
               [0,1,0,0,1,1,0,0,1,1,1,0,0],[0,0,0,0,0,0,0,0,0,0,1,0,0],
               [0,0,0,0,0,0,0,1,1,1,0,0,0],[0,0,0,0,0,0,0,1,1,0,0,0,0]]
    check(example, 6)
    check([[0]*8], 0)
    count = 0
    for m in range(1,4):
        for n in range(1,4):
            for cells in product((0,1), repeat=m*n):
                grid = [list(cells[r*n:(r+1)*n]) for r in range(m)]
                # Independent component oracle merges sets of adjacent cells.
                groups = [{(r,c)} for r in range(m) for c in range(n) if grid[r][c]]
                changed = True
                while changed:
                    changed = False
                    for i in range(len(groups)):
                        for j in range(i+1,len(groups)):
                            if any(abs(a-c)+abs(b-d) == 1 for a,b in groups[i] for c,d in groups[j]):
                                groups[i] |= groups.pop(j)
                                changed = True
                                break
                        if changed:
                            break
                check(grid, max(map(len,groups), default=0))
                count += 1
    check([[1]*50 for _ in range(50)], 2500)
    check([[0]*50 for _ in range(50)], 0)
    print(f'695: {count} exhaustive grids, examples and boundaries passed')


if __name__ == '__main__':
    main()
