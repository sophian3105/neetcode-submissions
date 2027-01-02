# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Codec:
    
    # Encodes a tree to a single string.
    def serialize(self, root: Optional[TreeNode]) -> str:
        #create a list of preorder traversal
        preorder = []
        def dfs(node: Optional[TreeNode]):
            if not node:
                preorder.append("null")
                return
            preorder.append(str(node.val))
            dfs(node.left)
            dfs(node.right)
        dfs(root)
        #join together
        return " ".join(preorder)

    # Decodes your encoded data to tree.
    def deserialize(self, data: str) -> Optional[TreeNode]:
        preorder = data.split(" ")
        pre_idx = 0
        def decode() -> Optional[TreeNode]:
            nonlocal pre_idx
            if preorder[pre_idx] == "null":
                pre_idx += 1
                return None
            node = TreeNode(int(preorder[pre_idx]))
            pre_idx += 1
            node.left = decode()
            node.right = decode()
            return node
        root = decode()
        return root
