"""Day 30: maximum depth of a binary tree.

Depth is 1 plus the deeper of the two subtrees; an empty
tree has depth 0. Recursion mirrors the tree's own shape.
"""


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val, self.left, self.right = val, left, right


def max_depth(root):
    """Return the number of nodes on the longest root-to-leaf path."""
    if root is None:
        return 0
    return 1 + max(max_depth(root.left), max_depth(root.right))


def main() -> None:
    tree = TreeNode(3, TreeNode(9), TreeNode(20, TreeNode(15), TreeNode(7)))
    print(f"depth -> {max_depth(tree)}")


if __name__ == "__main__":
    main()


# Self-tests
assert max_depth(None) == 0
assert max_depth(TreeNode(1)) == 1
assert max_depth(TreeNode(3, TreeNode(9), TreeNode(20, TreeNode(15), TreeNode(7)))) == 3
assert max_depth(TreeNode(1, None, TreeNode(2))) == 2
