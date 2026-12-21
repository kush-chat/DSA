"""72. Edit Distance — Medium.
https://leetcode.com/problems/edit-distance/
Constraints: lengths 0..500; lowercase English letters.
"""
from collections import deque
from itertools import product


def straightforward(word1: str, word2: str) -> int:
    """Full prefix table: O(m*n) time, O((m+1)*(n+1)) space."""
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
                deletion = dp[i - 1][j] + 1
                insertion = dp[i][j - 1] + 1
                replacement = dp[i - 1][j - 1] + 1
                dp[i][j] = min(deletion, insertion, replacement)
    return dp[m][n]


def optimal(word1: str, word2: str) -> int:
    """Rolling prefix table: O(m*n) time, O(min(m,n)+1) space.

    Empty-input initialization takes O(m+n) time when one length is zero.
    """
    if len(word1) < len(word2):
        word1, word2 = word2, word1
    dp = list(range(len(word2) + 1))
    for i, a in enumerate(word1, 1):
        diagonal = dp[0]
        dp[0] = i
        for j, b in enumerate(word2, 1):
            above = dp[j]
            dp[j] = diagonal if a == b else 1 + min(above, dp[j - 1], diagonal)
            diagonal = above  # Preserve the previous row before overwriting.
    return dp[-1]


class Solution:
    def minDistance(self, word1: str, word2: str) -> int:
        return optimal(word1, word2)


def main() -> None:
    def check(a: str, b: str, expected: int) -> None:
        assert straightforward(a, b) == expected
        assert optimal(a, b) == expected
        assert Solution().minDistance(a, b) == expected
    for a, b, expected in [('horse','ros',3), ('intention','execution',5),
                           ('','',0), ('','abc',3), ('abc','',3), ('a','b',1)]:
        check(a, b, expected)
    words = [''.join(p) for n in range(4) for p in product('ab', repeat=n)]
    # Independent shortest-path oracle on actual strings and edit operations.
    for source in words:
        distances = {source: 0}
        queue = deque([source])
        while queue:
            s = queue.popleft()
            neighbors = {s[:i] + s[i+1:] for i in range(len(s))}
            neighbors.update(s[:i] + c + s[i+1:] for i in range(len(s)) for c in 'ab')
            if len(s) < 3:
                neighbors.update(s[:i] + c + s[i:] for i in range(len(s)+1) for c in 'ab')
            for t in neighbors:
                if t not in distances:
                    distances[t] = distances[s] + 1
                    queue.append(t)
        for target in words:
            check(source, target, distances[target])
    check('a'*500, 'b'*500, 500)
    check('ab'*250, 'ab'*250, 0)
    print('72: 225 exhaustive shortest-path comparisons, examples and boundaries passed')


if __name__ == '__main__':
    main()
