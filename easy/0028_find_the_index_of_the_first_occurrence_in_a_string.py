"""28. Find the Index of the First Occurrence in a String — Easy.
https://leetcode.com/problems/find-the-index-of-the-first-occurrence-in-a-string/
Constraints: both lengths 1..10^4; lowercase English letters.
"""
from itertools import product


def straightforward(haystack: str, needle: str) -> int:
    """Try each starting position: O(n*m) time, O(1) extra space."""
    for start in range(len(haystack) - len(needle) + 1):
        matched = True
        for offset in range(len(needle)):
            if haystack[start + offset] != needle[offset]:
                matched = False
                break
        if matched:
            return start
    return -1


def optimal(haystack: str, needle: str) -> int:
    """KMP: O(n+m) time and O(m) space; never rescan the text."""
    if not needle:  # Defensive extension beyond the constraints.
        return 0
    lps = [0] * len(needle)
    matched = 0
    for i in range(1, len(needle)):
        while matched and needle[i] != needle[matched]:
            matched = lps[matched - 1]
        if needle[i] == needle[matched]:
            matched += 1
        lps[i] = matched
    matched = 0
    for i, char in enumerate(haystack):
        # Retain the longest prefix that is also a suffix of the match.
        while matched and char != needle[matched]:
            matched = lps[matched - 1]
        if char == needle[matched]:
            matched += 1
        if matched == len(needle):
            return i - len(needle) + 1
    return -1


class Solution:
    def strStr(self, haystack: str, needle: str) -> int:
        return optimal(haystack, needle)


def main() -> None:
    cases = [('sadbutsad', 'sad', 0), ('leetcode', 'leeto', -1),
             ('a', 'a', 0), ('a', 'aa', -1), ('aaaaab', 'aaab', 2),
             ('abababac', 'ababac', 2), ('abc', 'c', 2), ('abc', '', 0)]
    for text, pattern, expected in cases:
        assert straightforward(text, pattern) == expected
        assert optimal(text, pattern) == expected
        assert Solution().strStr(text, pattern) == expected
    # Independent built-in search oracle, including overlapping prefixes.
    words = [''.join(p) for n in range(1, 7) for p in product('ab', repeat=n)]
    for text in words:
        for pattern in words:
            expected = text.find(pattern)
            assert straightforward(text, pattern) == expected
            assert optimal(text, pattern) == expected
    for text, pattern in [('a' * 10000, 'b'), ('a' * 9999 + 'b', 'a' * 10000)]:
        assert straightforward(text, pattern) == text.find(pattern)
        assert optimal(text, pattern) == text.find(pattern)
    print('28: examples, 15876 exhaustive pairs, and boundary checks passed')


if __name__ == '__main__':
    main()
