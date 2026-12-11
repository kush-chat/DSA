"""152. Maximum Product Subarray — Medium.

https://leetcode.com/problems/maximum-product-subarray/
Constraints: 1 <= n <= 20,000; -10 <= nums[i] <= 10; every subarray
product fits in a signed 32-bit integer. Inputs are nonempty.
"""

from itertools import product
from math import prod
from random import Random


def max_product_straightforward(nums: list[int]) -> int:
    """Enumerate every start and end: O(n^2) time, O(1) extra space."""
    best_product = nums[0]
    for start in range(len(nums)):
        running_product = 1
        for end in range(start, len(nums)):
            # Extending one position avoids multiplying the whole slice again.
            running_product *= nums[end]
            if running_product > best_product:
                best_product = running_product
    return best_product


def max_product_optimal(nums: list[int]) -> int:
    """Track both ending extremes: O(n) time, O(1) extra space."""
    largest_ending = smallest_ending = best = nums[0]
    for index in range(1, len(nums)):
        value = nums[index]
        # A negative multiplier can turn the smallest product into the largest.
        # Compute both candidates before replacing either previous state.
        extend_largest = largest_ending * value
        extend_smallest = smallest_ending * value
        largest_ending = max(value, extend_largest, extend_smallest)
        smallest_ending = min(value, extend_largest, extend_smallest)
        best = max(best, largest_ending)
    return best


class Solution:
    def maxProduct(self, nums: list[int]) -> int:
        return max_product_optimal(nums)


def main() -> None:
    examples = [
        ([2, 3, -2, 4], 6), ([-2, 0, -1], 0), ([-2], -2),
        ([0], 0), ([10], 10), ([-2, 3, -4], 24),
        ([-1, -1, -1], 1), ([0, -2, -3, 0, -4], 6),
    ]
    for nums, expected in examples:
        assert max_product_straightforward(nums) == expected
        assert max_product_optimal(nums) == expected
        assert Solution().maxProduct(nums) == expected

    # Independent oracle explicitly multiplies each slice from scratch.
    def check(nums: list[int]) -> None:
        original = nums.copy()
        expected = max(prod(nums[left:right])
                       for left in range(len(nums))
                       for right in range(left + 1, len(nums) + 1))
        assert max_product_straightforward(nums) == expected, nums
        assert max_product_optimal(nums) == expected, nums
        assert nums == original

    exhaustive = 0
    for size in range(1, 7):
        for values in product((-2, -1, 0, 1, 2), repeat=size):
            check(list(values))
            exhaustive += 1
    rng = Random(152)
    for _ in range(200):
        check([rng.randint(-10, 10) for _ in range(rng.randint(1, 8))])
    # Maximum length without violating the product constraint.
    assert max_product_optimal([-1, 1] * 10_000) == 1
    assert max_product_optimal([0] * 20_000) == 0
    print(f"152: examples, {exhaustive} exhaustive arrays, 200 random arrays, and bounds passed")


if __name__ == '__main__':
    main()
