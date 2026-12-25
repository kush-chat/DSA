"""98. Validate Binary Search Tree — Medium.
https://leetcode.com/problems/validate-binary-search-tree/
Constraints: 1..10,000 nodes; values in [-2**31, 2**31-1].
Both methods preserve the tree and avoid recursion on deep inputs.
"""
from __future__ import annotations
from itertools import product


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val, self.left, self.right = val, left, right


def straightforward(root):
    """Materialize inorder, then check strict ordering: O(n) time/space."""
    values = []
    stack = []
    node = root
    while node is not None or stack:
        while node is not None:
            stack.append(node)
            node = node.left
        node = stack.pop()
        values.append(node.val)
        node = node.right
    for index in range(1, len(values)):
        if values[index - 1] >= values[index]:
            return False
    return True


class Solution:
    def isValidBST(self, root):
        """Propagate strict ancestor bounds: O(n) time, O(h) stack."""
        stack = [(root, float('-inf'), float('inf'))]
        while stack:
            node, lower, upper = stack.pop()
            if node is None:
                continue
            if not lower < node.val < upper:
                return False
            # Bounds encode every ancestor, not merely the parent.
            stack.append((node.right, node.val, upper))
            stack.append((node.left, lower, node.val))
        return True


def main():
    def check(root, expected):
        assert straightforward(root) == expected
        assert Solution().isValidBST(root) == expected

    check(TreeNode(2, TreeNode(1), TreeNode(3)), True)
    check(TreeNode(5, TreeNode(1), TreeNode(4, TreeNode(3), TreeNode(6))), False)
    check(TreeNode(5, TreeNode(1), TreeNode(7, TreeNode(4))), False)
    check(TreeNode(1, TreeNode(1)), False)
    check(TreeNode(-2**31, None, TreeNode(2**31-1)), True)
    # Independent oracle checks every descendant against each ancestor.
    def oracle(root):
        if root is None:
            return True
        for child, is_left in ((root.left, True), (root.right, False)):
            pending = [child]
            while pending:
                node = pending.pop()
                if node is not None:
                    if is_left and node.val >= root.val:
                        return False
                    if not is_left and node.val <= root.val:
                        return False
                    pending.extend((node.left, node.right))
        return oracle(root.left) and oracle(root.right)

    for values in product(range(3), repeat=7):
        nodes = [TreeNode(v) for v in values]
        for i in range(3):
            nodes[i].left, nodes[i].right = nodes[2*i+1:2*i+3]
        check(nodes[0], oracle(nodes[0]))
    root = None
    for value in reversed(range(10000)):
        root = TreeNode(value, None, root)
    check(root, True)
    root.right.right.val = -1
    check(root, False)
    print('98: examples, 2187 exhaustive assignments, and deep boundaries passed')


if __name__ == '__main__':
    main()
