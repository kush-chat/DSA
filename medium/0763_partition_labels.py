"""763. Partition Labels — Medium.
https://leetcode.com/problems/partition-labels/
Constraints: 1..500 lowercase English letters.
"""
from itertools import product


def straightforward(s):
    """Test each cut using prefix/suffix sets: O(n**2) time, O(n) space."""
    lengths = []
    start = 0
    for boundary in range(1, len(s) + 1):
        left_letters = set()
        right_letters = set()
        for index in range(boundary):
            left_letters.add(s[index])
        for index in range(boundary, len(s)):
            right_letters.add(s[index])
        shared = left_letters.intersection(right_letters)
        if not shared:
            lengths.append(boundary - start)
            start = boundary
    return lengths


class Solution:
    def partitionLabels(self, s):
        """Last-occurrence greedy: O(n) time, O(1) space excluding output.

        The alphabet has 26 letters. A part cannot end before the last
        occurrence of any letter encountered; the first feasible end is safe.
        """
        last = {letter: index for index, letter in enumerate(s)}
        start = end = 0
        lengths = []
        for index, letter in enumerate(s):
            end = max(end, last[letter])
            if index == end:
                lengths.append(end - start + 1)
                start = index + 1
        return lengths


def main():
    def check(s, expected):
        assert straightforward(s) == expected
        assert Solution().partitionLabels(s) == expected

    check('ababcbacadefegdehijhklij', [9,7,8])
    check('eccbbbbdec', [10])
    check('a', [1])
    check('abcdefghijklmnopqrstuvwxyz', [1]*26)
    # Enumerate every partition and select the valid one with most parts.
    def oracle(s):
        best = []
        for mask in range(1 << (len(s)-1)):
            ends = [i+1 for i in range(len(s)-1) if mask >> i & 1] + [len(s)]
            seen, lengths, start = set(), [], 0
            for end in ends:
                letters = set(s[start:end])
                if seen & letters:
                    break
                seen.update(letters)
                lengths.append(end-start)
                start = end
            else:
                if len(lengths) > len(best):
                    best = lengths
        return best

    for size in range(1, 8):
        for letters in product('abc', repeat=size):
            s = ''.join(letters)
            check(s, oracle(s))
    check('a'*500, [500])
    check('a'*250 + 'b'*250, [250,250])
    print('763: examples, 3279 exhaustive strings, and length-500 boundaries passed')


if __name__ == '__main__':
    main()
