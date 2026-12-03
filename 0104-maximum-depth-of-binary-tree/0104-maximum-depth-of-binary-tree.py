# Definition for a binary tree node.
# class TreeNode(object):
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution(object):
    def maxDepth(self, root):
        """
        :type root: Optional[TreeNode]
        :rtype: int
        """
        if not root:
            return 0
        def trav(root, curr):
            if not root:
                return curr
            return max(trav(root.left, curr+1), trav(root.right, curr+1))
        return trav(root, 0)