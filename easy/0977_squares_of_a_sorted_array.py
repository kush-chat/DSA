"""977. Squares of a Sorted Array — Easy.
https://leetcode.com/problems/squares-of-a-sorted-array/
Constraints: 1..10^4 sorted values, each in [-10^4,10^4].
"""
from collections import Counter
from itertools import combinations_with_replacement
from random import Random


def straightforward(nums: list[int]) -> list[int]:
    """Square, then sort: O(n log n) time, O(n) space including output."""
    squares = []
    for number in nums:
        square = number * number
        squares.append(square)
    squares.sort()
    return squares


def optimal(nums: list[int]) -> list[int]:
    """Two endpoints: O(n) time, O(1) auxiliary space plus O(n) output."""
    result = [0] * len(nums)
    left, right = 0, len(nums) - 1
    for write in range(len(nums) - 1, -1, -1):
        left_square = nums[left] * nums[left]
        right_square = nums[right] * nums[right]
        # A sorted interval's greatest absolute value is at an endpoint.
        if left_square > right_square:
            result[write] = left_square
            left += 1
        else:
            result[write] = right_square
            right -= 1
    return result


class Solution:
    def sortedSquares(self, nums: list[int]) -> list[int]:
        return optimal(nums)


def main() -> None:
    def check(nums: list[int]) -> None:
        original = nums[:]
        for solve in (straightforward, optimal, Solution().sortedSquares):
            actual = solve(nums)
            # Sortedness plus multiplicities uniquely determines the answer.
            assert all(actual[i] <= actual[i+1] for i in range(len(actual)-1))
            assert Counter(actual) == Counter(x*x for x in nums)
            assert nums == original
    for solve in (straightforward, optimal):
        assert solve([-4,-1,0,3,10]) == [0,1,9,16,100]
        assert solve([-7,-3,2,3,11]) == [4,9,9,49,121]
    count = 0
    for n in range(1, 8):
        for values in combinations_with_replacement(range(-3,4), n):
            check(list(values))
            count += 1
    rng = Random(977)
    for _ in range(200):
        check(sorted(rng.randint(-10000,10000) for _ in range(rng.randint(1,100))))
    check([-10000]*5000 + [10000]*5000)
    check([0]*10000)
    check(list(range(-10000,0)))
    print(f'977: {count} exhaustive arrays, 200 random cases and boundaries passed')


if __name__ == '__main__':
    main()
