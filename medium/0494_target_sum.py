"""494. Target Sum — Medium.

https://leetcode.com/problems/target-sum/
Constraints: 1..20 numbers; 0 <= nums[i] <= 1000; sum(nums) <= 1000;
-1000 <= target <= 1000. Count sign assignments, including distinct +/- zeros.
"""


def target_straightforward(nums: list[int], target: int) -> int:
    """Signed-sum prefix table: O(n*(S+1)) time/space, S = sum(nums)."""
    total = sum(nums)
    if abs(target) > total:
        return 0
    offset = total
    width = 2 * total + 1
    table = [[0] * width for _ in range(len(nums) + 1)]
    table[0][offset] = 1  # One empty expression has sum zero.
    for count in range(1, len(nums) + 1):
        value = nums[count - 1]
        for subtotal in range(-total, total + 1):
            ways = table[count - 1][subtotal + offset]
            if ways == 0:
                continue
            plus = subtotal + value
            minus = subtotal - value
            if plus <= total:
                table[count][plus + offset] += ways
            if minus >= -total:
                table[count][minus + offset] += ways
            # When value == 0, both choices reach the same cell and both count.
    return table[len(nums)][target + offset]


def target_optimal(nums: list[int], target: int) -> int:
    """Subset-count DP: O(n*(K+1)) time, O(K+1) space.

    K = (sum(nums) - abs(target))//2 after feasibility checks.
    """
    total = sum(nums)
    difference = total - abs(target)
    if difference < 0 or difference % 2:
        return 0
    # Flipping every sign is a bijection between target and -target.
    # For nonnegative target, the negatively signed subset sums to K.
    needed = difference // 2
    ways = [0] * (needed + 1)
    ways[0] = 1
    for value in nums:
        for subtotal in range(needed, value - 1, -1):
            ways[subtotal] += ways[subtotal - value]
        # A zero doubles every count exactly once, as required.
    return ways[needed]


class Solution:
    def findTargetSumWays(self, nums: list[int], target: int) -> int:
        return target_optimal(nums, target)


def main() -> None:
    from collections import Counter
    from itertools import combinations_with_replacement, product
    from math import comb
    from random import Random

    def distribution(nums):
        return Counter(sum(sign * value for sign, value in zip(signs, nums))
                       for signs in product((-1, 1), repeat=len(nums)))

    def check(nums, target, expected):
        original = nums.copy()
        for solve in (target_straightforward, target_optimal,
                      Solution().findTargetSumWays):
            assert solve(nums, target) == expected, (solve.__name__, nums, target)
            assert nums == original

    check([1, 1, 1, 1, 1], 3, 5)
    check([1], 1, 1)
    cases = 0
    for length in range(1, 8):
        for values in combinations_with_replacement(range(4), length):
            nums = list(values)
            expected = distribution(nums)
            for target in range(-sum(nums) - 1, sum(nums) + 2):
                check(nums, target, expected[target])
                cases += 1
    rng = Random(494)
    for _ in range(100):
        nums = [rng.randrange(20) for _ in range(rng.randint(1, 10))]
        target = rng.randint(-sum(nums) - 1, sum(nums) + 1)
        check(nums, target, distribution(nums)[target])
    check([0] * 20, 0, 2 ** 20)
    check([0] * 20, 1, 0)
    check([50] * 20, 0, comb(20, 10))
    check([1000], -1000, 1)
    check([1000], 1000, 1)
    check([1000], 999, 0)
    print(f'Target Sum: {cases} exhaustive cases, 100 random cases, and bounds passed.')


if __name__ == '__main__':
    main()
