"""234. Palindrome Linked List — Easy.

https://leetcode.com/problems/palindrome-linked-list/
Constraints: 1..100000 nodes; 0 <= Node.val <= 9.
Both implementations preserve the input list, including node identities.
"""
from __future__ import annotations


class ListNode:
    def __init__(self, val: int = 0, next: ListNode | None = None):
        self.val = val
        self.next = next


def palindrome_straightforward(head: ListNode) -> bool:
    """Copy values and compare inward. O(n) time, O(n) auxiliary space."""
    values: list[int] = []
    current = head
    while current is not None:
        values.append(current.val)
        current = current.next
    left = 0
    right = len(values) - 1
    while left < right:
        if values[left] != values[right]:
            return False
        left += 1
        right -= 1
    return True


def palindrome_optimal(head: ListNode) -> bool:
    """Reverse half, compare, restore. O(n) time, O(1) auxiliary space."""
    def reverse(first: ListNode | None) -> ListNode | None:
        previous = None
        current = first
        while current is not None:
            following = current.next
            current.next = previous
            previous = current
            current = following
        return previous

    # Stop at the end of the first half (or at the center for odd lengths).
    slow = fast = head
    while fast.next is not None and fast.next.next is not None:
        slow = slow.next
        fast = fast.next.next
    second_half = reverse(slow.next)
    left, right = head, second_half
    matches = True
    while right is not None:
        if left.val != right.val:
            matches = False
            break
        left = left.next
        right = right.next
    # Restore even on a mismatch; callers retain the original topology.
    slow.next = reverse(second_half)
    return matches


class Solution:
    def isPalindrome(self, head: ListNode) -> bool:
        return palindrome_optimal(head)


def main() -> None:
    from itertools import product
    from random import Random

    def check(values, expected=None):
        nodes = [ListNode(value) for value in values]
        for left, right in zip(nodes, nodes[1:]):
            left.next = right
        links = [node.next for node in nodes]
        if expected is None:
            expected = values == values[::-1]
        for solve in (palindrome_straightforward, palindrome_optimal,
                      Solution().isPalindrome):
            assert solve(nodes[0]) is expected, (solve.__name__, values[:20])
            assert [node.next for node in nodes] == links, 'Input links changed'
            assert [node.val for node in nodes] == values, 'Input values changed'

    check([1, 2, 2, 1], True)
    check([1, 2], False)
    check([9], True)
    check([1, 2, 3, 2, 1], True)
    # Exhaust all short ternary lists, checking both outcomes and all centers.
    for length in range(1, 9):
        for values in product(range(3), repeat=length):
            check(list(values))
    rng = Random(234)
    for _ in range(200):
        half = [rng.randrange(10) for _ in range(rng.randrange(1, 100))]
        check(half + half[::-1], True)
        check(half + [rng.randrange(10)] + half[::-1], True)
        broken = half + half[::-1]
        broken[-1] = (broken[-1] + 1) % 10
        check(broken, False)
    check([9] * 100000, True)
    check([0] * 99999 + [1], False)
    print('Palindrome Linked List: 9840 exhaustive lists, 600 generated cases, and bounds passed.')


if __name__ == '__main__':
    main()
