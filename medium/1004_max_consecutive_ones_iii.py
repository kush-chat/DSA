"""1004. Max Consecutive Ones III — Medium.

https://leetcode.com/problems/max-consecutive-ones-iii/
Constraints: 1 <= len(nums) <= 100000; nums contains 0/1; 0 <= k <= len(nums).
"""


def ones_straightforward(nums: list[int], k: int) -> int:
    """Try every start, counting zeros. O(n^2) time, O(1) auxiliary space."""
    best = 0
    for left in range(len(nums)):
        zeros = 0
        for right in range(left, len(nums)):
            if nums[right] == 0:
                zeros += 1
            if zeros > k:
                # Every longer interval at this start also exceeds the budget.
                break
            length = right - left + 1
            if length > best:
                best = length
    return best


def ones_optimal(nums: list[int], k: int) -> int:
    """Sliding window: O(n) time and O(1) auxiliary space."""
    left = zeros = best = 0
    for right, value in enumerate(nums):
        zeros += value == 0
        while zeros > k:
            zeros -= nums[left] == 0
            left += 1
        # The longest valid window ending here starts at left.
        best = max(best, right - left + 1)
    return best


class Solution:
    def longestOnes(self, nums: list[int], k: int) -> int:
        return ones_optimal(nums, k)


def main() -> None:
    from itertools import product
    from random import Random

    def oracle(nums, k):
        # Enumerate actual flip choices, then measure the resulting runs.
        zero_indices = [i for i, value in enumerate(nums) if value == 0]
        best = 0
        for mask in range(1 << len(zero_indices)):
            if bin(mask).count('1') > k:
                continue
            changed = nums.copy()
            for bit, index in enumerate(zero_indices):
                if mask >> bit & 1:
                    changed[index] = 1
            run = 0
            for value in changed:
                run = run + 1 if value else 0
                best = max(best, run)
        return best

    def check(nums, k, expected=None, methods=None):
        if expected is None:
            expected = oracle(nums, k)
        if methods is None:
            methods = (ones_straightforward, ones_optimal, Solution().longestOnes)
        original = nums.copy()
        for solve in methods:
            assert solve(nums, k) == expected, (solve.__name__, nums[:30], k)
            assert nums == original

    check([1,1,1,0,0,0,1,1,1,1,0], 2, 6)
    check([0,0,1,1,0,0,1,1,1,0,1,1,0,0,0,1,1,1,1], 3, 10)
    cases = 0
    for length in range(1, 9):
        for values in product((0, 1), repeat=length):
            for k in range(length + 1):
                check(list(values), k)
                cases += 1
    rng = Random(1004)
    for _ in range(100):
        nums = [rng.randrange(2) for _ in range(rng.randint(1, 12))]
        check(nums, rng.randint(0, len(nums)))
    check([0] * 100000, 0, 0)  # Both approaches at maximum length.
    fast = (ones_optimal, Solution().longestOnes)
    check([1] * 100000, 0, 100000, fast)
    check([0] * 100000, 100000, 100000, fast)
    check([0, 1] * 50000, 1, 3, fast)
    print(f'Max Consecutive Ones III: {cases} exhaustive cases, 100 random cases, and bounds passed.')


if __name__ == '__main__':
    main()
