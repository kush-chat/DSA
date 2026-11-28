"""150. Evaluate Reverse Polish Notation — Medium.

https://leetcode.com/problems/evaluate-reverse-polish-notation/
Constraints: 1..10000 tokens; operands -200..200; operators +, -, *, /.
Input is valid, divisors are nonzero, and all intermediate values fit int32.
Division truncates toward zero (unlike Python's // for negative quotients).
"""

from fractions import Fraction
from itertools import product


OPERATORS = {"+", "-", "*", "/"}


def apply_operator(left: int, right: int, operator: str) -> int:
    """Use integer arithmetic so division never loses precision."""
    if operator == "+":
        return left + right
    if operator == "-":
        return left - right
    if operator == "*":
        return left * right
    magnitude = abs(left) // abs(right)
    return -magnitude if (left < 0) != (right < 0) else magnitude


def eval_rpn_straightforward(tokens: list[str]) -> int:
    """Repeatedly reduce the first operator. O(n^2) time, O(n) space."""
    remaining = tokens.copy()
    while len(remaining) > 1:
        # Everything before the first operator is currently an operand.
        # Its two immediately preceding operands form a complete expression.
        operator_index = 0
        while remaining[operator_index] not in OPERATORS:
            operator_index += 1
        left = int(remaining[operator_index - 2])
        right = int(remaining[operator_index - 1])
        value = apply_operator(left, right, remaining[operator_index])
        # Replace the expression with its value; later operators can use it.
        # Scanning and shifting a list on every reduction costs quadratic time.
        remaining[operator_index - 2:operator_index + 1] = [str(value)]
    return int(remaining[0])


def eval_rpn_optimal(tokens: list[str]) -> int:
    """Evaluate each token once. O(n) time, O(n) auxiliary space."""
    values: list[int] = []
    for token in tokens:
        if token not in OPERATORS:
            values.append(int(token))
        else:
            # Pop the RIGHT operand first: subtraction/division are ordered.
            right = values.pop()
            left = values.pop()
            values.append(apply_operator(left, right, token))
    return values[0]


class Solution:
    def evalRPN(self, tokens: list[str]) -> int:
        return eval_rpn_optimal(tokens)


def main() -> None:
    solvers = (eval_rpn_straightforward, eval_rpn_optimal, Solution().evalRPN)

    def check(tokens: list[str], expected: int) -> None:
        for solve in solvers:
            original = tokens.copy()
            assert solve(tokens) == expected, (solve.__name__, tokens, expected)
            assert tokens == original, "The caller's token list must stay intact."

    check(["2", "1", "+", "3", "*"], 9)
    check(["4", "13", "5", "/", "+"], 6)
    check(["10", "6", "9", "3", "+", "-11", "*", "/", "*",
           "17", "+", "5", "+"], 22)
    for tokens, expected in [(["-200"], -200), (["0"], 0),
                             (["7", "-3", "/"], -2),
                             (["-7", "3", "/"], -2),
                             (["-7", "-3", "/"], 2),
                             (["-1", "2", "/"], 0),
                             (["2", "5", "-"], -3)]:
        check(tokens, expected)

    def oracle(a: int, b: int, op: str) -> int:
        # Fraction division followed by int independently checks truncation.
        if op == "/":
            return int(Fraction(a, b))
        return {"+": a + b, "-": a - b, "*": a * b}[op]

    checked = 0
    # Every ordered binary expression shape with three small operands.
    for a, b, c in product(range(-2, 3), repeat=3):
        for op1, op2 in product(("+", "-", "*", "/"), repeat=2):
            try:
                expected = oracle(oracle(a, b, op1), c, op2)
            except ZeroDivisionError:
                pass
            else:
                check([str(a), str(b), op1, str(c), op2], expected)
                checked += 1
            try:
                expected = oracle(a, oracle(b, c, op2), op1)
            except ZeroDivisionError:
                pass
            else:
                check([str(a), str(b), str(c), op2, op1], expected)
                checked += 1
    # A valid binary RPN expression has odd length; 9999 is the maximum.
    check(["1"] * 5000 + ["+"] * 4999, 5000)
    check(["1"] + ["1", "+"] * 4999, 5000)
    check(["200", "200", "*", "200", "*", "200", "*"], 1600000000)
    print(f"RPN: examples, {checked} exhaustive expressions, and bounds passed.")


if __name__ == '__main__':
    main()
