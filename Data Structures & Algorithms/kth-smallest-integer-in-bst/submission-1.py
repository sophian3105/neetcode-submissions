# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        #the left most node is always the Smallest
        #DFS with inorder traversal
        stack = []
        seen = set()
        curr = root
        while curr or stack:
            #Going all the way down left
            while curr:
                stack.append(curr)
                curr = curr.left
            visited = stack.pop()
            k -= 1
            if k == 0:
                return visited.val
            curr = visited.right
            



