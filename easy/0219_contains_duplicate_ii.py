"""219. Contains Duplicate II — Easy.
https://leetcode.com/problems/contains-duplicate-ii/
Constraints: 1 <= n <= 100,000; -10**9 <= values <= 10**9;
0 <= k <= 100,000. Neither solution modifies the input.
"""
from itertools import product


def straightforward(nums, k):
    """Sort value/index pairs: O(n log n) time, O(n) space."""
    pairs = []
    for index, value in enumerate(nums):
        pairs.append((value, index))
    pairs.sort()
    for position in range(1, len(pairs)):
        previous_value, previous_index = pairs[position - 1]
        current_value, current_index = pairs[position]
        if previous_value != current_value:
            continue
        distance = current_index - previous_index
        # Adjacent indices give the smallest gaps within each value group.
        if distance <= k:
            return True
    return False


class Solution:
    def containsNearbyDuplicate(self, nums, k):
        """Sliding set: O(n) expected time, O(min(n,k)) space."""
        if k == 0:
            return False
        window = set()
        for index, value in enumerate(nums):
            if index > k:
                window.remove(nums[index - k - 1])
            # The set contains exactly the preceding at-most-k values.
            # They are distinct, or an earlier iteration already returned.
            if value in window:
                return True
            window.add(value)
        return False


def main():
    def check(nums, k, expected):
        before = list(nums)
        assert straightforward(nums, k) == expected
        assert Solution().containsNearbyDuplicate(nums, k) == expected
        assert list(nums) == before

    check([1,2,3,1], 3, True)
    check([1,0,1,1], 1, True)
    check([1,2,3,1,2,3], 2, False)
    check([1,1], 0, False)
    check([-10**9,10**9,-10**9], 2, True)
    for size in range(1, 8):
        for nums in product((-1,0,1), repeat=size):
            for k in range(size + 1):
                expected = any(nums[i] == nums[j] and j-i <= k
                               for i in range(size) for j in range(i+1,size))
                check(nums, k, expected)
    check(list(range(100000)), 100000, False)
    check(list(range(99999)) + [0], 99998, False)
    check(list(range(99999)) + [0], 99999, True)
    print('219: examples, exhaustive arrays through length 7, and size 100000 passed')


if __name__ == '__main__':
    main()
