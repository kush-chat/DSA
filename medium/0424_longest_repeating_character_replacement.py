"""424. Longest Repeating Character Replacement — Medium.

https://leetcode.com/problems/longest-repeating-character-replacement/
Constraints: 1 <= len(s) <= 100000; uppercase English letters; 0 <= k <= len(s).
"""


def replacement_straightforward(s: str, k: int) -> int:
    """Extend each start independently. O(n^2) time, O(26) auxiliary space."""
    best = 0
    for left in range(len(s)):
        counts = [0] * 26
        largest = 0
        for right in range(left, len(s)):
            index = ord(s[right]) - ord('A')
            counts[index] += 1
            largest = max(largest, counts[index])
            length = right - left + 1
            changes = length - largest
            if changes > k:
                # Extending cannot reduce the number of required replacements.
                break
            best = max(best, length)
    return best


def replacement_optimal(s: str, k: int) -> int:
    """Sliding window: O(26*n) = O(n) time and O(26) = O(1) space."""
    counts = [0] * 26
    left = best = 0
    for right, character in enumerate(s):
        counts[ord(character) - ord('A')] += 1
        # Recompute the actual maximum over the fixed alphabet. The window
        # is always valid after shrinking, even if its most common letter changes.
        while right - left + 1 - max(counts) > k:
            counts[ord(s[left]) - ord('A')] -= 1
            left += 1
        best = max(best, right - left + 1)
    return best


class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        return replacement_optimal(s, k)


def main() -> None:
    from itertools import product
    from random import Random

    def oracle(s, k):
        # Independently choose the final letter and count mismatches in every
        # substring. A useful final letter must occur in the original string.
        best = 0
        for target in set(s):
            for left in range(len(s)):
                for end in range(left + 1, len(s) + 1):
                    if sum(c != target for c in s[left:end]) <= k:
                        best = max(best, end - left)
        return best

    def check(s, k, expected=None, methods=None):
        if expected is None:
            expected = oracle(s, k)
        if methods is None:
            methods = (replacement_straightforward, replacement_optimal,
                       Solution().characterReplacement)
        for solve in methods:
            assert solve(s, k) == expected, (solve.__name__, s[:40], k)

    check('ABAB', 2, 4)
    check('AABABBA', 1, 4)
    cases = 0
    for length in range(1, 7):
        for letters in product('ABC', repeat=length):
            s = ''.join(letters)
            for k in range(length + 1):
                check(s, k)
                cases += 1
    rng = Random(424)
    for _ in range(100):
        s = ''.join(rng.choice('ABCDEFGHIJKLMNOPQRSTUVWXYZ')
                    for _ in range(rng.randint(1, 15)))
        check(s, rng.randint(0, len(s)))
    check('AZ' * 50000, 0, 1)  # Both approaches execute at maximum length.
    fast = (replacement_optimal, Solution().characterReplacement)
    check('Z' * 100000, 0, 100000, fast)
    check('AZ' * 50000, 100000, 100000, fast)
    check('AZ' * 50000, 1, 3, fast)
    print(f'Character Replacement: {cases} exhaustive cases, 100 random cases, and bounds passed.')


if __name__ == '__main__':
    main()
