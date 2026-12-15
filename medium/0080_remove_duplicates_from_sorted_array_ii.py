"""80. Remove Duplicates from Sorted Array II — Medium.

https://leetcode.com/problems/remove-duplicates-from-sorted-array-ii/
Constraints: 1 <= n <= 30,000; values in [-10000, 10000], sorted.
Keep at most 2 occurrence(s) of each value; return the retained prefix length.
"""

from __future__ import annotations

from collections import Counter
from itertools import combinations_with_replacement
from random import Random


def remove_straightforward(nums: list[int]) -> int:
    """Delete excess occurrences by shifting: O(n^2) time, O(1) space.

    Keep the physical list length unchanged; only its active prefix matters.
    """
    active = len(nums)
    index = 0
    run_length = 0
    previous = None
    while index < active:
        value = nums[index]
        if value == previous:
            run_length += 1
        else:
            previous = value
            run_length = 1
        if run_length > 2:
            # Close this gap manually without allocating a slice or new list.
            for position in range(index, active - 1):
                nums[position] = nums[position + 1]
            active -= 1
            # The next unprocessed value has moved into this same index.
        else:
            index += 1
    return active


def remove_optimal(nums: list[int]) -> int:
    """Compact with read/write positions: O(n) time, O(1) extra space."""
    write = 0
    for read in range(len(nums)):
        value = nums[read]
        # The retained prefix is sorted. Comparing 2 position(s) back
        # detects whether accepting this value would exceed the allowed count.
        if write < 2 or nums[write - 2] != value:
            nums[write] = value
            write += 1
        # write never overtakes read, so unread input remains intact.
    return write


class Solution:
    def removeDuplicates(self, nums: list[int]) -> int:
        return remove_optimal(nums)


def main() -> None:
    examples = [([1,1,1,2,2,3], [1,1,2,2,3]), ([0,0,1,1,1,1,2,3,3], [0,0,1,1,2,3,3])]
    examples += [([0], [0]), ([-1,-1,-1], [-1, -1]),
                 ([-2,0,2], [-2,0,2])]

    def check(original: list[int], expected: list[int] | None = None) -> None:
        if expected is None:
            counts = Counter(original)
            expected = [value for value in sorted(counts)
                        for _ in range(min(2, counts[value]))]
        for solve in (remove_straightforward, remove_optimal,
                      Solution().removeDuplicates):
            nums = original.copy()
            alias = nums
            size = len(nums)
            k = solve(nums)
            assert k == len(expected), (original, k, expected)
            assert alias[:k] == expected, (original, alias[:k], expected)
            assert len(nums) == size
            # The suffix is intentionally unspecified by the problem.

    for original, expected in examples:
        check(original, expected)
    count = 0
    for size in range(1, 10):
        for values in combinations_with_replacement((-2,-1,0,1,2), size):
            check(list(values))
            count += 1
    rng = Random(80)
    for _ in range(200):
        check(sorted(rng.randint(-10000, 10000)
                     for _ in range(rng.randint(1, 100))))
    for original in ([10000] * 30_000,
                     sorted((i % 201) - 100 for i in range(30_000))):
        counts = Counter(original)
        expected = [value for value in sorted(counts)
                    for _ in range(min(2, counts[value]))]
        nums = original.copy()
        k = remove_optimal(nums)
        assert k == len(expected) and nums[:k] == expected
    print('80: examples,', count, 'exhaustive sorted arrays, 200 random arrays, and bounds passed')


if __name__ == '__main__':
    main()
