"""485. Max Consecutive Ones — Easy.
https://leetcode.com/problems/max-consecutive-ones/
Constraints: 1 <= n <= 100,000; every value is 0 or 1.
Both solutions preserve the input.
"""
from itertools import product


def straightforward(nums):
    """Store the length ending at every position: O(n) time/space."""
    ending = [0] * len(nums)
    for index in range(len(nums)):
        if nums[index] == 0:
            ending[index] = 0
        elif index == 0:
            ending[index] = 1
        else:
            ending[index] = ending[index - 1] + 1
    longest = 0
    for length in ending:
        if length > longest:
            longest = length
    return longest


class Solution:
    def findMaxConsecutiveOnes(self, nums):
        """Keep only the current run: O(n) time, O(1) space."""
        current = longest = 0
        for value in nums:
            current = current + 1 if value == 1 else 0
            # Updating here also accounts for a run ending at the last item.
            longest = max(longest, current)
        return longest


def main():
    def check(nums, expected):
        before = list(nums)
        assert straightforward(nums) == expected
        assert Solution().findMaxConsecutiveOnes(nums) == expected
        assert list(nums) == before

    check([1,1,0,1,1,1], 3)
    check([1,0,1,1,0,1], 2)
    check([0], 0)
    check([1], 1)
    for size in range(1, 13):
        for nums in product((0,1), repeat=size):
            # Independent oracle splits a textual representation at zeroes.
            expected = max(map(len, ''.join(map(str, nums)).split('0')))
            check(nums, expected)
    check([1] * 100000, 100000)
    check([0] * 100000, 0)
    check([1,0] * 50000, 1)
    check([1] * 49999 + [0] + [1] * 50000, 50000)
    print('485: examples, 8190 exhaustive arrays, and size 100000 passed')


if __name__ == '__main__':
    main()
