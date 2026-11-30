"""101. Symmetric Tree — Easy.

https://leetcode.com/problems/symmetric-tree/
Constraints: 1..1000 nodes; values in [-100, 100].
Both implementations are iterative and also accept an empty tree defensively.
"""

from __future__ import annotations


class TreeNode:
    def __init__(self, val: int = 0, left: TreeNode | None = None,
                 right: TreeNode | None = None):
        self.val = val
        self.left = left
        self.right = right


def symmetric_straightforward(root: TreeNode | None) -> bool:
    """Check each level including null positions. O(n) time, O(n) space."""
    level = [root]
    while level:
        values: list[int | None] = []
        next_level: list[TreeNode | None] = []
        for node in level:
            if node is None:
                values.append(None)
                # Symmetric null positions have no descendants to compare.
                continue
            values.append(node.val)
            next_level.append(node.left)
            next_level.append(node.right)
        left, right = 0, len(values) - 1
        while left < right:
            if values[left] != values[right]:
                return False
            left += 1
            right -= 1
        level = next_level
    return True


def symmetric_optimal(root: TreeNode | None) -> bool:
    """Compare mirrored DFS pairs. O(n) time, O(h + 1) space for height h."""
    if root is None:
        return True
    pending = [(root.left, root.right)]
    while pending:
        left, right = pending.pop()
        if left is None or right is None:
            if left is not right:
                return False
            continue
        if left.val != right.val:
            return False
        # Outer children mirror each other; so do the two inner children.
        pending.append((left.left, right.right))
        pending.append((left.right, right.left))
    return True


class Solution:
    def isSymmetric(self, root: TreeNode | None) -> bool:
        return symmetric_optimal(root)


def main() -> None:
    from functools import lru_cache

    def build(spec):
        if spec is None:
            return None
        value, left, right = spec
        return TreeNode(value, build(left), build(right))

    def mirror(spec):
        if spec is None:
            return None
        value, left, right = spec
        return (value, mirror(right), mirror(left))

    solvers = (symmetric_straightforward, symmetric_optimal,
               Solution().isSymmetric)
    leaf = lambda value: (value, None, None)
    examples = [
        ((1, (2, leaf(3), leaf(4)), (2, leaf(4), leaf(3))), True),
        ((1, (2, None, leaf(3)), (2, None, leaf(3))), False),
        (leaf(-100), True), (None, True),
        ((0, leaf(-100), leaf(100)), False),
    ]
    for spec, expected in examples:
        for solve in solvers:
            assert solve(build(spec)) == expected

    @lru_cache(None)
    def specs(size):
        if size == 0:
            return (None,)
        return tuple((value, left, right)
                     for left_size in range(size)
                     for left in specs(left_size)
                     for right in specs(size - 1 - left_size)
                     for value in (0, 1))

    checked = 0
    for size in range(1, 6):
        for spec in specs(size):
            expected = spec == mirror(spec)
            for solve in solvers:
                assert solve(build(spec)) == expected, spec
            checked += 1
    # A 999-node symmetric tree can have height 500. Avoid recursion in solvers.
    for solve in solvers:
        root = TreeNode(0, TreeNode(1), TreeNode(1))
        a, b = root.left, root.right
        for _ in range(498):
            a.left, b.right = TreeNode(1), TreeNode(1)
            a, b = a.left, b.right
        assert solve(root)
        b.val = 2
        assert not solve(root)
        b.val = 1
        assert solve(root)
        # Exactly 1000 nodes, with an unmatched extra leaf.
        a.left = TreeNode(1)
        assert not solve(root)
    print(f"Symmetric Tree: examples, {checked} exhaustive trees, and bounds passed.")


if __name__ == '__main__':
    main()
