"""77. Combinations — Medium.

https://leetcode.com/problems/combinations/
Constraints: 1 <= n <= 20 and 1 <= k <= n. Choose k distinct integers from 1..n.
The order of combinations does not matter; each combination appears once.
"""


def combine_straightforward(n: int, k: int) -> list[list[int]]:
    """Enumerate subsets via masks. O(n*2^n) time, O(n) auxiliary space.

    Output occupies O(k*C(n,k)) space. This baseline also visits wrong sizes.
    """
    result: list[list[int]] = []
    for mask in range(1 << n):
        selected: list[int] = []
        count = 0
        for position in range(n):
            if mask & (1 << position):
                selected.append(position + 1)
                count += 1
        if count == k:
            result.append(selected)
    return result


def combine_optimal(n: int, k: int) -> list[list[int]]:
    """Pruned backtracking. O(k*C(n,k)) time, O(k) auxiliary space.

    Output occupies O(k*C(n,k)) space. Every explored prefix can be completed.
    """
    result: list[list[int]] = []
    path: list[int] = []

    def visit(start: int) -> None:
        needed = k - len(path)
        if needed == 0:
            result.append(path.copy())
            return
        # After choosing value, at least needed-1 larger values must remain.
        last_start = n - needed + 1
        for value in range(start, last_start + 1):
            path.append(value)
            visit(value + 1)  # Increasing order prevents all permutations.
            path.pop()

    visit(1)
    return result


class Solution:
    def combine(self, n: int, k: int) -> list[list[int]]:
        return combine_optimal(n, k)


def main() -> None:
    from itertools import combinations
    from math import comb

    solvers = (combine_straightforward, combine_optimal, Solution().combine)

    def check(n, k, methods=solvers):
        expected = set(combinations(range(1, n + 1), k))
        for solve in methods:
            result = solve(n, k)
            actual = [tuple(row) for row in result]
            assert len(actual) == len(set(actual)) == comb(n, k)
            assert set(actual) == expected, (solve.__name__, n, k)
            assert len({id(row) for row in result}) == len(result), "Aliased rows"

    for n in range(1, 11):
        for k in range(1, n + 1):
            check(n, k)
    assert {tuple(row) for row in Solution().combine(4, 2)} == {
        (1, 2), (1, 3), (1, 4), (2, 3), (2, 4), (3, 4)}
    assert Solution().combine(1, 1) == [[1]]
    # The baseline scans a million masks at n=20; execute it once at the bound.
    check(20, 20)
    # Verify every remaining allowed (n,k) with the scalable implementation.
    fast = (combine_optimal, Solution().combine)
    for n in range(11, 21):
        for k in range(1, n + 1):
            check(n, k, fast)
    print("Combinations: all 210 (n,k) pairs passed; both approaches checked at n=20.")


if __name__ == '__main__':
    main()
