"""1046. Last Stone Weight — Easy.

https://leetcode.com/problems/last-stone-weight/
Constraints: 1 <= len(stones) <= 30; 1 <= stones[i] <= 1000.
"""
from heapq import heapify, heappop, heappush


def stone_straightforward(stones: list[int]) -> int:
    """Sort before each smash: O(n^2 log n) time, O(n) auxiliary space."""
    remaining = stones.copy()
    while len(remaining) >= 2:
        remaining.sort()
        heaviest = remaining.pop()
        second_heaviest = remaining.pop()
        if heaviest == second_heaviest:
            continue
        difference = heaviest - second_heaviest
        remaining.append(difference)
    if len(remaining) == 0:
        return 0
    return remaining[0]


def stone_optimal(stones: list[int]) -> int:
    """Max-heap via negative weights: O(n log n) time, O(n) space."""
    heap = [-weight for weight in stones]
    heapify(heap)  # Linear-time construction.
    while len(heap) > 1:
        heaviest = -heappop(heap)
        second = -heappop(heap)
        if heaviest != second:
            heappush(heap, -(heaviest - second))
    return -heap[0] if heap else 0


class Solution:
    def lastStoneWeight(self, stones: list[int]) -> int:
        return stone_optimal(stones)


def main() -> None:
    from itertools import combinations_with_replacement
    from random import Random

    def oracle(stones):
        # Independent linear maximum selection, without sorting or a heap.
        work = stones.copy()
        while len(work) > 1:
            first = max(work)
            work.remove(first)
            second = max(work)
            work.remove(second)
            if first > second:
                work.append(first - second)
        return work[0] if work else 0

    def check(stones, expected=None):
        if expected is None:
            expected = oracle(stones)
        original = stones.copy()
        for solve in (stone_straightforward, stone_optimal, Solution().lastStoneWeight):
            result = solve(stones)
            assert result == expected, (solve.__name__, stones, result)
            assert stones == original
            assert 0 <= result <= max(stones)
            assert result % 2 == sum(stones) % 2

    check([2, 7, 4, 1, 8, 1], 1)
    check([1], 1)
    check([2, 2], 0)
    check([10, 1], 9)
    cases = 0
    for length in range(1, 9):
        for values in combinations_with_replacement(range(1, 7), length):
            check(list(values))
            cases += 1
    rng = Random(1046)
    for _ in range(500):
        check([rng.randint(1, 1000) for _ in range(rng.randint(1, 30))])
    check([1000] * 30, 0)
    check([1000] + [1] * 29, 971)
    print(f'Last Stone Weight: {cases} multisets, 500 random cases, and bounds passed.')


if __name__ == '__main__':
    main()
