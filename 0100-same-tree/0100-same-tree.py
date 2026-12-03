# Definition for a binary tree node.
# class TreeNode(object):
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution(object):
    def isSameTree(self, p, q):
        """
        :type p: Optional[TreeNode]
        :type q: Optional[TreeNode]
        :rtype: bool
        """
        def trav(a, b):
            if not a and not b:
                return True
            if (not a and b) or (not b and a) or a.val != b.val:
                ans = False
                return False
            return trav(a.left, b.left) and trav(a.right, b.right)
        return trav(p, q)