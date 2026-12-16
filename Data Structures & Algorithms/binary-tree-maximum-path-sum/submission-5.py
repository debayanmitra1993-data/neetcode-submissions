# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxPathSum(self, root: Optional[TreeNode]) -> int:
        globalmax = [float("-inf")]
        catch = self.recursion(root, globalmax)
        return globalmax[0]
    
    def recursion(self, node, globalmax):
        if node.left is not None:
            lstmax = self.recursion(node.left, globalmax)
        else:
            lstmax = 0
        
        if node.right is not None:
            rstmax = self.recursion(node.right, globalmax)
        else:
            rstmax = 0
        
        globalmaxval = max(
            node.val,
            node.val + lstmax,
            node.val + rstmax,
            node.val + lstmax + rstmax
        )
        if globalmaxval > globalmax[0]:
            globalmax[0] = globalmaxval
        return max(
            node.val,
            node.val + lstmax,
            node.val + rstmax,
        )

        