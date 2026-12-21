"""583. Delete Operation for Two Strings — Medium.
https://leetcode.com/problems/delete-operation-for-two-strings/
Constraints: lengths 1..500; lowercase English letters.
"""
from itertools import product


def straightforward(word1: str, word2: str) -> int:
    """Full deletion-cost table: O(m*n) time and O(m*n) space."""
    m, n = len(word1), len(word2)
    dp = [[0] * (n + 1) for _ in range(m + 1)]
    for i in range(m + 1):
        dp[i][0] = i
    for j in range(n + 1):
        dp[0][j] = j
    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if word1[i - 1] == word2[j - 1]:
                dp[i][j] = dp[i - 1][j - 1]
            else:
                delete_first = 1 + dp[i - 1][j]
                delete_second = 1 + dp[i][j - 1]
                dp[i][j] = min(delete_first, delete_second)
    return dp[m][n]


def optimal(word1: str, word2: str) -> int:
    """Rolling LCS table: O(m*n) time and O(min(m,n)) space."""
    if len(word1) < len(word2):
        word1, word2 = word2, word1
    dp = [0] * (len(word2) + 1)
    for a in word1:
        diagonal = 0
        for j, b in enumerate(word2, 1):
            above = dp[j]
            if a == b:
                dp[j] = diagonal + 1
            else:
                dp[j] = max(above, dp[j - 1])
            diagonal = above
    # Keep a longest common subsequence; delete everything else on both sides.
    return len(word1) + len(word2) - 2 * dp[-1]


class Solution:
    def minDistance(self, word1: str, word2: str) -> int:
        return optimal(word1, word2)


def main() -> None:
    def check(a: str, b: str, expected: int) -> None:
        assert straightforward(a, b) == expected
        assert optimal(a, b) == expected
        assert Solution().minDistance(a, b) == expected
    for a, b, expected in [('sea','eat',2), ('leetcode','etco',4),
                           ('a','a',0), ('a','b',2), ('aaa','a',2)]:
        check(a, b, expected)
    words = [''.join(p) for n in range(1,5) for p in product('ab', repeat=n)]
    subsequences = {}
    for word in words:
        subsequences[word] = {''.join(word[i] for i in range(len(word)) if mask & (1 << i))
                              for mask in range(1 << len(word))}
    for a in words:
        for b in words:
            # Enumerate all possible retained strings, independently of DP.
            retained = max(map(len, subsequences[a] & subsequences[b]))
            check(a, b, len(a) + len(b) - 2 * retained)
    check('a'*500, 'b'*500, 1000)
    check('ab'*250, 'ab'*250, 0)
    check('a'*500, 'a', 499)
    print('583: 900 exhaustive subsequence comparisons, examples and boundaries passed')


if __name__ == '__main__':
    main()
