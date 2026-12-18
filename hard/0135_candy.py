"""135. Candy — Hard.
https://leetcode.com/problems/candy/
Constraints: 1..50000 children; ratings 0..50000.
"""
from itertools import product


def straightforward(ratings: list[int]) -> int:
    """Process children by rating: O(n log n) time, O(n) space."""
    candies = [1] * len(ratings)
    order = sorted(range(len(ratings)), key=lambda i: ratings[i])
    for child in order:
        required = 1
        # Lower-rated neighbors have already received their minimum amounts.
        if child > 0 and ratings[child] > ratings[child - 1]:
            required = max(required, candies[child - 1] + 1)
        if child + 1 < len(ratings) and ratings[child] > ratings[child + 1]:
            required = max(required, candies[child + 1] + 1)
        candies[child] = required
    return sum(candies)


def optimal(ratings: list[int]) -> int:
    """Count rising/falling runs: O(n) time and O(1) extra space."""
    total = 1
    up = down = peak = 0
    for i in range(1, len(ratings)):
        if ratings[i] > ratings[i - 1]:
            up += 1
            peak = up
            down = 0
            total += up + 1
        elif ratings[i] == ratings[i - 1]:
            up = down = peak = 0
            total += 1
        else:
            up = 0
            down += 1
            total += down + 1
            # The previous ascent already paid for the peak while it is tall
            # enough. Longer descents must increase that peak as well.
            if peak >= down:
                total -= 1
    return total


class Solution:
    def candy(self, ratings: list[int]) -> int:
        return optimal(ratings)


def main() -> None:
    cases = [([1, 0, 2], 5), ([1, 2, 2], 4), ([0], 1),
             ([3, 2, 1], 6), ([1, 3, 4, 5, 2], 11),
             ([1, 2, 3, 2, 1, 0], 13), ([2, 2, 2], 3)]
    for ratings, expected in cases:
        assert straightforward(ratings) == expected
        assert optimal(ratings) == expected
        assert Solution().candy(ratings) == expected
    checked = 0
    for n in range(1, 8):
        for ratings in product(range(3), repeat=n):
            # Independent two-direction lower bounds for each child's candy.
            left, right = [1] * n, [1] * n
            for i in range(1, n):
                if ratings[i] > ratings[i - 1]:
                    left[i] = left[i - 1] + 1
            for i in range(n - 2, -1, -1):
                if ratings[i] > ratings[i + 1]:
                    right[i] = right[i + 1] + 1
            expected = sum(max(a, b) for a, b in zip(left, right))
            assert straightforward(ratings) == expected
            assert optimal(ratings) == expected
            checked += 1
    for ratings, expected in [(list(range(50000)), 50000 * 50001 // 2),
                              (list(range(49999, -1, -1)), 50000 * 50001 // 2),
                              ([50000] * 50000, 50000)]:
        assert straightforward(ratings) == expected
        assert optimal(ratings) == expected
    print(f'135: {checked} exhaustive cases, examples and length boundaries passed')


if __name__ == '__main__':
    main()
