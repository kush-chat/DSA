"""203. Remove Linked List Elements — Easy.
https://leetcode.com/problems/remove-linked-list-elements/
Constraints: 0..10,000 nodes; node values 1..50; target 0..50.
"""
from itertools import product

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


def straightforward(head, val):
    """Copy retained values into a new list: O(n) time and O(n) space."""
    retained = []
    current = head
    while current is not None:
        if current.val != val:
            retained.append(current.val)
        current = current.next
    dummy = ListNode()
    tail = dummy
    for value in retained:
        node = ListNode(value)
        tail.next = node
        tail = node
    return dummy.next


class Solution:
    def removeElements(self, head, val):
        """Unlink matches in place: O(n) time, O(1) extra space."""
        dummy = ListNode(0, head)
        previous = dummy
        while previous.next is not None:
            if previous.next.val == val:
                previous.next = previous.next.next
                # Stay put: the next node may also need removal.
            else:
                previous = previous.next
        return dummy.next


def main():
    def check(values, target, expected):
        original = build(values)
        before = inspect(original)
        assert inspect(straightforward(original, target))[0] == expected
        assert inspect(original) == before  # Baseline preserves input.
        retained_ids = [identity for value, identity in zip(*before) if value != target]
        result = Solution().removeElements(original, target)
        assert inspect(result) == (expected, retained_ids)

    check([1,2,6,3,4,5,6], 6, [1,2,3,4,5])
    check([], 1, [])
    check([7,7,7,7], 7, [])
    check([1,2,3], 0, [1,2,3])
    for size in range(8):
        for values in product((1,2,3), repeat=size):
            for target in range(4):
                check(values, target, [x for x in values if x != target])
    values = [1,50] * 5000
    check(values, 50, [1] * 5000)
    check([50] * 10000, 50, [])
    print('203: examples, 13,120 exhaustive cases, and maximum-size checks passed')


if __name__ == '__main__':
    main()
