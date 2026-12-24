"""442. Find All Duplicates in an Array — Medium.
https://leetcode.com/problems/find-all-duplicates-in-an-array/
Constraints: 1..100000 entries; values 1..n; each appears at most twice.
"""
from collections import Counter
from itertools import product
from random import Random


def straightforward(nums: list[int]) -> list[int]:
    """Sort a copy and inspect neighbors: O(n log n) time, O(n) space."""
    ordered = sorted(nums)
    duplicates = []
    index = 1
    while index < len(ordered):
        previous = ordered[index - 1]
        current = ordered[index]
        if current == previous:
            duplicates.append(current)
        index += 1
    return duplicates


def optimal(nums: list[int]) -> list[int]:
    """Sign marking: O(n) time, O(1) auxiliary space excluding output.

    Temporarily changes signs, then restores the original input exactly.
    """
    duplicates = []
    for value in nums:
        value = abs(value)  # The current entry may itself be a visited marker.
        home = value - 1
        if nums[home] < 0:
            duplicates.append(value)
        else:
            nums[home] = -nums[home]
    for i in range(len(nums)):
        nums[i] = abs(nums[i])
    return duplicates


class Solution:
    def findDuplicates(self, nums: list[int]) -> list[int]:
        return optimal(nums)


def main() -> None:
    def check(nums: list[int], expected: list[int]) -> None:
        before = nums[:]
        for solve in (straightforward, optimal, Solution().findDuplicates):
            actual = solve(nums)
            assert sorted(actual) == sorted(expected)
            assert nums == before
    check([4,3,2,7,8,2,3,1], [2,3])
    check([1,1,2], [1])
    check([1], [])
    count = 0
    for n in range(1,7):
        for values in product(range(1,n+1), repeat=n):
            frequencies = Counter(values)
            if max(frequencies.values()) > 2:
                continue
            check(list(values), [x for x,c in frequencies.items() if c == 2])
            count += 1
    rng = Random(442)
    for _ in range(200):
        n = rng.randint(1,100)
        pool = list(range(1,n+1)) * 2
        rng.shuffle(pool)
        nums = pool[:n]
        check(nums, [x for x,c in Counter(nums).items() if c == 2])
    check(list(range(1,100001)), [])
    check(list(range(1,50001))*2, list(range(1,50001)))
    print(f'442: {count} exhaustive arrays, 200 random cases and boundaries passed')


if __name__ == '__main__':
    main()
