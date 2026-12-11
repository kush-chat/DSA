"""918. Maximum Sum Circular Subarray — Medium.

https://leetcode.com/problems/maximum-sum-circular-subarray/
Constraints: 1 <= n <= 30,000; -30,000 <= nums[i] <= 30,000.
Choose a nonempty circular segment, using each position at most once.
"""

from itertools import product
from random import Random


def max_circular_sum_straightforward(nums: list[int]) -> int:
    """Try every circular start and length: O(n^2) time, O(1) space."""
    size = len(nums)
    best_sum = nums[0]
    for start in range(size):
        running_sum = 0
        # Length never exceeds size, so no position is counted twice.
        for length in range(1, size + 1):
            position = (start + length - 1) % size
            running_sum += nums[position]
            if running_sum > best_sum:
                best_sum = running_sum
    return best_sum


def max_circular_sum_optimal(nums: list[int]) -> int:
    """Maximum/minimum Kadane scans: O(n) time, O(1) extra space."""
    total = max_ending = min_ending = max_sum = min_sum = nums[0]
    for index in range(1, len(nums)):
        value = nums[index]
        total += value
        max_ending = max(value, max_ending + value)
        min_ending = min(value, min_ending + value)
        max_sum = max(max_sum, max_ending)
        min_sum = min(min_sum, min_ending)

    # A wrapping segment is the complement of a minimum ordinary segment.
    # With all-negative input, that complement would be empty and invalid.
    if max_sum < 0:
        return max_sum
    return max(max_sum, total - min_sum)


class Solution:
    def maxSubarraySumCircular(self, nums: list[int]) -> int:
        return max_circular_sum_optimal(nums)


def main() -> None:
    examples = [
        ([1, -2, 3, -2], 3), ([5, -3, 5], 10), ([-3, -2, -3], -2),
        ([7], 7), ([-7], -7), ([0], 0), ([0, -2, 0], 0),
        ([1, 2, 3], 6), ([8, -1, -3, 8], 16),
        ([30_000, -30_000, 30_000], 60_000),
    ]
    for nums, expected in examples:
        assert max_circular_sum_straightforward(nums) == expected
        assert max_circular_sum_optimal(nums) == expected
        assert Solution().maxSubarraySumCircular(nums) == expected

    def check(nums: list[int]) -> None:
        original = nums.copy()
        # Independent oracle uses slices of a doubled array, not modular walks.
        doubled = nums + nums
        expected = max(sum(doubled[start:start + length])
                       for start in range(len(nums))
                       for length in range(1, len(nums) + 1))
        assert max_circular_sum_straightforward(nums) == expected, nums
        assert max_circular_sum_optimal(nums) == expected, nums
        assert nums == original

    exhaustive = 0
    for size in range(1, 7):
        for values in product((-2, -1, 0, 1, 2), repeat=size):
            check(list(values))
            exhaustive += 1
    rng = Random(918)
    for _ in range(200):
        check([rng.randint(-30_000, 30_000) for _ in range(rng.randint(1, 20))])
    assert max_circular_sum_optimal([30_000] * 30_000) == 900_000_000
    assert max_circular_sum_optimal([-30_000] * 30_000) == -30_000
    print(f"918: examples, {exhaustive} exhaustive arrays, 200 random arrays, and bounds passed")


if __name__ == '__main__':
    main()
