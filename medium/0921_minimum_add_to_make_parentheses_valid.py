"""921. Minimum Add to Make Parentheses Valid — Medium.
https://leetcode.com/problems/minimum-add-to-make-parentheses-valid/
Constraints: 1..1000 characters, each '(' or ')'.
"""
from itertools import product


def straightforward(s):
    """Keep unmatched parentheses in a stack: O(n) time and space."""
    unmatched = []
    for character in s:
        if character == '(':
            unmatched.append(character)
        else:
            if unmatched and unmatched[-1] == '(':
                unmatched.pop()
            else:
                unmatched.append(character)
    additions = 0
    for character in unmatched:
        # Every remaining character needs exactly one inserted partner.
        additions += 1
    return additions


class Solution:
    def minAddToMakeValid(self, s):
        """Count unmatched opens and required opens: O(n) time, O(1) space."""
        opens = additions = 0
        for character in s:
            if character == '(':
                opens += 1
            elif opens:
                opens -= 1
            else:
                # A future '(' cannot match this ')'; insert one before it.
                additions += 1
        return additions + opens


def main():
    def check(s, expected):
        assert straightforward(s) == expected
        assert Solution().minAddToMakeValid(s) == expected

    check('())', 1)
    check('(((', 3)
    check('()()', 0)
    check(')(', 2)
    check('(', 1)
    check(')', 1)
    # Independent interval DP: pair the first character with an insertion
    # or an existing closing character, then solve the resulting intervals.
    def oracle(s):
        n = len(s)
        dp = [[0]*(n+1) for _ in range(n+1)]
        for length in range(1,n+1):
            for left in range(n-length+1):
                right = left+length
                dp[left][right] = 1 + dp[left+1][right]
                if s[left] == '(':
                    for close in range(left+1,right):
                        if s[close] == ')':
                            dp[left][right] = min(dp[left][right],
                                dp[left+1][close] + dp[close+1][right])
        return dp[0][n]

    for size in range(1, 11):
        for characters in product('()', repeat=size):
            s = ''.join(characters)
            check(s, oracle(s))
    check('('*1000, 1000)
    check(')'*500 + '('*500, 1000)
    check('('*500 + ')'*500, 0)
    print('921: examples, 2046 exhaustive strings, and length-1000 boundaries passed')


if __name__ == '__main__':
    main()
