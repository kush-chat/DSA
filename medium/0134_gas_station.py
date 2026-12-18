"""134. Gas Station — Medium.
https://leetcode.com/problems/gas-station/
Constraints: equal lengths 1..10^5; values 0..10^4; valid start is unique.
"""
from itertools import product


def straightforward(gas: list[int], cost: list[int]) -> int:
    """Simulate every start: O(n^2) time and O(1) extra space."""
    n = len(gas)
    for start in range(n):
        tank = 0
        completed = True
        for distance in range(n):
            station = (start + distance) % n
            tank += gas[station]
            tank -= cost[station]
            if tank < 0:
                completed = False
                break
        if completed:
            return start
    return -1


def optimal(gas: list[int], cost: list[int]) -> int:
    """Discard failed segments: O(n) time and O(1) extra space."""
    total = tank = start = 0
    for i in range(len(gas)):
        difference = gas[i] - cost[i]
        total += difference
        tank += difference
        if tank < 0:
            # Every start in this segment fails by i: earlier partial sums
            # were nonnegative, so starting later cannot improve this deficit.
            start = i + 1
            tank = 0
    # A nonnegative total lets the surviving segment complete the wraparound.
    return start if total >= 0 else -1


class Solution:
    def canCompleteCircuit(self, gas: list[int], cost: list[int]) -> int:
        return optimal(gas, cost)


def main() -> None:
    cases = [([1, 2, 3, 4, 5], [3, 4, 5, 1, 2], 3),
             ([2, 3, 4], [3, 4, 3], -1), ([0], [0], 0),
             ([0], [1], -1), ([2], [1], 0)]
    for gas, cost, expected in cases:
        assert straightforward(gas, cost) == expected
        assert optimal(gas, cost) == expected
        assert Solution().canCompleteCircuit(gas, cost) == expected
    checked = 0
    for n in range(1, 7):
        for differences in product((-1, 0, 1), repeat=n):
            gas = [max(d, 0) for d in differences]
            cost = [max(-d, 0) for d in differences]
            # Independent prefix-sum oracle, also checking nonunique inputs.
            valid = []
            for start in range(n):
                route = differences[start:] + differences[:start]
                if all(sum(route[:k]) >= 0 for k in range(1, n + 1)):
                    valid.append(start)
            for solve in (straightforward, optimal):
                answer = solve(gas, cost)
                assert answer in valid if valid else answer == -1
            checked += 1
    gas, cost = [10000] * 100000, [9999] * 100000
    assert straightforward(gas, cost) == optimal(gas, cost) == 0
    print(f'134: {checked} exhaustive cases, examples and length boundary passed')


if __name__ == '__main__':
    main()
