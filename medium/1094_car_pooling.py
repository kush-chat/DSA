"""1094. Car Pooling — Medium.
https://leetcode.com/problems/car-pooling/
Constraints: 1..1000 trips; 1..100 passengers; 0 <= start < end <= 1000;
capacity 1..100000. Drop-offs precede pickups at the same location.
"""
from itertools import combinations_with_replacement
from random import Random


def straightforward(trips: list[list[int]], capacity: int) -> bool:
    """Add each trip to every occupied segment: O(T*U) time, O(U) space.

    U=1000 is the coordinate bound; T is the number of trips.
    """
    occupancy = [0] * 1000
    for passengers, start, end in trips:
        for location in range(start, end):
            occupancy[location] += passengers
    for passengers in occupancy:
        if passengers > capacity:
            return False
    return True


def optimal(trips: list[list[int]], capacity: int) -> bool:
    """Difference-array sweep: O(T+U) time, O(U) space, U=1000."""
    changes = [0] * 1001
    for passengers, start, end in trips:
        changes[start] += passengers
        changes[end] -= passengers
    onboard = 0
    for change in changes:
        # Net changes at a location account for drop-offs before pickups.
        onboard += change
        if onboard > capacity:
            return False
    return True


class Solution:
    def carPooling(self, trips: list[list[int]], capacity: int) -> bool:
        return optimal(trips, capacity)


def main() -> None:
    def check(trips: list[list[int]], capacity: int, expected: bool) -> None:
        before = [trip[:] for trip in trips]
        assert straightforward(trips, capacity) == expected
        assert optimal(trips, capacity) == expected
        assert Solution().carPooling(trips, capacity) == expected
        assert trips == before
    check([[2,1,5],[3,3,7]], 4, False)
    check([[2,1,5],[3,3,7]], 5, True)
    check([[3,0,2],[3,2,4]], 3, True)
    options = [(p,a,b) for p in (1,2) for a in range(3) for b in range(a+1,4)]
    count = 0
    for size in range(1,4):
        for group in combinations_with_replacement(options, size):
            trips = [list(t) for t in group]
            peak = max(sum(p for p,a,b in trips if a <= x < b) for x in range(4))
            for capacity in (max(1,peak-1), peak):
                check(trips, capacity, peak <= capacity)
                count += 1
    rng = Random(1094)
    for _ in range(200):
        trips = []
        for _ in range(rng.randint(1,30)):
            start = rng.randrange(1000)
            trips.append([rng.randint(1,100), start, rng.randint(start+1,1000)])
        capacity = rng.randint(1,1000)
        expected = all(sum(p for p,a,b in trips if a <= x < b) <= capacity
                       for x in {a for _,a,_ in trips})
        check(trips, capacity, expected)
    check([[100,0,1000]] * 1000, 100000, True)
    check([[100,0,1000]] * 1000, 99999, False)
    print(f'1094: {count} exhaustive checks, 200 random cases and boundaries passed')


if __name__ == '__main__':
    main()
