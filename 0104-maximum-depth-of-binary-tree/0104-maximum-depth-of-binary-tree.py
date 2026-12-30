# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def maxDepth(self, root: TreeNode | None) -> int:
        if not root:    # Base case: kick back 0 on null child (or empty tree)
            return 0

        # Delegate down the left and right subtrees
        left_depth = self.maxDepth(root.left)
        right_depth = self.maxDepth(root.right)

        # Bubble up (pick the deeper branch + 1 for the current node)
        return 1 + max(left_depth, right_depth)