"""451. Sort Characters By Frequency — Medium.
https://leetcode.com/problems/sort-characters-by-frequency/
Constraints: 1..500,000 characters, English letters and digits.
Tied character groups may appear in any order.
"""
from collections import Counter
from itertools import groupby, product


def straightforward(s):
    """Count, then sort every character: O(n log n) time, O(n) space."""
    counts = {}
    for character in s:
        if character not in counts:
            counts[character] = 0
        counts[character] += 1
    characters = list(s)
    # A secondary key groups equal-frequency characters together.
    characters.sort(key=lambda character: (-counts[character], character))
    result = []
    for character in characters:
        result.append(character)
    return ''.join(result)


class Solution:
    def frequencySort(self, s):
        """Sort only distinct characters: O(n+u log u) time, O(n+u) space.

        Here u <= 62, so time is O(n), optimal for producing n characters.
        Space includes the constructed output and temporary string chunks.
        """
        counts = Counter(s)
        ordered = sorted(counts, key=lambda character: (-counts[character], character))
        return ''.join(character * counts[character] for character in ordered)


def main():
    def check(s):
        for result in (straightforward(s), Solution().frequencySort(s)):
            assert Counter(result) == Counter(s)
            groups = [(character, len(list(run))) for character, run in groupby(result)]
            assert len(groups) == len(set(s))
            sizes = [size for _,size in groups]
            assert sizes == sorted(sizes, reverse=True)

    for s in ('tree', 'cccaaa', 'Aabb', 'x', '0123456789', 'aA00'):
        check(s)
    for size in range(1,8):
        for characters in product('aA0', repeat=size):
            check(''.join(characters))
    check('a'*500000)
    check('aA0bB1'*83333 + 'zz')
    print('451: examples, 3279 exhaustive strings, and length-500000 cases passed')


if __name__ == '__main__':
    main()
