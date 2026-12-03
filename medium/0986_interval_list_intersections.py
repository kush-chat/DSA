"""986. Interval List Intersections — Medium.

https://leetcode.com/problems/interval-list-intersections/
Each list has 0..1000 sorted pairwise-disjoint closed intervals; at least one
list is nonempty. Endpoints satisfy 0 <= start < end <= 10^9.
"""


def intersections_straightforward(first: list[list[int]], second: list[list[int]]) -> list[list[int]]:
    """Compare all pairs. O(m*(n+1)) time, O(1) extra space excluding output."""
    result: list[list[int]] = []
    for first_start, first_end in first:
        for second_start, second_end in second:
            if first_end < second_start:
                continue
            if second_end < first_start:
                continue
            # These closed intervals share at least one point.
            start = first_start if first_start >= second_start else second_start
            end = first_end if first_end <= second_end else second_end
            result.append([start, end])
    # Sorted disjoint inputs make this nested-loop output sorted already.
    return result


def intersections_optimal(first: list[list[int]], second: list[list[int]]) -> list[list[int]]:
    """Advance the interval ending first. O(m+n) time, O(1) extra space
    excluding output. Both input lists remain unchanged.
    """
    result: list[list[int]] = []
    i = j = 0
    while i < len(first) and j < len(second):
        start = max(first[i][0], second[j][0])
        end = min(first[i][1], second[j][1])
        if start <= end:
            result.append([start, end])  # Equality is a one-point intersection.
        if first[i][1] < second[j][1]:
            i += 1
        else:
            # This interval cannot intersect any later first-list interval.
            # Equal ends can advance either pointer without missing an answer.
            j += 1
    return result


class Solution:
    def intervalIntersection(self, firstList: list[list[int]], secondList: list[list[int]]) -> list[list[int]]:
        return intersections_optimal(firstList, secondList)


def main() -> None:
    solvers = (intersections_straightforward, intersections_optimal,
               Solution().intervalIntersection)

    def check(first, second, expected):
        for solve in solvers:
            before = ([row.copy() for row in first], [row.copy() for row in second])
            result = solve(first, second)
            assert result == expected, (first, second, result, expected)
            assert (first, second) == before
            if result:
                result[0][0] = -1
                assert (first, second) == before

    check([[0, 2], [5, 10], [13, 23], [24, 25]],
          [[1, 5], [8, 12], [15, 24], [25, 26]],
          [[1, 2], [5, 5], [8, 10], [15, 23], [24, 24], [25, 25]])
    check([[1, 3], [5, 9]], [], [])
    check([], [[0, 1]], [])
    check([[0, 2]], [[2, 3]], [[2, 2]])
    check([[0, 10]], [[1, 2], [4, 5], [7, 8]], [[1, 2], [4, 5], [7, 8]])

    def lists_from(low, maximum):
        yield []
        for start in range(low, maximum):
            for end in range(start + 1, maximum + 1):
                for rest in lists_from(end + 1, maximum):
                    yield [[start, end]] + rest

    def coverage(intervals):
        return {x for a, b in intervals for x in range(2 * a, 2 * b + 1)}

    def oracle(first, second):
        points = coverage(first) & coverage(second)
        result = []
        for point in sorted(points):
            if point - 1 not in points:
                start = point
            if point + 1 not in points:
                result.append([start // 2, point // 2])
        return result

    cases = list(lists_from(0, 7))
    checked = 0
    for first in cases:
        for second in cases:
            if not first and not second:
                continue
            check(first, second, oracle(first, second))
            checked += 1
    first = [[4 * i, 4 * i + 2] for i in range(1000)]
    second = [[4 * i + 2, 4 * i + 3] for i in range(1000)]
    check(first, second, [[4 * i + 2, 4 * i + 2] for i in range(1000)])
    check([[0, 1000000000]], [[999999999, 1000000000]],
          [[999999999, 1000000000]])
    print(f"Interval Intersections: examples, {checked} exhaustive pairs, and bounds passed.")


if __name__ == '__main__':
    main()
