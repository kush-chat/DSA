"""69. Sqrt(x) — Easy.

https://leetcode.com/problems/sqrtx/
Return the nonnegative integer square root rounded down; 0 <= x <= 2^31 - 1.
Neither solution uses floating point, exponentiation, or a square-root library.
"""


def sqrt_straightforward(x: int) -> int:
    """Try consecutive roots. O(sqrt(x) + 1) time, O(1) space."""
    candidate = 0
    best = 0
    while candidate <= x:
        square = candidate * candidate
        if square > x:
            # Every later candidate also has a square larger than x.
            break
        best = candidate
        candidate += 1
    return best


def sqrt_optimal(x: int) -> int:
    """Binary search the last feasible root. O(log(x + 2)) time, O(1) space."""
    if x < 2:
        return x
    low, high = 1, x // 2 + 1
    while low <= high:
        middle = low + (high - low) // 2
        # Division avoids multiplication overflow in fixed-width languages.
        if middle <= x // middle:
            low = middle + 1
        else:
            high = middle - 1
    # high is feasible; low == high + 1 is infeasible.
    return high


class Solution:
    def mySqrt(self, x: int) -> int:
        return sqrt_optimal(x)


def main() -> None:
    from math import isqrt  # Independent test oracle only, never a solution.
    from random import Random

    solvers = (sqrt_straightforward, sqrt_optimal, Solution().mySqrt)

    def check(x: int) -> None:
        expected = isqrt(x)
        for solve in solvers:
            answer = solve(x)
            assert answer == expected, (solve.__name__, x, answer)
            assert answer * answer <= x < (answer + 1) * (answer + 1)

    for x in range(10001):
        check(x)
    # Perfect squares and immediate neighbors expose rounding errors.
    for root in (1, 2, 3, 10, 100, 1000, 32767, 46340):
        for delta in (-1, 0, 1):
            check(root * root + delta)
    check(2147483647)
    rng = Random(69)
    for _ in range(200):
        check(rng.randrange(2147483648))
    assert Solution().mySqrt(4) == 2
    assert Solution().mySqrt(8) == 2
    print("Sqrt(x): 10001 exhaustive inputs, 200 random inputs, and boundaries passed.")


if __name__ == '__main__':
    main()
