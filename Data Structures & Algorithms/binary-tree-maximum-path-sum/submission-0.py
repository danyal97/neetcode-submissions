# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxPathSum(self, root: Optional[TreeNode]) -> int:
        self.f = float("-inf")
        def rec(r):

            if r == None:
                return 0
            l = rec(r.left)
            rm = rec(r.right)

            l = max(l,0)
            rm = max(rm,0)
            self.f = max(self.f, l+rm+r.val)

            return max(l+r.val,rm + r.val )
        rec(root)
        return self.f