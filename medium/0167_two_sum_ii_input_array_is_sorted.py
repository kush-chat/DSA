"""167. Two Sum II - Input Array Is Sorted — Medium.

https://leetcode.com/problems/two-sum-ii-input-array-is-sorted/
Constraints: 2..30000 sorted numbers; values and target in [-1000, 1000].
Exactly one pair of distinct indices works. Return indices starting at one.
"""


def two_sum_straightforward(numbers: list[int], target: int) -> list[int]:
    """Enumerate all distinct pairs. O(n^2) time, O(1) extra space."""
    for first in range(len(numbers) - 1):
        for second in range(first + 1, len(numbers)):
            total = numbers[first] + numbers[second]
            if total == target:
                # Convert only at the interface; internal indices start at zero.
                return [first + 1, second + 1]
            if total > target:
                # Later second elements are at least as large as this one.
                break
    raise ValueError("The problem guarantees a solution.")


def two_sum_optimal(numbers: list[int], target: int) -> list[int]:
    """Move two pointers inward. O(n) time, O(1) extra space."""
    left, right = 0, len(numbers) - 1
    while left < right:
        total = numbers[left] + numbers[right]
        if total == target:
            return [left + 1, right + 1]
        if total < target:
            # Even the largest available partner is too small for this left.
            left += 1
        else:
            # Even the smallest available partner is too large for this right.
            right -= 1
    raise ValueError("The problem guarantees a solution.")


class Solution:
    def twoSum(self, numbers: list[int], target: int) -> list[int]:
        return two_sum_optimal(numbers, target)


def main() -> None:
    from itertools import combinations, combinations_with_replacement

    solvers = (two_sum_straightforward, two_sum_optimal, Solution().twoSum)

    def check(numbers, target, expected, methods=solvers):
        for solve in methods:
            before = numbers.copy()
            assert solve(numbers, target) == expected, (numbers, target)
            assert numbers == before

    check([2, 7, 11, 15], 9, [1, 2])
    check([2, 3, 4], 6, [1, 3])
    check([-1, 0], -1, [1, 2])
    check([0, 0], 0, [1, 2])
    check([-1000, 1000], 0, [1, 2])
    checked = 0
    for size in range(2, 9):
        for values in combinations_with_replacement(range(-2, 3), size):
            # Independent oracle groups every index pair by its sum. Retain
            # only valid problem instances with exactly one index-pair answer.
            by_sum = {}
            for i, j in combinations(range(size), 2):
                by_sum.setdefault(values[i] + values[j], []).append([i + 1, j + 1])
            for target, answers in by_sum.items():
                if len(answers) == 1:
                    check(list(values), target, answers[0])
                    checked += 1
    check([-1000, 0] + [1000] * 29998, -1000, [1, 2])
    # Avoid a quadratic baseline run when the only pair is at the far end.
    check([-1000] * 29998 + [0, 1], 1, [29999, 30000],
          (two_sum_optimal, Solution().twoSum))
    print(f"Two Sum II: examples, {checked} exhaustive cases, and bounds passed.")


if __name__ == '__main__':
    main()
