"""724. Find Pivot Index — Easy.

https://leetcode.com/problems/find-pivot-index/
Constraints: 1 <= len(nums) <= 10,000; -1000 <= nums[i] <= 1000.
Return the leftmost index with equal sums strictly on either side.
"""

from itertools import product
from random import Random


def pivot_straightforward(nums: list[int]) -> int:
    """Recompute both side sums at every index: O(n^2) time, O(1) space."""
    for candidate in range(len(nums)):
        left_sum = 0
        for index in range(candidate):
            left_sum += nums[index]
        right_sum = 0
        for index in range(candidate + 1, len(nums)):
            right_sum += nums[index]
        if left_sum == right_sum:
            return candidate
    return -1


def pivot_optimal(nums: list[int]) -> int:
    """Maintain the left sum and derive the right: O(n) time, O(1) space."""
    total = sum(nums)
    left_sum = 0
    for index, value in enumerate(nums):
        # Exclude the current value from both sides. Check before advancing.
        right_sum = total - left_sum - value
        if left_sum == right_sum:
            return index
        left_sum += value
    return -1


class Solution:
    def pivotIndex(self, nums: list[int]) -> int:
        return pivot_optimal(nums)


def main() -> None:
    cases = [([1, 7, 3, 6, 5, 6], 3), ([1, 2, 3], -1),
             ([2, 1, -1], 0), ([8], 0), ([0, 0, 0], 0),
             ([-1, 1, 2], 2), ([-1, -1, -1], 1)]
    for nums, expected in cases:
        assert pivot_straightforward(nums) == expected
        assert pivot_optimal(nums) == expected
        assert Solution().pivotIndex(nums) == expected

    def check(nums: list[int]) -> None:
        original = nums.copy()
        # Independent slice-based oracle includes empty sides naturally.
        expected = next((i for i in range(len(nums))
                         if sum(nums[:i]) == sum(nums[i + 1:])), -1)
        assert pivot_straightforward(nums) == expected, nums
        assert pivot_optimal(nums) == expected, nums
        assert nums == original

    count = 0
    for size in range(1, 8):
        for values in product((-1, 0, 1), repeat=size):
            check(list(values))
            count += 1
    rng = Random(724)
    for _ in range(200):
        check([rng.randint(-1000, 1000) for _ in range(rng.randint(1, 100))])
    assert pivot_optimal([0] * 10_000) == 0
    assert pivot_optimal([1000] * 10_000) == -1
    assert pivot_optimal([1000] * 9999) == 4999
    print(f'724: examples, {count} exhaustive arrays, 200 random arrays, and bounds passed')


if __name__ == '__main__':
    main()
