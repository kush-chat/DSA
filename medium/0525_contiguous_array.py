"""525. Contiguous Array — Medium.

https://leetcode.com/problems/contiguous-array/
Constraints: 1 <= len(nums) <= 100,000; each element is 0 or 1.
Find the longest contiguous segment with equally many zeros and ones.
"""

from itertools import product
from random import Random


def longest_balanced_straightforward(nums: list[int]) -> int:
    """Count zeros and ones for every segment: O(n^2) time, O(1) space."""
    longest = 0
    for start in range(len(nums)):
        zeros = 0
        ones = 0
        for end in range(start, len(nums)):
            if nums[end] == 0:
                zeros += 1
            else:
                ones += 1
            if zeros == ones:
                length = end - start + 1
                if length > longest:
                    longest = length
    return longest


def longest_balanced_optimal(nums: list[int]) -> int:
    """Earliest prefix balance: O(n) expected time, O(n) extra space."""
    # Zero contributes -1 and one contributes +1. Equal prefix balances
    # enclose a segment of sum zero, hence equal counts of the two values.
    first_seen = {0: -1}
    balance = 0
    longest = 0
    for index, value in enumerate(nums):
        balance += 1 if value == 1 else -1
        if balance in first_seen:
            longest = max(longest, index - first_seen[balance])
        else:
            # Keep the earliest occurrence to maximize future distances.
            first_seen[balance] = index
    return longest


class Solution:
    def findMaxLength(self, nums: list[int]) -> int:
        return longest_balanced_optimal(nums)


def main() -> None:
    cases = [([0, 1], 2), ([0, 1, 0], 2),
             ([0, 1, 1, 1, 1, 1, 0, 0, 0], 6),
             ([0], 0), ([1], 0), ([1, 1, 1], 0),
             ([0, 0, 1, 1], 4), ([0, 1, 0, 1, 0, 1], 6)]
    for nums, expected in cases:
        assert longest_balanced_straightforward(nums) == expected
        assert longest_balanced_optimal(nums) == expected
        assert Solution().findMaxLength(nums) == expected

    def check(nums: list[int]) -> None:
        original = nums.copy()
        # Slice/count oracle is independent of the running balance algorithm.
        expected = max([0] + [end - start
                       for start in range(len(nums))
                       for end in range(start + 2, len(nums) + 1, 2)
                       if nums[start:end].count(1) * 2 == end - start])
        assert longest_balanced_straightforward(nums) == expected, nums
        assert longest_balanced_optimal(nums) == expected, nums
        assert nums == original

    count = 0
    for size in range(1, 12):
        for values in product((0, 1), repeat=size):
            check(list(values))
            count += 1
    rng = Random(525)
    for _ in range(200):
        check([rng.randrange(2) for _ in range(rng.randint(1, 100))])
    assert longest_balanced_optimal([0] * 100_000) == 0
    assert longest_balanced_optimal([0, 1] * 50_000) == 100_000
    assert longest_balanced_optimal([0] * 50_000 + [1] * 50_000) == 100_000
    print(f'525: examples, {count} exhaustive arrays, 200 random arrays, and bounds passed')


if __name__ == '__main__':
    main()
