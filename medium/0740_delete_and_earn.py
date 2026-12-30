"""740. Delete and Earn — Medium.
https://leetcode.com/problems/delete-and-earn/
Constraints: 1..20,000 numbers, each 1..10,000. Input is preserved.
"""
from collections import Counter
from itertools import combinations_with_replacement


def straightforward(nums):
    """Sort distinct values and fill DP: O(n + u log u) time, O(u) space."""
    counts = Counter(nums)
    values = sorted(counts)
    best = [0] * (len(values) + 1)
    for index, value in enumerate(values):
        points = value * counts[value]
        if index > 0 and values[index - 1] == value - 1:
            compatible = best[index - 1]
        else:
            compatible = best[index]
        take = points + compatible
        skip = best[index]
        best[index + 1] = max(take, skip)
    return best[-1]


class Solution:
    def deleteAndEarn(self, nums):
        """Value buckets: O(n+M) time, O(M) space, M=max(nums)."""
        points = [0] * (max(nums) + 1)
        for value in nums:
            points[value] += value
        previous_two = previous_one = 0
        for gain in points:
            # Taking every copy of a value excludes only its two neighbors.
            previous_two, previous_one = previous_one, max(previous_one, previous_two + gain)
        return previous_one


def main():
    def check(nums, expected):
        before = list(nums)
        assert straightforward(nums) == expected
        assert Solution().deleteAndEarn(nums) == expected
        assert list(nums) == before

    check([3,4,2], 6)
    check([2,2,3,3,3,4], 9)
    check([1], 1)
    check([1,3,5], 9)
    for size in range(1,9):
        for nums in combinations_with_replacement(range(1,6), size):
            # Independent oracle: enumerate all nonadjacent value subsets.
            expected = 0
            for mask in range(32):
                chosen = {v for v in range(1,6) if mask >> (v-1) & 1}
                if any(v+1 in chosen for v in chosen):
                    continue
                expected = max(expected, sum(v for v in nums if v in chosen))
            check(nums, expected)
    check([10000]*20000, 200000000)
    check([9999,10000]*10000, 100000000)
    print('740: examples, exhaustive multisets, and maximum-size cases passed')


if __name__ == '__main__':
    main()
