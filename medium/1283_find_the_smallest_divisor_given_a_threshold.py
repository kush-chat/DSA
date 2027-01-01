"""1283. Find the Smallest Divisor Given a Threshold — Medium.
https://leetcode.com/problems/find-the-smallest-divisor-given-a-threshold/
Constraints: 1..50,000 values in 1..1,000,000;
len(nums) <= threshold <= 1,000,000. Inputs are preserved.
"""
from itertools import product


def straightforward(nums, threshold):
    """Scan candidate divisors: O(n*M) worst-case time, O(1) space."""
    maximum = max(nums)
    if threshold == len(nums):
        return maximum
    # The unrounded sum supplies a necessary lower bound.
    lower = max(1, (sum(nums) + threshold - 1) // threshold)
    for divisor in range(lower, maximum + 1):
        total = 0
        for value in nums:
            quotient, remainder = divmod(value, divisor)
            total += quotient
            if remainder:
                total += 1
            if total > threshold:
                break
        if total <= threshold:
            return divisor
    raise AssertionError('A feasible divisor must exist')


class Solution:
    def smallestDivisor(self, nums, threshold):
        """Binary search: O(n log M) time, O(1) extra space."""
        low, high = 1, max(nums)
        while low < high:
            middle = (low + high) // 2
            total = sum((value + middle - 1) // middle for value in nums)
            # The sum cannot increase when the divisor increases.
            if total <= threshold:
                high = middle
            else:
                low = middle + 1
        return low


def main():
    def check(nums, threshold, expected):
        before = list(nums)
        assert straightforward(nums, threshold) == expected
        assert Solution().smallestDivisor(nums, threshold) == expected
        assert list(nums) == before

    check([1,2,5,9], 6, 5)
    check([44,22,33,11,1], 5, 44)
    check([1], 1000000, 1)
    for size in range(1,6):
        for nums in product(range(1,5), repeat=size):
            for threshold in range(size, sum(nums)+1):
                # Independent ceiling expression and full candidate enumeration.
                expected = next(d for d in range(1,max(nums)+1)
                                if sum(1+(x-1)//d for x in nums) <= threshold)
                check(nums, threshold, expected)
    check([1000000]*50000, 50000, 1000000)
    check([1000000]*50000, 1000000, 50000)
    check([1]*50000, 1000000, 1)
    print('1283: examples, exhaustive short arrays/thresholds, and maximum boundaries passed')


if __name__ == '__main__':
    main()
