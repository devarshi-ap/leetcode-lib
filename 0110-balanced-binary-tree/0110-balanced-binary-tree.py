# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def isBalanced(self, root: TreeNode | None) -> bool:
        balanced = [True]

        def height(root):
            if not root:
                return 0
            
            # POSTorder (process on exit)
            left_height = height(root.left) # l
            right_height = height(root.right) # r
            
            if abs(left_height - right_height) > 1: # R
                balanced[0] = False
                return 0
            
            return 1 + max(left_height, right_height)
        
        height(root)
        return balanced[0]