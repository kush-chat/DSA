"""402. Remove K Digits — Medium.

https://leetcode.com/problems/remove-k-digits/
Constraints: 1 <= k <= len(num) <= 100,000. The input contains decimal
 digits and has no leading zero unless it is exactly '0'.
"""

from itertools import combinations, product
from random import Random


def remove_k_digits_straightforward(num: str, k: int) -> str:
    """Repeatedly remove the first descent: O(k*n) time, O(n) space."""
    digits = list(num)
    for _ in range(k):
        # At the first descent, removing the larger digit improves the earliest
        # possible position. If sorted, remove the last (largest) digit instead.
        remove_at = len(digits) - 1
        for index in range(len(digits) - 1):
            if digits[index] > digits[index + 1]:
                remove_at = index
                break
        del digits[remove_at]
    # Keep zeros during deletion: exactly k positions must be removed.
    result = ''.join(digits).lstrip('0')
    return result or '0'


def remove_k_digits_optimal(num: str, k: int) -> str:
    """Monotonic stack: O(n) time and O(n) extra space."""
    stack: list[str] = []
    for digit in num:
        # A smaller current digit should replace larger preceding digits while
        # deletions remain. Each digit is pushed once and popped at most once.
        while k > 0 and stack and stack[-1] > digit:
            stack.pop()
            k -= 1
        stack.append(digit)
    if k > 0:
        # An increasing suffix is best shortened at its right end.
        del stack[-k:]
    return ''.join(stack).lstrip('0') or '0'


class Solution:
    def removeKdigits(self, num: str, k: int) -> str:
        return remove_k_digits_optimal(num, k)


def main() -> None:
    examples = [
        ('1432219', 3, '1219'), ('10200', 1, '200'), ('10', 2, '0'),
        ('0', 1, '0'), ('1111', 2, '11'), ('12345', 2, '123'),
        ('54321', 2, '321'), ('1000', 1, '0'), ('112', 1, '11'),
    ]
    for num, k, expected in examples:
        assert remove_k_digits_straightforward(num, k) == expected
        assert remove_k_digits_optimal(num, k) == expected
        assert Solution().removeKdigits(num, k) == expected

    def check(num: str, k: int) -> None:
        # Independent oracle enumerates all choices of surviving positions.
        candidates = [''.join(num[i] for i in indices)
                      for indices in combinations(range(len(num)), len(num) - k)]
        expected = min(candidates).lstrip('0') or '0'
        assert remove_k_digits_straightforward(num, k) == expected, (num, k)
        assert remove_k_digits_optimal(num, k) == expected, (num, k)

    count = 0
    for length in range(1, 7):
        for digits in product('012', repeat=length):
            num = ''.join(digits)
            if length > 1 and num[0] == '0':
                continue
            for k in range(1, length + 1):
                check(num, k)
                count += 1
    rng = Random(402)
    for _ in range(200):
        size = rng.randint(1, 10)
        num = str(rng.randint(1, 9)) + ''.join(str(rng.randrange(10)) for _ in range(size - 1))
        check(num, rng.randint(1, size))
    assert remove_k_digits_optimal('9' * 100_000, 50_000) == '9' * 50_000
    assert remove_k_digits_optimal('1' + '0' * 99_999, 1) == '0'
    assert remove_k_digits_optimal('9' * 100_000, 100_000) == '0'
    print(f'402: examples, {count} exhaustive cases, 200 random cases, and bounds passed')


if __name__ == '__main__':
    main()
