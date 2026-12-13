"""144. Binary Tree Preorder Traversal — Easy.

https://leetcode.com/problems/binary-tree-preorder-traversal/
Constraints: 0 to 100 nodes; -100 <= Node.val <= 100.
Both solutions preserve the input tree. n is node count and h is height.
"""

from __future__ import annotations

from collections import deque
from functools import lru_cache
from random import Random


class TreeNode:
    def __init__(self, val: int = 0, left: TreeNode | None = None,
                 right: TreeNode | None = None):
        self.val = val
        self.left = left
        self.right = right


def traverse_straightforward(root: TreeNode | None) -> list[int]:
    """Recursive list assembly: O(n*h) time, O(n+h) peak space.

    Repeated copying is O(n^2) on a chain. Returned lists and recursion
    together use O(n+h) space, including the final output.
    """
    if root is None:
        return []
    root_values = [root.val]
    left_values = traverse_straightforward(root.left)
    right_values = traverse_straightforward(root.right)
    # Visit the root before either subtree, and the left subtree first.
    result = root_values + left_values + right_values
    return result


def traverse_optimal(root: TreeNode | None) -> list[int]:
    """Iterative traversal: O(n) time, O(h) auxiliary space plus O(n) output.

    Each node is pushed and popped once; no recursion or tree modification.
    """
    result: list[int] = []
    if root is None:
        return result
    stack = [root]
    while stack:
        node = stack.pop()
        result.append(node.val)
        # LIFO: push right first so left is processed before right.
        if node.right is not None:
            stack.append(node.right)
        if node.left is not None:
            stack.append(node.left)
    return result


class Solution:
    def preorderTraversal(self, root: TreeNode | None) -> list[int]:
        return traverse_optimal(root)


def build_tree(values: list[int | None]) -> TreeNode | None:
    """Build the compact level-order representation used in examples."""
    if not values:
        return None
    root = TreeNode(values[0])
    queue = deque([root])
    index = 1
    while queue and index < len(values):
        parent = queue.popleft()
        for side in ('left', 'right'):
            if index == len(values):
                break
            value = values[index]
            index += 1
            if value is not None:
                child = TreeNode(value)
                setattr(parent, side, child)
                queue.append(child)
    return root


def snapshot(root: TreeNode | None) -> dict:
    """Capture identities, values and links to detect accidental mutation."""
    result = {}
    pending = [root] if root is not None else []
    while pending:
        node = pending.pop()
        result[id(node)] = (node.val, id(node.left), id(node.right))
        if node.left is not None:
            pending.append(node.left)
        if node.right is not None:
            pending.append(node.right)
    return result


def main() -> None:
    examples = [
        ([1, None, 2, 3], [1, 2, 3]),
        ([1, 2, 3, 4, 5, None, 8, None, None, 6, 7, 9], [1, 2, 4, 5, 6, 7, 3, 8, 9]),
        ([], []), ([1], [1]), ([-100, None, 100], [-100, 100]),
        ([7, 7, 7], [7, 7, 7]),
    ]
    for values, expected in examples:
        root = build_tree(values)
        before = snapshot(root)
        assert traverse_straightforward(root) == expected
        assert traverse_optimal(root) == expected
        assert Solution().preorderTraversal(root) == expected
        assert snapshot(root) == before

    def check(root: TreeNode | None) -> None:
        # Independent ordering oracle: collect nodes breadth-first with path
        # labels, then sort those labels instead of using a DFS traversal.
        records = []
        queue = deque([(root, '')]) if root is not None else deque()
        while queue:
            node, path = queue.popleft()
            records.append((path, node.val))
            if node.left is not None:
                queue.append((node.left, path + '0'))
            if node.right is not None:
                queue.append((node.right, path + '2'))
        expected = [value for _, value in sorted(records)]
        before = snapshot(root)
        assert traverse_straightforward(root) == expected
        assert traverse_optimal(root) == expected
        assert snapshot(root) == before

    @lru_cache(None)
    def shapes(size: int) -> tuple:
        if size == 0:
            return (None,)
        return tuple((left, right)
                     for left_size in range(size)
                     for left in shapes(left_size)
                     for right in shapes(size - 1 - left_size))

    def materialize(shape, counter: list[int]) -> TreeNode | None:
        if shape is None:
            return None
        counter[0] += 1
        node = TreeNode(counter[0])
        node.left = materialize(shape[0], counter)
        node.right = materialize(shape[1], counter)
        return node

    count = 0
    for size in range(8):
        for shape in shapes(size):
            check(materialize(shape, [0]))
            count += 1
    rng = Random(144)
    for _ in range(200):
        size = rng.randint(1, 100)
        root = TreeNode(rng.randint(-100, 100))
        slots = [(root, 'left'), (root, 'right')]
        for _ in range(size - 1):
            parent, side = slots.pop(rng.randrange(len(slots)))
            node = TreeNode(rng.randint(-100, 100))
            setattr(parent, side, node)
            slots.extend([(node, 'left'), (node, 'right')])
        check(root)
    for side in ('left', 'right'):
        root = None
        for value in range(100):
            node = TreeNode(value)
            setattr(node, side, root)
            root = node
        check(root)
    # Beyond the official bound, ensure the iterative version avoids the
    # Python recursion limit. Values remain within the official value range.
    root = None
    for _ in range(2000):
        root = TreeNode(1, right=root)
    assert traverse_optimal(root) == [1] * 2000
    print('144: examples,', count, 'tree shapes, 200 random trees, and depth checks passed')


if __name__ == '__main__':
    main()
