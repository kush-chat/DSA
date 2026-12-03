"""57. Insert Interval — Medium.

https://leetcode.com/problems/insert-interval/
Constraints: 0..10000 sorted, non-overlapping closed intervals; endpoints
0..100000, start <= end. Insert one interval, merging shared endpoints too.
"""


def insert_straightforward(intervals: list[list[int]], new_interval: list[int]) -> list[list[int]]:
    """Copy, sort, and merge. O(n log(n + 2)) time, O(n) space."""
    ordered = [interval.copy() for interval in intervals]
    ordered.append(new_interval.copy())
    ordered.sort(key=lambda interval: interval[0])
    merged: list[list[int]] = []
    for interval in ordered:
        start, end = interval
        if not merged:
            merged.append([start, end])
            continue
        previous_end = merged[-1][1]
        if start <= previous_end:
            if end > previous_end:
                merged[-1][1] = end
        else:
            merged.append([start, end])
    return merged


def insert_optimal(intervals: list[list[int]], new_interval: list[int]) -> list[list[int]]:
    """Scan the before/overlap/after regions. O(n) time, O(1) extra space
    excluding the O(n) returned list. Inputs are not modified or aliased.
    """
    result: list[list[int]] = []
    index = 0
    start, end = new_interval
    while index < len(intervals) and intervals[index][1] < start:
        result.append(intervals[index].copy())
        index += 1
    while index < len(intervals) and intervals[index][0] <= end:
        start = min(start, intervals[index][0])
        end = max(end, intervals[index][1])
        index += 1
    result.append([start, end])
    while index < len(intervals):
        result.append(intervals[index].copy())
        index += 1
    return result


class Solution:
    def insert(self, intervals: list[list[int]], newInterval: list[int]) -> list[list[int]]:
        return insert_optimal(intervals, newInterval)


def main() -> None:
    solvers = (insert_straightforward, insert_optimal, Solution().insert)

    def check(intervals, new, expected):
        for solve in solvers:
            before = [row.copy() for row in intervals]
            old_new = new.copy()
            result = solve(intervals, new)
            assert result == expected, (intervals, new, result, expected)
            assert intervals == before and new == old_new
            if result:
                result[0][0] = -1
                assert intervals == before and new == old_new

    check([[1, 3], [6, 9]], [2, 5], [[1, 5], [6, 9]])
    check([[1, 2], [3, 5], [6, 7], [8, 10], [12, 16]], [4, 8],
          [[1, 2], [3, 10], [12, 16]])
    check([], [0, 0], [[0, 0]])
    check([[1, 2], [4, 5]], [2, 4], [[1, 5]])
    check([[0, 10]], [3, 3], [[0, 10]])

    def lists_from(low, maximum):
        yield []
        for start in range(low, maximum + 1):
            for end in range(start, maximum + 1):
                for rest in lists_from(end + 1, maximum):
                    yield [[start, end]] + rest

    def oracle(intervals):
        # Half-integer sampling preserves every gap between integer endpoints.
        # Recover connected runs from the union, independently of sort/merge.
        points = {x for a, b in intervals for x in range(2 * a, 2 * b + 1)}
        result = []
        for point in sorted(points):
            if point - 1 not in points:
                start = point
            if point + 1 not in points:
                result.append([start // 2, point // 2])
        return result

    checked = 0
    for intervals in lists_from(0, 5):
        for start in range(6):
            for end in range(start, 6):
                new = [start, end]
                check(intervals, new, oracle(intervals + [new]))
                checked += 1
    large = [[3 * i, 3 * i + 1] for i in range(10000)]
    check(large, [0, 100000], [[0, 100000]])
    check(large, [100000, 100000], large + [[100000, 100000]])
    print(f"Insert Interval: examples, {checked} exhaustive cases, and bounds passed.")


if __name__ == '__main__':
    main()
