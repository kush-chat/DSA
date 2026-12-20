"""88. Merge Sorted Array — Easy.
https://leetcode.com/problems/merge-sorted-array/
Constraints: 0 <= m,n <= 200; 1 <= m+n <= 200; values in [-10^9,10^9].
nums1 has m real entries followed by n placeholders; nums2 has n entries.
"""
from itertools import combinations_with_replacement


def straightforward(nums1: list[int], m: int, nums2: list[int], n: int) -> None:
    """Copy real values, sort, write back: O(k log k) time/O(k) space, k=m+n."""
    combined = []
    for i in range(m):
        combined.append(nums1[i])
    for j in range(n):
        combined.append(nums2[j])
    combined.sort()
    for index in range(m + n):
        nums1[index] = combined[index]


def optimal(nums1: list[int], m: int, nums2: list[int], n: int) -> None:
    """Merge backward: O(m+n) time, O(1) extra space."""
    left, right, write = m - 1, n - 1, m + n - 1
    while right >= 0:
        # Filling from the back preserves unread values in nums1.
        if left >= 0 and nums1[left] > nums2[right]:
            nums1[write] = nums1[left]
            left -= 1
        else:
            nums1[write] = nums2[right]
            right -= 1
        write -= 1
    # Any remaining nums1 prefix is already in its final position.


class Solution:
    def merge(self, nums1: list[int], m: int, nums2: list[int], n: int) -> None:
        optimal(nums1, m, nums2, n)


def main() -> None:
    def check(a: list[int], b: list[int]) -> None:
        expected = sorted(a + b)
        for solve in (straightforward, optimal, Solution().merge):
            destination = a + [0] * len(b)
            source = b[:]
            assert solve(destination, len(a), source, len(b)) is None
            assert destination == expected
            assert source == b
    check([1,2,3], [2,5,6])
    check([1], [])
    check([], [1])
    arrays = [list(p) for n in range(5) for p in combinations_with_replacement(range(-2,3), n)]
    count = 0
    for a in arrays:
        for b in arrays:
            if a or b:
                check(a, b)
                count += 1
    check([-10**9] * 100, [10**9] * 100)
    check(list(range(100,200)), list(range(100)))
    check([], list(range(200)))
    print(f'88: {count} exhaustive pairs, examples and boundaries passed')


if __name__ == '__main__':
    main()
