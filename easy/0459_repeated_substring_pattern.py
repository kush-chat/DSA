"""459. Repeated Substring Pattern — Easy.
https://leetcode.com/problems/repeated-substring-pattern/
Constraints: 1 <= len(s) <= 10^4; lowercase English letters.
"""
from itertools import product


def straightforward(s: str) -> bool:
    """Try all proper block lengths: O(n^2) upper bound, O(1) space."""
    n = len(s)
    for width in range(1, n // 2 + 1):
        if n % width:
            continue
        repeated = True
        for index in range(width, n):
            if s[index] != s[index % width]:
                repeated = False
                break
        if repeated:
            return True
    return False


def optimal(s: str) -> bool:
    """Prefix-function period test: O(n) time, O(n) extra space."""
    if not s:
        return False
    lps = [0] * len(s)
    matched = 0
    for i in range(1, len(s)):
        while matched and s[i] != s[matched]:
            matched = lps[matched - 1]
        if s[i] == s[matched]:
            matched += 1
        lps[i] = matched
    # A border gives period n-border. It tiles exactly only if it divides n.
    # A zero border would use the entire string, which is not repetition.
    period = len(s) - lps[-1]
    return lps[-1] > 0 and len(s) % period == 0


class Solution:
    def repeatedSubstringPattern(self, s: str) -> bool:
        return optimal(s)


def main() -> None:
    cases = [('abab', True), ('aba', False), ('abcabcabcabc', True),
             ('a', False), ('aa', True), ('abacaba', False),
             ('aaaaab', False), ('abcabcab', False)]
    for s, expected in cases:
        assert straightforward(s) == expected
        assert optimal(s) == expected
        assert Solution().repeatedSubstringPattern(s) == expected
    # Independent oracle explicitly constructs copies of every candidate block.
    for n in range(1, 11):
        for chars in product('ab', repeat=n):
            s = ''.join(chars)
            expected = any(s[:k] * (n // k) == s for k in range(1, n))
            assert straightforward(s) == expected
            assert optimal(s) == expected
    for s, expected in [('a' * 10000, True), ('ab' * 5000, True),
                        ('a' * 9999 + 'b', False)]:
        assert straightforward(s) == expected
        assert optimal(s) == expected
    print('459: examples, 2046 exhaustive strings, and boundary checks passed')


if __name__ == '__main__':
    main()
