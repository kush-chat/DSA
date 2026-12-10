"""162. Find Peak Element — Medium.

https://leetcode.com/problems/find-peak-element/
Constraints: 1..1000 integers in [-2**31, 2**31-1]; adjacent values differ.
Return any strict local maximum; out-of-bounds neighbors are negative infinity.
"""


def peak_straightforward(nums: list[int]) -> int:
    """Check both neighbors of each position. O(n) time, O(1) space."""
    for index in range(len(nums)):
        greater_than_left = True
        greater_than_right = True
        if index > 0:
            greater_than_left = nums[index] > nums[index - 1]
        if index + 1 < len(nums):
            greater_than_right = nums[index] > nums[index + 1]
        if greater_than_left and greater_than_right:
            return index
    raise ValueError('The input must have unequal adjacent values.')


def peak_optimal(nums: list[int]) -> int:
    """Follow the rising slope with binary search. O(log n) time, O(1) space."""
    left, right = 0, len(nums) - 1
    while left < right:
        middle = left + (right - left) // 2
        # middle+1 is in bounds because middle < right.
        if nums[middle] < nums[middle + 1]:
            # An uphill step guarantees a peak somewhere to its right:
            # either the climb ends, or the array ends at negative infinity.
            left = middle + 1
        else:
            # A downhill step guarantees a peak at middle or to its left.
            right = middle
    return left


class Solution:
    def findPeakElement(self, nums: list[int]) -> int:
        return peak_optimal(nums)


def main() -> None:
    from itertools import product
    from random import Random

    def check(nums, expected=None):
        # Validate all legal answers instead of requiring both solvers to
        # choose the same peak when several answers are correct.
        padded = [float('-inf')] + nums + [float('-inf')]
        peaks = {i for i in range(len(nums))
                 if padded[i] < padded[i + 1] > padded[i + 2]}
        assert peaks
        if expected is not None:
            assert peaks == expected
        original = nums.copy()
        for solve in (peak_straightforward, peak_optimal, Solution().findPeakElement):
            assert solve(nums) in peaks, (solve.__name__, nums[:30])
            assert nums == original

    check([1, 2, 3, 1], {2})
    check([1, 2, 1, 3, 5, 6, 4], {1, 5})
    check([-2**31], {0})
    check([-2**31, 2**31 - 1], {1})
    cases = 0
    for length in range(1, 9):
        for values in product((-1, 0, 1), repeat=length):
            if any(a == b for a, b in zip(values, values[1:])):
                continue
            check(list(values))
            cases += 1
    rng = Random(162)
    for _ in range(300):
        nums = [rng.randint(-2**31, 2**31 - 1)]
        for _ in range(rng.randint(0, 999)):
            value = rng.randint(-2**31, 2**31 - 1)
            if value == nums[-1]:
                value = value - 1 if value > -2**31 else value + 1
            nums.append(value)
        check(nums)
    check(list(range(1000)), {999})
    check(list(range(1000, 0, -1)), {0})
    check([-2**31, 2**31 - 1] * 500)
    print(f'Find Peak Element: {cases} exhaustive arrays, 300 random cases, and bounds passed.')


if __name__ == '__main__':
    main()
