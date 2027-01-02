# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxPathSum(self, root: Optional[TreeNode]) -> int:
        best = float("-inf")

        def dfs(node: Optional[TreeNode]) -> int:
            nonlocal best
            if not node:
                return 0
            #Rejects negative values
            #If whole tree is negative, pick the least negative
            left_gain = max(0, dfs(node.left))
            right_gain = max(0, dfs(node.right))
            #best can take 2 children and the root
            best = max(best, left_gain+right_gain+node.val)
            #However if we choose to go up to a parent, we can only select one
            return node.val+max(left_gain,right_gain)
        value = dfs(root)
        return best