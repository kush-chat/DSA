"""35. Search Insert Position — Easy.

https://leetcode.com/problems/search-insert-position/
Constraints: 1..10000 distinct ascending integers; values and target in [-10000,10000].
The Solution entry point meets the required O(log n) running time.
"""


def insert_straightforward(nums: list[int], target: int) -> int:
    """Scan for the first value at least target. O(n) time, O(1) space."""
    position = 0
    while position < len(nums):
        current = nums[position]
        if current == target:
            return position
        if current > target:
            # Inserting before this value preserves ascending order.
            return position
        position += 1
    # Every existing value is smaller, so append at the end.
    return len(nums)


def insert_optimal(nums: list[int], target: int) -> int:
    """Lower-bound binary search. O(log n) time, O(1) space."""
    left, right = 0, len(nums)
    # All indices below left hold values < target; all indices at or above
    # right hold values >= target. Search the half-open interval [left,right).
    while left < right:
        middle = left + (right - left) // 2
        if nums[middle] < target:
            left = middle + 1
        else:
            right = middle
    return left


class Solution:
    def searchInsert(self, nums: list[int], target: int) -> int:
        return insert_optimal(nums, target)


def main() -> None:
    from bisect import bisect_left
    from itertools import combinations
    from random import Random

    def check(nums, target, expected=None):
        if expected is None:
            expected = bisect_left(nums, target)
        original = nums.copy()
        for solve in (insert_straightforward, insert_optimal, Solution().searchInsert):
            index = solve(nums, target)
            assert index == expected, (solve.__name__, nums[:20], target)
            assert all(value < target for value in nums[:index])
            assert all(value >= target for value in nums[index:])
            assert nums == original

    check([1, 3, 5, 6], 5, 2)
    check([1, 3, 5, 6], 2, 1)
    check([1, 3, 5, 6], 7, 4)
    cases = 0
    for length in range(1, 8):
        for values in combinations(range(-3, 4), length):
            for target in range(-4, 5):
                check(list(values), target)
                cases += 1
    rng = Random(35)
    for _ in range(200):
        nums = sorted(rng.sample(range(-10000, 10001), rng.randint(1, 100)))
        check(nums, rng.randint(-10000, 10000))
    nums = list(range(-10000, 10000, 2))
    for target in (-10000, -9999, 0, 9998, 9999, 10000):
        check(nums, target)
    check([10000], -10000, 0)
    check([-10000], 10000, 1)
    print(f'Search Insert Position: {cases} exhaustive queries, 200 random cases, and bounds passed.')


if __name__ == '__main__':
    main()
