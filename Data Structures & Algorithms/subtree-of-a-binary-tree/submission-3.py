# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:   
    def isSameTree(self,root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        if root is None and subRoot is None:
            return True
        if root and subRoot is None:
            return False
        if subRoot and root is None:
            return False
        if root.val != subRoot.val:
            return False
        return self.isSameTree(root.left,subRoot.left) and self.isSameTree(root.right,subRoot.right)
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        if root is None and subRoot is None:
            return True
        if root and subRoot is None:
            return False
        if subRoot and root is None:
            return False
        if root.val != subRoot.val:
            return self.isSubtree(root.left,subRoot) or self.isSubtree(root.right,subRoot)
        check = self.isSameTree(root,subRoot)
        if not check:
            return self.isSubtree(root.left,subRoot) or self.isSubtree(root.right,subRoot)
        return True
        
    