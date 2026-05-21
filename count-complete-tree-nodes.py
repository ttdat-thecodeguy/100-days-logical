# Given the root of a complete binary tree, return the number of the nodes in the tree.
# According to Wikipedia, every level, except possibly the last, is completely filled in a complete binary tree, and all nodes in the last level are as far left as possible. It can have between 1 and 2h nodes inclusive at the last level h.
# Design an algorithm that runs in less than O(n) time complexity.

class TreeNode:
    def __init__(self, val, left = None, right = None):
        self.val = val
        self.left = left
        self.right = right
        pass

class Solution:
    def countNodes(self, root: TreeNode) -> int:
        if not root:
            return 0
        if not root.left and not root.right:
            return 1
        count = 1;
        count += self.countNodes(root.left) + self.countNodes(root.right)
        return count
#     8
#    /  \
#   2    3
root = TreeNode(8)
left = TreeNode(2)
right = TreeNode(3)

root.left = left
root.right = right

s = Solution()
print(s.countNodes(root))