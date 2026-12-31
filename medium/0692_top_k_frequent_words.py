"""692. Top K Frequent Words — Medium.
https://leetcode.com/problems/top-k-frequent-words/
Constraints: 1..500 words, each 1..10 lowercase letters;
1 <= k <= number of distinct words. Input is preserved.
"""
from collections import Counter
from heapq import nsmallest
from itertools import product


def straightforward(words, k):
    """Count then sort all unique words: O(n+u log u) time, O(u) space.

        Word lengths are bounded by 10; comparisons/hashing are bounded.
        """
    counts = {}
    for word in words:
        if word in counts:
            counts[word] += 1
        else:
            counts[word] = 1
    ranked = []
    for word, frequency in counts.items():
        ranked.append((-frequency, word))
    ranked.sort()
    answer = []
    for index in range(k):
        answer.append(ranked[index][1])
    return answer


class Solution:
    def topKFrequent(self, words, k):
        """Bounded heap selection: O(n+u log(k+1)) time, O(u+k) space.

        nsmallest keeps the best k keys and returns them sorted. When k=u,
        its sorting fast path has the same O(u log u) bound. For k=1 it
        uses a linear scan. Word lengths are bounded by the constraints.
        """
        counts = Counter(words)
        # Smaller keys rank first: higher frequency, then smaller spelling.
        return nsmallest(k, counts, key=lambda word: (-counts[word], word))


def main():
    def check(words, k, expected):
        before = list(words)
        assert straightforward(words, k) == expected
        assert Solution().topKFrequent(words, k) == expected
        assert list(words) == before

    check(['i','love','leetcode','i','love','coding'], 2, ['i','love'])
    check(['the','day','is','sunny','the','the','the','sunny','is','is'],
          4, ['the','is','sunny','day'])
    check(['z','aa','a'], 2, ['a','aa'])
    check(['a'], 1, ['a'])
    # Independent ranking oracle counts how many words outrank each word.
    for size in range(1,8):
        for words in product(('a','aa','b'), repeat=size):
            unique = set(words)
            ranked = [None]*len(unique)
            for word in unique:
                rank = sum(words.count(other) > words.count(word) or
                           (words.count(other) == words.count(word) and other < word)
                           for other in unique)
                ranked[rank] = word
            for k in range(1,len(unique)+1):
                check(words, k, ranked[:k])
    words = ['a'+chr(97+i//26)+chr(97+i%26) for i in range(500)]
    check(words, 500, words)
    check(list(reversed(words)), 1, [words[0]])
    check(['abcdefghij']*500, 1, ['abcdefghij'])
    print('692: examples, exhaustive short word arrays, and 500-word boundaries passed')


if __name__ == '__main__':
    main()
