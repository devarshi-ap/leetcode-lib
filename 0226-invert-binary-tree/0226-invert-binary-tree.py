# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

from collections import deque

class Solution:
    def invertTree(self, root: TreeNode | None) -> TreeNode | None:
        if not root:
            return
        

        # init deque for BFS (FIFO)
        q = deque([root])

        while q:
            node = q.popleft() # Pop the oldest node from the front
            
            node.left, node.right = node.right, node.left   # swap L<->R
            
            # Add existing children to the queue to process their subtrees
            if node.left: q.append(node.left)
            if node.right: q.append(node.right)
        
        return root


