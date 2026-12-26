"""83. Remove Duplicates from Sorted List — Easy.
https://leetcode.com/problems/remove-duplicates-from-sorted-list/
Constraints: 0..300 nodes; values -100..100; input sorted ascending.
"""
from itertools import combinations_with_replacement

class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


def build(values):
    dummy = ListNode()
    tail = dummy
    for value in values:
        tail.next = ListNode(value)
        tail = tail.next
    return dummy.next


def inspect(head):
    values, identities = [], []
    seen = set()
    while head is not None:
        assert id(head) not in seen, "Cycle introduced"
        seen.add(id(head))
        identities.append(id(head))
        values.append(head.val)
        head = head.next
    return values, identities


def straightforward(head):
    """Collect distinct values and rebuild: O(n) time and O(n) space."""
    distinct = []
    current = head
    while current is not None:
        if not distinct or distinct[-1] != current.val:
            distinct.append(current.val)
        current = current.next
    dummy = ListNode()
    tail = dummy
    for value in distinct:
        new_node = ListNode(value)
        tail.next = new_node
        tail = new_node
    return dummy.next


class Solution:
    def deleteDuplicates(self, head):
        """Keep the first node of each run: O(n) time, O(1) space."""
        current = head
        while current is not None and current.next is not None:
            if current.val == current.next.val:
                current.next = current.next.next
                # Do not advance until every duplicate in this run is gone.
            else:
                current = current.next
        return head


def main():
    def check(values, expected):
        original = build(values)
        before = inspect(original)
        assert inspect(straightforward(original))[0] == expected
        assert inspect(original) == before
        first_ids = []
        for i, identity in enumerate(before[1]):
            if i == 0 or values[i] != values[i-1]:
                first_ids.append(identity)
        assert inspect(Solution().deleteDuplicates(original)) == (expected, first_ids)

    check([1,1,2], [1,2])
    check([1,1,2,3,3], [1,2,3])
    check([], [])
    check([-100], [-100])
    for size in range(10):
        for values in combinations_with_replacement(range(-2,3), size):
            check(values, sorted(set(values)))
    check([-100] * 150 + [100] * 150, [-100,100])
    check(list(range(-100,101)), list(range(-100,101)))
    print('83: examples, 2,002 exhaustive cases, and boundary checks passed')


if __name__ == '__main__':
    main()
