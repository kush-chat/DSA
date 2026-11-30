"""100. Same Tree — Easy.

https://leetcode.com/problems/same-tree/
Each tree has 0..100 nodes; values are in [-10000, 10000].
Equality requires matching values AND matching positions of missing children.
"""

from __future__ import annotations
from collections import deque


class TreeNode:
    def __init__(self, val: int = 0, left: TreeNode | None = None,
                 right: TreeNode | None = None):
        self.val = val
        self.left = left
        self.right = right


def same_tree_straightforward(p: TreeNode | None, q: TreeNode | None) -> bool:
    """Serialize both trees with null markers. O(n + m) time and space."""
    def serialize(root: TreeNode | None) -> list[int | None]:
        representation: list[int | None] = []
        pending = deque([root])
        while pending:
            node = pending.popleft()
            if node is None:
                representation.append(None)
                # Do not expand missing nodes: the representation stays linear.
                continue
            representation.append(node.val)
            pending.append(node.left)
            pending.append(node.right)
        return representation

    first = serialize(p)
    second = serialize(q)
    if len(first) != len(second):
        return False
    for index in range(len(first)):
        if first[index] != second[index]:
            return False
    return True


def same_tree_optimal(p: TreeNode | None, q: TreeNode | None) -> bool:
    """Compare paired DFS positions. O(n + m) time, O(h + 1) stack space.

    h is the larger tree height. Neither tree is mutated; recursion is avoided.
    """
    pending = [(p, q)]
    while pending:
        first, second = pending.pop()
        if first is None or second is None:
            if first is not second:
                return False
            continue
        if first.val != second.val:
            return False
        pending.append((first.right, second.right))
        pending.append((first.left, second.left))
    return True


class Solution:
    def isSameTree(self, p: TreeNode | None, q: TreeNode | None) -> bool:
        return same_tree_optimal(p, q)


def main() -> None:
    from functools import lru_cache

    # Immutable nested tuples provide an independent structural-equality oracle.
    def build(spec):
        if spec is None:
            return None
        value, left, right = spec
        return TreeNode(value, build(left), build(right))

    def check(first, second) -> None:
        expected = first == second
        for solve in (same_tree_straightforward, same_tree_optimal,
                      Solution().isSameTree):
            assert solve(build(first), build(second)) == expected

    leaf = lambda value: (value, None, None)
    check((1, leaf(2), leaf(3)), (1, leaf(2), leaf(3)))
    check((1, leaf(2), None), (1, None, leaf(2)))
    check((1, leaf(2), leaf(1)), (1, leaf(1), leaf(2)))
    check(None, None)
    check(None, leaf(0))
    check(leaf(-10000), leaf(10000))

    @lru_cache(None)
    def specs(size):
        if size == 0:
            return (None,)
        return tuple((value, left, right)
                     for left_size in range(size)
                     for left in specs(left_size)
                     for right in specs(size - 1 - left_size)
                     for value in (0, 1))

    trees = [s for size in range(4) for s in specs(size)]
    for first in trees:
        for second in trees:
            check(first, second)
    # Maximum-size chains, with a mismatch at the last visited node.
    for solve in (same_tree_straightforward, same_tree_optimal,
                  Solution().isSameTree):
        p, q = TreeNode(0), TreeNode(0)
        a, b = p, q
        for i in range(99):
            a.left, b.left = TreeNode(i), TreeNode(i)
            a, b = a.left, b.left
        assert solve(p, q)
        b.val = -10000
        assert not solve(p, q)
        b.val = a.val
        assert solve(p, q)
    print(f"Same Tree: examples, {len(trees) ** 2} exhaustive pairs, and bounds passed.")


if __name__ == '__main__':
    main()
