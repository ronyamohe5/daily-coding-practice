"""Day 17: binary tree inorder traversal.

Visit the left subtree, then the node, then the right subtree.
For a binary search tree this yields the values in sorted order.
Implemented iteratively with an explicit stack.
"""


class TreeNode:
    def __init__(self, value, left=None, right=None):
        self.value = value
        self.left = left
        self.right = right


def inorder(root):
    """Return the inorder traversal of the tree as a list."""
    result = []
    stack = []
    node = root
    while node is not None or stack:
        while node is not None:
            stack.append(node)
            node = node.left
        node = stack.pop()
        result.append(node.value)
        node = node.right
    return result


def main() -> None:
    #       4
    #      / \
    #     2   6
    #    / \ / \
    #   1  3 5  7
    root = TreeNode(
        4,
        TreeNode(2, TreeNode(1), TreeNode(3)),
        TreeNode(6, TreeNode(5), TreeNode(7)),
    )
    print(inorder(root))


if __name__ == "__main__":
    main()


# Self-tests
assert inorder(None) == []
assert inorder(TreeNode(1)) == [1]
assert inorder(TreeNode(2, TreeNode(1), TreeNode(3))) == [1, 2, 3]
assert inorder(TreeNode(1, None, TreeNode(2, TreeNode(3)))) == [1, 3, 2]
assert inorder(TreeNode(3, TreeNode(2, TreeNode(1)))) == [1, 2, 3]
