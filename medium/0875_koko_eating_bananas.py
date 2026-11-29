"""875. Koko Eating Bananas — Medium.

https://leetcode.com/problems/koko-eating-bananas/
Constraints: 1..10000 piles; len(piles) <= h <= 10^9; pile sizes 1..10^9.
Each hour serves just one pile; unused capacity cannot transfer to another pile.
"""


def min_speed_straightforward(piles: list[int], h: int) -> int:
    """Try every speed. O(n * M) worst-case time, O(1) space; M=max(piles).

    This deliberately simple baseline is too slow for large required speeds.
    """
    largest_pile = max(piles)
    speed = 1
    while speed <= largest_pile:
        total_hours = 0
        for pile in piles:
            full_hours = pile // speed
            leftover = pile % speed
            total_hours += full_hours
            if leftover != 0:
                total_hours += 1
            if total_hours > h:
                # Remaining piles cannot rescue an already infeasible speed.
                break
        if total_hours <= h:
            return speed
        speed += 1
    raise AssertionError("Valid inputs always have a feasible speed.")


def min_speed_optimal(piles: list[int], h: int) -> int:
    """Find the first feasible speed. O(n log(M + 1)) time, O(1) space."""
    low, high = 1, max(piles)
    # high is feasible because h >= len(piles). Feasibility is monotone:
    # increasing speed cannot increase the number of hours for any pile.
    while low < high:
        middle = low + (high - low) // 2
        hours = 0
        for pile in piles:
            hours += (pile + middle - 1) // middle
            if hours > h:
                break
        if hours <= h:
            high = middle  # Keep this feasible candidate; a slower one may work.
        else:
            low = middle + 1
    return low


class Solution:
    def minEatingSpeed(self, piles: list[int], h: int) -> int:
        return min_speed_optimal(piles, h)


def main() -> None:
    from itertools import product

    solvers = (min_speed_straightforward, min_speed_optimal,
               Solution().minEatingSpeed)

    def check(piles: list[int], h: int, expected: int,
              methods=solvers) -> None:
        for solve in methods:
            before = piles.copy()
            result = solve(piles, h)
            assert result == expected, (solve.__name__, piles, h, result)
            assert piles == before
            assert sum((p + result - 1) // result for p in piles) <= h
            if result > 1:
                assert sum((p + result - 2) // (result - 1) for p in piles) > h

    check([3, 6, 7, 11], 8, 4)
    check([30, 11, 23, 4, 20], 5, 30)
    check([30, 11, 23, 4, 20], 6, 23)
    check([1], 1, 1)
    check([9], 2, 5)
    check([1, 1, 1], 100, 1)

    def simulated_hours(piles: list[int], speed: int) -> int:
        # Independent small-case oracle: actually consume one hour at a time.
        hours = 0
        for pile in piles:
            remaining = pile
            while remaining > 0:
                remaining -= speed
                hours += 1
        return hours

    checked = 0
    for size in range(1, 5):
        for values in product(range(1, 5), repeat=size):
            piles = list(values)
            for h in range(size, sum(piles) + 2):
                expected = next(k for k in range(1, max(piles) + 1)
                                if simulated_hours(piles, k) <= h)
                check(piles, h, expected)
                checked += 1
    # Both approaches can cover maximum dimensions when the answer is small.
    check([1000000000], 1000000000, 1)
    check([3] * 10000, 10000, 3)
    # Only the interview solution runs cases requiring up to a billion trials
    # in the baseline. Expected values follow directly from equal-sized piles.
    fast = (min_speed_optimal, Solution().minEatingSpeed)
    check([1000000000], 1, 1000000000, fast)
    check([1000000000] * 10000, 10000, 1000000000, fast)
    check([1000000000] * 10000, 1000000000, 10000, fast)
    print(f"Koko: examples, {checked} exhaustive cases, and bounds passed.")


if __name__ == '__main__':
    main()
