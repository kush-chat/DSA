"""41. First Missing Positive — Hard.
https://leetcode.com/problems/first-missing-positive/
Constraints: 1..100000 signed 32-bit integers.
"""
from itertools import product
from random import Random


def straightforward(nums: list[int]) -> int:
    """Sort a copy and scan: O(n log n) time, O(n) extra space."""
    ordered = sorted(nums)
    candidate = 1
    for value in ordered:
        if value < candidate:
            continue
        if value == candidate:
            candidate += 1
        else:
            break
    return candidate


def optimal(nums: list[int]) -> int:
    """Place values at their home indices: O(n) time, O(1) space.

    Mutates nums by swapping entries, preserving its multiset.
    """
    n = len(nums)
    for i in range(n):
        while 1 <= nums[i] <= n:
            home = nums[i] - 1
            if nums[home] == nums[i]:
                break  # Already placed, or a duplicate: avoid a swap cycle.
            nums[home], nums[i] = nums[i], nums[home]
            # Each successful swap permanently places one useful value.
    for i in range(n):
        if nums[i] != i + 1:
            return i + 1
    return n + 1


class Solution:
    def firstMissingPositive(self, nums: list[int]) -> int:
        return optimal(nums)


def main() -> None:
    def check(nums: list[int], expected: int) -> None:
        original = nums[:]
        assert straightforward(nums) == expected
        assert nums == original
        for solve in (optimal, Solution().firstMissingPositive):
            working = nums[:]
            assert solve(working) == expected
            assert sorted(working) == sorted(nums)
    for nums, answer in [([1,2,0],3), ([3,4,-1,1],2), ([7,8,9,11,12],1),
                         ([1,1],2), ([0],1), ([-2**31,2**31-1],1)]:
        check(nums, answer)
    count = 0
    for n in range(1,7):
        for values in product((-1,0,1,2,3), repeat=n):
            present = set(values)
            expected = next(k for k in range(1,n+2) if k not in present)
            check(list(values), expected)
            count += 1
    rng = Random(41)
    for _ in range(200):
        nums = [rng.randint(-20,120) for _ in range(rng.randint(1,100))]
        present = set(nums)
        check(nums, next(k for k in range(1,len(nums)+2) if k not in present))
    check(list(range(100000,0,-1)), 100001)
    check([1]*100000, 2)
    print(f'41: {count} exhaustive arrays, 200 random cases and boundaries passed')


if __name__ == '__main__':
    main()
