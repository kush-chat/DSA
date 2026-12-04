"""22. Generate Parentheses — Medium.

https://leetcode.com/problems/generate-parentheses/
Constraint: 1 <= n <= 8. Return every well-formed string of n parenthesis pairs.
"""


def generate_straightforward(n: int) -> list[str]:
    """Enumerate all strings, then validate. O(n*4^n) time.

    O(n) auxiliary space, excluding O(n*C_n) output; C_n is Catalan(n).
    """
    result: list[str] = []
    for mask in range(1 << (2 * n)):
        candidate: list[str] = []
        for position in range(2 * n):
            candidate.append("(" if mask & (1 << position) else ")")
        balance = 0
        valid = True
        for character in candidate:
            if character == "(":
                balance += 1
            else:
                balance -= 1
            if balance < 0:
                valid = False
                break
        if valid and balance == 0:
            result.append("".join(candidate))
    return result


def generate_optimal(n: int) -> list[str]:
    """Build only valid prefixes. O(n*C_n) time, O(n) auxiliary space.

    Output itself occupies O(n*C_n) space and requires that much writing time.
    """
    result: list[str] = []
    path: list[str] = []

    def visit(opened: int, closed: int) -> None:
        if closed == n:
            result.append("".join(path))
            return
        if opened < n:
            path.append("(")
            visit(opened + 1, closed)
            path.pop()
        if closed < opened:
            # A closing parenthesis must match an already-open pair.
            path.append(")")
            visit(opened, closed + 1)
            path.pop()

    visit(0, 0)
    return result


class Solution:
    def generateParenthesis(self, n: int) -> list[str]:
        return generate_optimal(n)


def main() -> None:
    from math import comb

    solvers = (generate_straightforward, generate_optimal,
               Solution().generateParenthesis)
    examples = {1: {"()"}, 3: {"((()))", "(()())", "(())()", "()(())", "()()()"}}
    # Independent grammar oracle: every nonempty balanced string has a unique
    # decomposition '(' + inside + ')' + suffix for its first matched pair.
    grammar = [{""}]
    for n in range(1, 9):
        expected = set()
        for inside_size in range(n):
            for inside in grammar[inside_size]:
                for suffix in grammar[n - 1 - inside_size]:
                    expected.add("(" + inside + ")" + suffix)
        grammar.append(expected)
        assert len(expected) == comb(2 * n, n) // (n + 1)
        if n in examples:
            assert expected == examples[n]
        for solve in solvers:
            result = solve(n)
            assert len(result) == len(set(result)), "Duplicate strings"
            assert set(result) == expected, (solve.__name__, n)
            for value in result:
                assert len(value) == 2 * n
                # Repeated cancellation is another check of well-formedness.
                reduced = value
                while "()" in reduced:
                    reduced = reduced.replace("()", "")
                assert reduced == ""
    print("Generate Parentheses: all 8 allowed sizes and exact output sets passed.")


if __name__ == '__main__':
    main()
