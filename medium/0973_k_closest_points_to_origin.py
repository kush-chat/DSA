"""973. K Closest Points to Origin — Medium.

https://leetcode.com/problems/k-closest-points-to-origin/
Constraints: 1 <= k <= len(points) <= 10000; coordinates in [-10000, 10000].
LeetCode guarantees a unique answer up to ordering. Neither solver mutates input.
"""
from random import Random


def closest_straightforward(points: list[list[int]], k: int) -> list[list[int]]:
    """Decorate, sort, extract: O(n log n) time and O(n) auxiliary space."""
    ranked = []
    for index, point in enumerate(points):
        x, y = point
        distance = x * x + y * y
        ranked.append((distance, index))
    ranked.sort()
    result = []
    for position in range(k):
        index = ranked[position][1]
        result.append(points[index].copy())
    return result


def closest_optimal(points: list[list[int]], k: int) -> list[list[int]]:
    """Randomized three-way quickselect: expected O(n), worst O(n^2) time.

    O(n) auxiliary space preserves input; the partition itself uses O(1).
    Output uses O(k). Three-way partition handles equal distances efficiently.
    """
    work = points.copy()
    rng = Random()
    left, right = 0, len(work) - 1
    target = k - 1
    while left < right:
        pivot_point = work[rng.randrange(left, right + 1)]
        pivot = pivot_point[0] ** 2 + pivot_point[1] ** 2
        less = scan = left
        greater = right
        while scan <= greater:
            point = work[scan]
            distance = point[0] ** 2 + point[1] ** 2
            if distance < pivot:
                work[less], work[scan] = work[scan], work[less]
                less += 1
                scan += 1
            elif distance > pivot:
                work[scan], work[greater] = work[greater], work[scan]
                greater -= 1  # Inspect the swapped-in point next.
            else:
                scan += 1
        if target < less:
            right = less - 1
        elif target > greater:
            left = greater + 1
        else:
            break
    return [point.copy() for point in work[:k]]


class Solution:
    def kClosest(self, points: list[list[int]], k: int) -> list[list[int]]:
        return closest_optimal(points, k)


def main() -> None:
    from collections import Counter
    from itertools import combinations_with_replacement

    def check(points, k):
        original = [point.copy() for point in points]
        # Independent rank condition: selected distances must be the k least.
        expected = sorted(x*x + y*y for x, y in points)[:k]
        available = Counter(map(tuple, points))
        for solve in (closest_straightforward, closest_optimal, Solution().kClosest):
            result = solve(points, k)
            assert len(result) == k
            assert not (Counter(map(tuple, result)) - available)
            assert sorted(x*x + y*y for x, y in result) == expected
            assert points == original
            source_ids = {id(row) for row in points}
            assert all(id(row) not in source_ids for row in result)

    check([[1, 3], [-2, 2]], 1)
    check([[3, 3], [5, -1], [-2, 4]], 2)
    pool = [(0, 0), (1, 0), (-1, 0), (1, 1), (2, 0)]
    cases = 0
    # Includes extra tie-at-cutoff cases beyond the unique-answer guarantee.
    for length in range(1, 7):
        for values in combinations_with_replacement(pool, length):
            for k in range(1, length + 1):
                check([list(value) for value in values], k)
                cases += 1
    rng = Random(973)
    for _ in range(200):
        points = [[rng.randint(-10000, 10000), rng.randint(-10000, 10000)]
                  for _ in range(rng.randint(1, 50))]
        check(points, rng.randint(1, len(points)))
    points = [[i, -i] for i in range(10000)]
    for k in (1, 5000, 10000):
        check(points, k)
    check([[-10000, 10000]] * 10000, 5000)
    print(f'K Closest Points: {cases} exhaustive cases, 200 random cases, and bounds passed.')


if __name__ == '__main__':
    main()
