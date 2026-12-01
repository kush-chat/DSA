"""91. Decode Ways — Medium.

https://leetcode.com/problems/decode-ways/
Constraints: 1..100 decimal digits, possibly leading zeros; answer fits int32.
Only codes 1..26 are valid. A zero cannot stand alone or start a code.
"""


def decode_straightforward(s: str) -> int:
    """Store the count for every prefix. O(n) time and O(n) space."""
    counts = [0] * (len(s) + 1)
    counts[0] = 1  # One way to decode the empty prefix before the first code.
    for end in range(1, len(s) + 1):
        single = int(s[end - 1])
        if 1 <= single <= 9:
            counts[end] += counts[end - 1]
        if end >= 2:
            first_digit = int(s[end - 2])
            second_digit = int(s[end - 1])
            pair = first_digit * 10 + second_digit
            if 10 <= pair <= 26:
                counts[end] += counts[end - 2]
    return counts[len(s)]


def decode_optimal(s: str) -> int:
    """Keep only the previous two counts. O(n) time and O(1) space."""
    two_back = 1
    one_back = int(s[0] != "0")
    for index in range(1, len(s)):
        current = one_back if s[index] != "0" else 0
        if s[index - 1] == "1" or (s[index - 1] == "2" and s[index] <= "6"):
            current += two_back
        # Update together so both transitions use the old prefix counts.
        two_back, one_back = one_back, current
    return one_back


class Solution:
    def numDecodings(self, s: str) -> int:
        return decode_optimal(s)


def main() -> None:
    from itertools import product

    solvers = (decode_straightforward, decode_optimal, Solution().numDecodings)

    def check(s: str, expected: int) -> None:
        for solve in solvers:
            assert solve(s) == expected, (solve.__name__, s, expected)

    for s, expected in [("12", 2), ("226", 3), ("06", 0), ("0", 0),
                        ("10", 1), ("20", 1), ("30", 0), ("100", 0),
                        ("101", 1), ("11106", 2), ("27", 1), ("1", 1)]:
        check(s, expected)

    # Independent oracle: enumerate every placement of cuts, then validate
    # every resulting token against the literal codebook.
    codebook = {str(value) for value in range(1, 27)}

    def oracle(s: str) -> int:
        count = 0
        for cuts in range(1 << (len(s) - 1)):
            start = 0
            valid = True
            for end in range(1, len(s) + 1):
                if end == len(s) or cuts & (1 << (end - 1)):
                    if s[start:end] not in codebook:
                        valid = False
                        break
                    start = end
            if valid:
                count += 1
        return count

    checked = 0
    for size in range(1, 7):
        for digits in product("0126", repeat=size):
            s = "".join(digits)
            check(s, oracle(s))
            checked += 1
    # Length bounds with valid int32 results, plus a near-limit count.
    check("10" * 50, 1)
    check("3" * 100, 1)
    check("0" + "3" * 99, 0)
    check("1" * 45, 1836311903)
    print(f"Decode Ways: examples, {checked} exhaustive strings, and bounds passed.")


if __name__ == '__main__':
    main()
