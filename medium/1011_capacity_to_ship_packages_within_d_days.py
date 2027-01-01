"""1011. Capacity To Ship Packages Within D Days — Medium.
https://leetcode.com/problems/capacity-to-ship-packages-within-d-days/
Constraints: 1 <= days <= n <= 50,000; weights in 1..500.
Package order must be preserved; neither solution modifies weights.
"""
from itertools import product


def straightforward(weights, days):
    """Scan capacities with greedy packing: O(n*S) time, O(1) space.

        S=sum(weights). Exact endpoint cases avoid needless scanning.
        """
    total = sum(weights)
    largest = max(weights)
    if days == 1:
        return total
    if days == len(weights):
        return largest
    lower = max(largest, (total + days - 1) // days)
    for capacity in range(lower, total + 1):
        used = 1
        load = 0
        for weight in weights:
            if load + weight > capacity:
                used += 1
                load = 0
            load += weight
        if used <= days:
            return capacity
    raise AssertionError('Total weight is always feasible')


class Solution:
    def shipWithinDays(self, weights, days):
        """Binary search capacity: O(n log S) time, O(1) space."""
        low, high = max(weights), sum(weights)
        while low < high:
            capacity = (low + high) // 2
            used, load = 1, 0
            for weight in weights:
                if load + weight > capacity:
                    used += 1
                    load = 0
                load += weight
            # Greedy takes the longest legal prefix each day, minimizing days.
            if used <= days:
                high = capacity
            else:
                low = capacity + 1
        return low


def main():
    def check(weights, days, expected):
        before = list(weights)
        assert straightforward(weights, days) == expected
        assert Solution().shipWithinDays(weights, days) == expected
        assert list(weights) == before

    check([1,2,3,4,5,6,7,8,9,10], 5, 15)
    check([3,2,2,4,1,4], 3, 6)
    check([1,2,3,1,1], 4, 3)
    check([500], 1, 500)
    for size in range(1,7):
        for weights in product((1,2,3), repeat=size):
            # Independent oracle enumerates every contiguous partition.
            best = [sum(weights)]*(size+1)
            for mask in range(1 << (size-1)):
                groups, load, peak = 1, weights[0], 0
                for i in range(1,size):
                    if mask >> (i-1) & 1:
                        peak = max(peak,load)
                        groups += 1
                        load = 0
                    load += weights[i]
                best[groups] = min(best[groups], max(peak,load))
            for days in range(1,size+1):
                check(weights, days, min(best[1:days+1]))
    check([500]*50000, 1, 25000000)
    check([500]*50000, 50000, 500)
    check([500]*50000, 25000, 1000)
    print('1011: examples, exhaustive partitions through six packages, and size-50000 passed')


if __name__ == '__main__':
    main()
