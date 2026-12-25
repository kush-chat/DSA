"""230. Kth Smallest Element in a BST — Medium.
https://leetcode.com/problems/kth-smallest-element-in-a-bst/
Constraints: 1 <= k <= n <= 10,000; 0 <= node values <= 10,000.
For repeated updates/queries, a balanced tree with subtree sizes supports
rank queries in O(log n); the one-shot solution needs no augmentation.
"""
from itertools import permutations


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val, self.left, self.right = val, left, right


def straightforward(root, k):
    """Collect all values and sort: O(n log n) time, O(n) space."""
    values = []
    pending = [root]
    while pending:
        node = pending.pop()
        if node is None:
            continue
        values.append(node.val)
        if node.left is not None:
            pending.append(node.left)
        if node.right is not None:
            pending.append(node.right)
    values.sort()
    return values[k - 1]


class Solution:
    def kthSmallest(self, root, k):
        """Stop inorder at rank k: O(h+k) time, O(h) auxiliary space."""
        stack = []
        node = root
        while node is not None or stack:
            while node is not None:
                stack.append(node)
                node = node.left
            node = stack.pop()
            k -= 1
            if k == 0:
                return node.val
            node = node.right
        raise ValueError('k must refer to an existing node')


def main():
    def check(root, k, expected):
        assert straightforward(root, k) == expected
        assert Solution().kthSmallest(root, k) == expected

    check(TreeNode(3, TreeNode(1, None, TreeNode(2)), TreeNode(4)), 1, 1)
    check(TreeNode(5, TreeNode(3, TreeNode(2, TreeNode(1)), TreeNode(4)), TreeNode(6)), 3, 3)
    check(TreeNode(0), 1, 0)
    # Every insertion order on six keys; independent sorted-key rank oracle.
    for order in permutations(range(6)):
        root = TreeNode(order[0])
        for value in order[1:]:
            node = root
            while True:
                side = 'left' if value < node.val else 'right'
                child = getattr(node, side)
                if child is None:
                    setattr(node, side, TreeNode(value))
                    break
                node = child
        for k in range(1, 7):
            check(root, k, k-1)
    for leftward in (False, True):
        root = None
        sequence = range(10000) if leftward else reversed(range(10000))
        for value in sequence:
            root = TreeNode(value, root if leftward else None, None if leftward else root)
        for k in (1, 5000, 10000):
            check(root, k, k-1)
    print('230: examples, 4320 rank checks, and deep boundaries passed')


if __name__ == '__main__':
    main()
