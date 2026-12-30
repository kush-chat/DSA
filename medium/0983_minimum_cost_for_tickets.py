"""983. Minimum Cost For Tickets — Medium.
https://leetcode.com/problems/minimum-cost-for-tickets/
Constraints: 1..365 strictly increasing travel days in 1..365;
three costs in 1..1000 for durations 1, 7, 30. Inputs are preserved.
"""
from collections import deque
from itertools import product


def straightforward(days, costs):
    """Calendar DP: O(D+n) time and O(D+n) space, D=last day."""
    travel = set(days)
    best = [0] * (days[-1] + 1)
    for day in range(1, days[-1] + 1):
        if day not in travel:
            best[day] = best[day - 1]
            continue
        candidates = []
        for duration, price in zip((1,7,30), costs):
            previous_day = max(0, day - duration)
            candidates.append(best[previous_day] + price)
        best[day] = min(candidates)
    return best[-1]


class Solution:
    def mincostTickets(self, days, costs):
        """Queues of active offers: O(n) time, O(30) auxiliary space."""
        week, month = deque(), deque()
        total = 0
        for day in days:
            while week and week[0][0] <= day:
                week.popleft()
            while month and month[0][0] <= day:
                month.popleft()
            # Costs are based on travel strictly before today's purchase.
            week.append((day + 7, total + costs[1]))
            month.append((day + 30, total + costs[2]))
            # Prefix optimum never decreases, so oldest active offers are cheapest.
            total = min(total + costs[0], week[0][1], month[0][1])
        return total


def main():
    def check(days, costs, expected):
        before = days[:], costs[:]
        assert straightforward(days, costs) == expected
        assert Solution().mincostTickets(days, costs) == expected
        assert (days, costs) == before

    check([1,4,6,7,8,20], [2,7,15], 11)
    check([1,2,3,4,5,6,7,8,9,10,30,31], [2,7,15], 17)
    check([365], [1000,2,1], 1)
    # Independent exhaustive purchase tree starting at first uncovered day.
    def oracle(days, costs, index=0):
        if index == len(days):
            return 0
        answers = []
        for duration, price in zip((1,7,30), costs):
            following = index
            while following < len(days) and days[following] < days[index] + duration:
                following += 1
            answers.append(price + oracle(days, costs, following))
        return min(answers)

    candidates = [1,2,7,8,29,30,31]
    for mask in range(1,128):
        days = [d for i,d in enumerate(candidates) if mask >> i & 1]
        for prices in product((1,4,10), repeat=3):
            costs = list(prices)
            check(days, costs, oracle(days, costs))
    check(list(range(1,366)), [1,1000,1000], 365)
    check(list(range(1,366)), [1000,1000,1], 13)
    check([1,8,31,365], [2,7,15], 8)
    print('983: examples, 3429 exhaustive purchase cases, and full-year boundaries passed')


if __name__ == '__main__':
    main()
