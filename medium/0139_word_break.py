"""139. Word Break — Medium.

https://leetcode.com/problems/word-break/
Constraints: 1..300 letters in s; 1..1000 unique words of length 1..20.
All letters are lowercase English. Dictionary words may be reused.
"""


def word_break_straightforward(s: str, word_dict: list[str]) -> bool:
    """Try all prefix splits. O(n^3 + D) time, O(n + D) space.

    D is total dictionary length. Python slicing/hashing costs O(slice length),
    so the O(n^2) split checks can take cubic time in the worst case.
    """
    words = set(word_dict)
    possible = [False] * (len(s) + 1)
    possible[0] = True
    for end in range(1, len(s) + 1):
        for start in range(end):
            if not possible[start]:
                continue
            candidate = s[start:end]
            if candidate in words:
                possible[end] = True
                break
    return possible[len(s)]


def word_break_optimal(s: str, word_dict: list[str]) -> bool:
    """Trie-guided DP. O(D + n*L) time, O(D + n) space.

    L is the longest word. Trie walks avoid creating and hashing substrings.
    """
    children: list[dict[str, int]] = [{}]
    terminal = [False]
    for word in word_dict:
        node = 0
        for character in word:
            if character not in children[node]:
                children[node][character] = len(children)
                children.append({})
                terminal.append(False)
            node = children[node][character]
        terminal[node] = True

    reachable = [False] * (len(s) + 1)
    reachable[0] = True
    for start in range(len(s)):
        if not reachable[start]:
            continue
        node = 0
        for end in range(start, len(s)):
            character = s[end]
            if character not in children[node]:
                break
            node = children[node][character]
            if terminal[node]:
                reachable[end + 1] = True
                if end + 1 == len(s):
                    return True
    return reachable[len(s)]


class Solution:
    def wordBreak(self, s: str, wordDict: list[str]) -> bool:
        return word_break_optimal(s, wordDict)


def main() -> None:
    from itertools import product

    solvers = (word_break_straightforward, word_break_optimal, Solution().wordBreak)

    def check(s: str, words: list[str], expected: bool) -> None:
        for solve in solvers:
            before = words.copy()
            assert solve(s, words) == expected, (solve.__name__, s, words)
            assert words == before

    check("leetcode", ["leet", "code"], True)
    check("applepenapple", ["apple", "pen"], True)
    check("catsandog", ["cats", "dog", "sand", "and", "cat"], False)
    check("a", ["a"], True)
    check("a", ["b"], False)
    check("aaaaaaa", ["aaaa", "aaa"], True)
    check("cars", ["car", "ca", "rs"], True)  # Greedy longest word fails.

    def oracle(s: str, words: list[str]) -> bool:
        # Exhaustive token-sequence search, independent of prefix DP or tries.
        if not s:
            return True
        for word in words:
            if s.startswith(word) and oracle(s[len(word):], words):
                return True
        return False

    vocabulary = ("a", "b", "aa", "ab", "ba", "bb")
    checked = 0
    for mask in range(1, 1 << len(vocabulary)):
        words = [word for i, word in enumerate(vocabulary) if mask & (1 << i)]
        for size in range(1, 7):
            for letters in product("ab", repeat=size):
                s = "".join(letters)
                check(s, words, oracle(s, words))
                checked += 1
    check("a" * 300, ["a" * 20], True)
    check("a" * 299 + "b", ["a" * i for i in range(1, 21)], False)
    # 1000 unique length-20 words, with only one matching s's alphabet.
    large = ["a" * 20]
    for letters in product("bcdefghijk", repeat=3):
        if len(large) == 1000:
            break
        large.append("".join(letters) + "z" * 17)
    check("a" * 300, large, True)
    check("a" * 299 + "b", large, False)
    print(f"Word Break: examples, {checked} exhaustive cases, and bounds passed.")


if __name__ == '__main__':
    main()
