"""15. 3Sum — Medium.

https://leetcode.com/problems/3sum/
Constraints: 3..3000 integers, each in [-100000, 100000].
Return unique value triplets summing to zero, using three distinct indices.
"""


def three_sum_straightforward(nums: list[int]) -> list[list[int]]:
    """Enumerate index triples. O(n^3) time, O(k) space for k answers."""
    seen: set[tuple[int, int, int]] = set()
    result: list[list[int]] = []
    for first in range(len(nums) - 2):
        for second in range(first + 1, len(nums) - 1):
            for third in range(second + 1, len(nums)):
                if nums[first] + nums[second] + nums[third] != 0:
                    continue
                # Different index triples may represent the same value triple.
                ordered = sorted((nums[first], nums[second], nums[third]))
                key = (ordered[0], ordered[1], ordered[2])
                if key not in seen:
                    seen.add(key)
                    result.append(ordered)
    return result


def three_sum_optimal(nums: list[int]) -> list[list[int]]:
    """Sort and sweep pairs per anchor. O(n^2) time, O(n + k) space.

    The sorted copy preserves the caller's input; k counts output triplets.
    """
    values = sorted(nums)
    result: list[list[int]] = []
    for first in range(len(values) - 2):
        if first > 0 and values[first] == values[first - 1]:
            continue
        if values[first] > 0:
            break  # All remaining numbers are positive.
        left, right = first + 1, len(values) - 1
        while left < right:
            total = values[first] + values[left] + values[right]
            if total < 0:
                left += 1
            elif total > 0:
                right -= 1
            else:
                result.append([values[first], values[left], values[right]])
                left_value, right_value = values[left], values[right]
                # Skip equal values on both sides, not merely equal indices.
                while left < right and values[left] == left_value:
                    left += 1
                while left < right and values[right] == right_value:
                    right -= 1
    return result


class Solution:
    def threeSum(self, nums: list[int]) -> list[list[int]]:
        return three_sum_optimal(nums)


def main() -> None:
    from collections import Counter
    from itertools import combinations, combinations_with_replacement
    from random import Random

    solvers = (three_sum_straightforward, three_sum_optimal, Solution().threeSum)

    def check(nums, expected, methods=solvers):
        for solve in methods:
            before = nums.copy()
            result = solve(nums)
            canonical = [tuple(sorted(triple)) for triple in result]
            assert set(canonical) == expected, (nums, result, expected)
            assert len(canonical) == len(set(canonical)), "Duplicate answers"
            available = Counter(nums)
            for triple in result:
                assert len(triple) == 3 and sum(triple) == 0
                assert not (Counter(triple) - available), "Reused an index"
            assert nums == before

    check([-1, 0, 1, 2, -1, -4], {(-1, -1, 2), (-1, 0, 1)})
    check([0, 1, 1], set())
    check([0, 0, 0], {(0, 0, 0)})
    check([-100000, 0, 100000], {(-100000, 0, 100000)})
    check([0, 0, 0, 0], {(0, 0, 0)})
    checked = 0
    rng = Random(15)
    for size in range(3, 9):
        for values in combinations_with_replacement(range(-2, 3), size):
            nums = list(values)
            rng.shuffle(nums)
            # Library combinations independently enumerate distinct positions.
            expected = {tuple(sorted(t)) for t in combinations(nums, 3) if sum(t) == 0}
            check(nums, expected)
            checked += 1
    for _ in range(200):
        nums = [rng.randrange(-20, 21) for _ in range(rng.randrange(3, 20))]
        expected = {tuple(sorted(t)) for t in combinations(nums, 3) if sum(t) == 0}
        check(nums, expected)
    # Cubic baseline is intentionally limited to small inputs; test maximum
    # dimensions on the interview solution with analytically known answers.
    fast = (three_sum_optimal, Solution().threeSum)
    check([0] * 3000, {(0, 0, 0)}, fast)
    check([1] * 3000, set(), fast)
    check([-100000] * 1000 + [0] * 1000 + [100000] * 1000,
          {(-100000, 0, 100000), (0, 0, 0)}, fast)
    print(f"3Sum: examples, {checked} exhaustive multisets, 200 random arrays, and bounds passed.")


if __name__ == '__main__':
    main()
