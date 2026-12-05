"""876. Middle of the Linked List — Easy.

https://leetcode.com/problems/middle-of-the-linked-list/
Constraints: 1..100 nodes; 1 <= Node.val <= 100.
For even lengths, return the second middle node (the original node object).
"""
from __future__ import annotations


class ListNode:
    def __init__(self, val: int = 0, next: ListNode | None = None):
        self.val = val
        self.next = next


def middle_straightforward(head: ListNode) -> ListNode:
    """Collect node references. O(n) time and O(n) auxiliary space."""
    nodes: list[ListNode] = []
    current = head
    while current is not None:
        nodes.append(current)
        current = current.next
    # Index n//2 picks the later middle when n is even.
    middle_index = len(nodes) // 2
    return nodes[middle_index]


def middle_optimal(head: ListNode) -> ListNode:
    """Fast/slow pointers: O(n) time and O(1) auxiliary space."""
    slow = fast = head
    while fast is not None and fast.next is not None:
        slow = slow.next
        fast = fast.next.next
    # Slow has taken exactly floor(n/2) steps.
    return slow


class Solution:
    def middleNode(self, head: ListNode) -> ListNode:
        return middle_optimal(head)


def main() -> None:
    def check(values: list[int]) -> None:
        nodes = [ListNode(value) for value in values]
        for left, right in zip(nodes, nodes[1:]):
            left.next = right
        links = [node.next for node in nodes]
        for solve in (middle_straightforward, middle_optimal, Solution().middleNode):
            result = solve(nodes[0])
            assert result is nodes[len(nodes) // 2], (solve.__name__, values)
            assert [node.next for node in nodes] == links
            assert [node.val for node in nodes] == values

    check([1, 2, 3, 4, 5])
    check([1, 2, 3, 4, 5, 6])
    # Check every legal length, including repeated values that cannot identify
    # the middle by value alone. Verify identity and preservation of every link.
    for length in range(1, 101):
        check(list(range(1, length + 1)))
        check([100] * length)
    print('Middle of the Linked List: examples and all 100 allowed lengths passed.')


if __name__ == '__main__':
    main()
