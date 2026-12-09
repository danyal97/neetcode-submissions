# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
        self.ans = None
        min_r = min(p.val, q.val)
        max_r = max(p.val, q.val)
        def rec(r):
            if r == None:
                return 
            if r.val >=min_r and r.val <= max_r:
                # print(r.val)
                self.ans = r
                return r
            
            rec(r.left)
            rec(r.right)
        
        rec(root)
        return self.ans
            

        