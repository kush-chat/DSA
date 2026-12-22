"""621. Task Scheduler — Medium.
https://leetcode.com/problems/task-scheduler/
Constraints: 1..10000 uppercase tasks; cooldown n in 0..100.
"""
from collections import Counter
from functools import lru_cache
from itertools import product


def straightforward(tasks: list[str], n: int) -> int:
    """Greedy interval simulation: O(T+26*L) time, O(26) space.

    T is task count; L is schedule length including idle intervals.
    """
    remaining = Counter(tasks)
    ready = {label: 0 for label in remaining}
    time = 0
    unfinished = len(tasks)
    while unfinished:
        chosen = None
        for label in remaining:
            if remaining[label] == 0 or ready[label] > time:
                continue
            if chosen is None or remaining[label] > remaining[chosen]:
                chosen = label
        if chosen is not None:
            remaining[chosen] -= 1
            unfinished -= 1
            ready[chosen] = time + n + 1
        # If no task is ready, this interval is necessarily idle.
        time += 1
    return time


def optimal(tasks: list[str], n: int) -> int:
    """Frequency frame bound: O(T) time and O(26) space."""
    counts = Counter(tasks)
    largest = max(counts.values())
    tied = sum(count == largest for count in counts.values())
    # The most frequent labels need largest-1 frames of width n+1,
    # then a final group of tied labels. Other tasks fill or extend frames.
    return max(len(tasks), (largest - 1) * (n + 1) + tied)


class Solution:
    def leastInterval(self, tasks: list[str], n: int) -> int:
        return optimal(tasks, n)


def main() -> None:
    def check(tasks: list[str], n: int, expected: int) -> None:
        before = tasks[:]
        assert straightforward(tasks, n) == expected
        assert optimal(tasks, n) == expected
        assert Solution().leastInterval(tasks, n) == expected
        assert tasks == before
    check(list('AAABBB'), 2, 8)
    check(list('ACABDB'), 1, 6)
    check(list('AAABBB'), 3, 10)
    check(list('AAAA'), 0, 4)
    count = 0
    for n in range(4):
        @lru_cache(None)
        def oracle(remaining: tuple, cooldowns: tuple) -> int:
            if not any(remaining):
                return 0
            available = [i for i in range(3) if remaining[i] and cooldowns[i] == 0]
            next_cooldowns = tuple(max(0, c - 1) for c in cooldowns)
            if not available:
                return 1 + oracle(remaining, next_cooldowns)
            answers = []
            for i in available:
                rest = list(remaining)
                rest[i] -= 1
                cool = list(next_cooldowns)
                cool[i] = n
                answers.append(1 + oracle(tuple(rest), tuple(cool)))
            return min(answers)
        for frequencies in product(range(4), repeat=3):
            if not any(frequencies):
                continue
            tasks = [label for label, amount in zip('ABC', frequencies) for _ in range(amount)]
            check(tasks, n, oracle(frequencies, (0,0,0)))
            count += 1
    check(['A'] * 10000, 100, 9999 * 101 + 1)
    check(list('ABCDEFGHIJKLMNOPQRSTUVWXYZ') * 384, 0, 26 * 384)
    print(f'621: {count} exhaustive frequency/cooldown cases, examples and boundaries passed')


if __name__ == '__main__':
    main()
