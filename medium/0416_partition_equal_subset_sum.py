"""416. Partition Equal Subset Sum — Medium.

https://leetcode.com/problems/partition-equal-subset-sum/
Constraints: 1 <= len(nums) <= 200; 1 <= nums[i] <= 100.
An equal partition exists exactly when a subset sums to half the total.
"""


def partition_straightforward(nums: list[int]) -> bool:
    """Explicit prefix table: O(n*T) time and space, T = sum(nums)//2."""
    total = sum(nums)
    if total % 2:
        return False
    target = total // 2
    # table[i][s] means the first i numbers can form sum s.
    table = [[False] * (target + 1) for _ in range(len(nums) + 1)]
    table[0][0] = True
    for count in range(1, len(nums) + 1):
        value = nums[count - 1]
        for subtotal in range(target + 1):
            without_value = table[count - 1][subtotal]
            with_value = False
            if subtotal >= value:
                with_value = table[count - 1][subtotal - value]
            table[count][subtotal] = without_value or with_value
    return table[len(nums)][target]


def partition_optimal(nums: list[int]) -> bool:
    """Space-compressed 0/1 knapsack: O(n*T) time, O(T) space."""
    total = sum(nums)
    if total % 2:
        return False
    target = total // 2
    reachable = [False] * (target + 1)
    reachable[0] = True
    for value in nums:
        # Descending order reads the previous prefix's state, so this item
        # cannot be reused. Ascending order would solve unbounded knapsack.
        for subtotal in range(target, value - 1, -1):
            reachable[subtotal] |= reachable[subtotal - value]
        if reachable[target]:
            return True
    return False


class Solution:
    def canPartition(self, nums: list[int]) -> bool:
        return partition_optimal(nums)


def main() -> None:
    from itertools import combinations_with_replacement
    from random import Random

    def oracle(nums):
        # Enumerate subsets independently of the dynamic programming tables.
        total = sum(nums)
        for mask in range(1 << len(nums)):
            subtotal = sum(value for i, value in enumerate(nums) if mask >> i & 1)
            if subtotal * 2 == total:
                return True
        return False

    def check(nums, expected=None):
        if expected is None:
            expected = oracle(nums)
        original = nums.copy()
        for solve in (partition_straightforward, partition_optimal,
                      Solution().canPartition):
            assert solve(nums) is expected, (solve.__name__, nums)
            assert nums == original

    check([1, 5, 11, 5], True)
    check([1, 2, 3, 5], False)
    check([1, 2, 5], False)  # Catches accidental reuse of a single item.
    check([100], False)
    cases = 0
    for length in range(1, 9):
        for values in combinations_with_replacement(range(1, 6), length):
            check(list(values))
            cases += 1
    rng = Random(416)
    for _ in range(200):
        check([rng.randint(1, 100) for _ in range(rng.randint(1, 12))])
    check([100] * 200, True)
    check([100] * 199 + [98], False)  # Half-total is not a multiple of 100.
    print(f'Partition Equal Subset Sum: {cases} multisets, 200 random cases, and bounds passed.')


if __name__ == '__main__':
    main()
