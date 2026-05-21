import unittest
from typing import Optional
# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        if not root:
            return
        stack = [(root, root.val)]
        good_node = 0
        while stack:
            node, max_val = stack.pop()
            if node.val >= max_val:
                good_node += 1
            new_max = max(max_val, node.val)
            if node.right:
                stack.append((node.right, new_max))
            if node.left:
                stack.append((node.left, new_max))
        return good_node
    
class TestGoodNodes(unittest.TestCase):
    
    def setUp(self):
        self.solution = Solution()
    
    # def test_example1(self):
    #     """
    #     Example 1: root = [3,1,4,3,null,1,5]
    #     Tree structure:
    #           3
    #          / \
    #         1   4
    #        /   / \
    #       3   1   5
    #     Good nodes: 3, 4, 5, 3 (left child of 1)
    #     """
    #     root = TreeNode(3)
    #     root.left = TreeNode(1)
    #     root.right = TreeNode(4)
    #     root.left.left = TreeNode(3)
    #     root.right.left = TreeNode(1)
    #     root.right.right = TreeNode(5)
    #     print('ran test 1')
    #     self.assertEqual(self.solution.goodNodes(root), 4)
    
    # def test_example2(self):
    #     """
    #     Example 2: root = [3,3,null,4,2]
    #     Tree structure:
    #         3
    #        /
    #       3
    #      / \
    #     4   2
    #     Good nodes: 3 (root), 3 (left), 4
    #     Node 2 is not good because path is (3,3,2) and 3 > 2
    #     """
    #     root = TreeNode(3)
    #     root.left = TreeNode(3)
    #     root.left.left = TreeNode(4)
    #     root.left.right = TreeNode(2)
        
    #     self.assertEqual(self.solution.goodNodes(root), 3)
    
    # def test_example3_single_node(self):
    #     """
    #     Example 3: root = [1]
    #     Single node is always good
    #     """
    #     root = TreeNode(1)
    #     self.assertEqual(self.solution.goodNodes(root), 1)
    
    def test_all_increasing_path(self):
        """
        Tree where all nodes form increasing path
              1
             / \
            2   3
           /   / \
          4   5   6
        All nodes are good
        """
        root = TreeNode(1)
        root.left = TreeNode(2)
        root.right = TreeNode(3)
        root.left.left = TreeNode(4)
        root.right.left = TreeNode(5)
        root.right.right = TreeNode(6)
        
        self.assertEqual(self.solution.goodNodes(root), 6)
    
    # def test_all_decreasing_path(self):
    #     """
    #     Tree where all nodes decrease
    #           10
    #          /  \
    #         5    8
    #        /    / \
    #       2    3   4
    #     Only root is good
    #     """
    #     root = TreeNode(10)
    #     root.left = TreeNode(5)
    #     root.right = TreeNode(8)
    #     root.left.left = TreeNode(2)
    #     root.right.left = TreeNode(3)
    #     root.right.right = TreeNode(4)
        
    #     self.assertEqual(self.solution.goodNodes(root), 1)
    
    # def test_all_same_values(self):
    #     """
    #     Tree where all nodes have same value
    #           5
    #          / \
    #         5   5
    #        /   / \
    #       5   5   5
    #     All nodes are good (equal counts as good)
    #     """
    #     root = TreeNode(5)
    #     root.left = TreeNode(5)
    #     root.right = TreeNode(5)
    #     root.left.left = TreeNode(5)
    #     root.right.left = TreeNode(5)
    #     root.right.right = TreeNode(5)
        
    #     self.assertEqual(self.solution.goodNodes(root), 6)
    
    # def test_negative_values(self):
    #     """
    #     Tree with negative values
    #           -1
    #          /  \
    #        -2    3
    #        /    / \
    #      -3   -4   5
    #     Good nodes: -1, 3, 5 (path: -1,3,5)
    #     """
    #     root = TreeNode(-1)
    #     root.left = TreeNode(-2)
    #     root.right = TreeNode(3)
    #     root.left.left = TreeNode(-3)
    #     root.right.left = TreeNode(-4)
    #     root.right.right = TreeNode(5)
        
    #     self.assertEqual(self.solution.goodNodes(root), 3)
    
    # def test_mixed_negative_positive(self):
    #     """
    #     Tree with mix of negative and positive
    #           0
    #          / \
    #        -5   5
    #        /   / \
    #       1  -1   6
    #     Good nodes: 0, 5, 1 (path: 0,-5,1), 6 (path: 0,5,6)
    #     """
    #     root = TreeNode(0)
    #     root.left = TreeNode(-5)
    #     root.right = TreeNode(5)
    #     root.left.left = TreeNode(1)
    #     root.right.left = TreeNode(-1)
    #     root.right.right = TreeNode(6)
        
    #     self.assertEqual(self.solution.goodNodes(root), 4)
    
    # def test_left_skewed_tree(self):
    #     """
    #     Left-skewed tree with increasing values
    #       1
    #      /
    #     2
    #    /
    #   3
    #     """
    #     root = TreeNode(1)
    #     root.left = TreeNode(2)
    #     root.left.left = TreeNode(3)
        
    #     self.assertEqual(self.solution.goodNodes(root), 3)
    
    # def test_right_skewed_tree(self):
    #     """
    #     Right-skewed tree with decreasing values
    #     10
    #       \
    #        5
    #         \
    #          2
    #     Only root is good
    #     """
    #     root = TreeNode(10)
    #     root.right = TreeNode(5)
    #     root.right.right = TreeNode(2)
        
    #     self.assertEqual(self.solution.goodNodes(root), 1)
    
    # def test_complex_tree(self):
    #     """
    #     More complex tree
    #             8
    #           /   \
    #          3     10
    #         / \      \
    #        1   6      14
    #           / \    /
    #          4   7  13
    #     Good nodes: 8, 10, 14
    #     (3, 1, 6, 4, 7, 13 are all less than max in their paths)
    #     """
    #     root = TreeNode(8)
    #     root.left = TreeNode(3)
    #     root.right = TreeNode(10)
    #     root.left.left = TreeNode(1)
    #     root.left.right = TreeNode(6)
    #     root.right.right = TreeNode(14)
    #     root.left.right.left = TreeNode(4)
    #     root.left.right.right = TreeNode(7)
    #     root.right.right.left = TreeNode(13)
        
    #     self.assertEqual(self.solution.goodNodes(root), 3)


if __name__ == '__main__':
    unittest.main()
