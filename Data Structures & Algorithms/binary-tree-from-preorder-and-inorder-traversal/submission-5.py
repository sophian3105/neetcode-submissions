# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
        inorder_index = {value: i for i, value in enumerate(inorder)}
        if not preorder and not inorder:
            return None
        pre_idx = 0

        #split tree
        def build(lo: int, hi: int) -> Optional[TreeNode]:
            #So that we can
            nonlocal pre_idx
            if lo > hi:
                return None
            root = TreeNode(preorder[pre_idx],None,None)
            pre_idx += 1
            mid = inorder_index[root.val]
            root.left = build(lo,mid-1)
            root.right = build(mid+1,hi)
            return root
        return build(0,len(preorder)-1)
        
               
