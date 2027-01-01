# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        # queue

        if root is None:
            return []
        queue = []
        visited = set()
        order = []
        order.append([root.val])
        queue.append(root)
        
        while len(queue) > 0:
            length = len(queue)
            # print(order)
            level = []
            while length > 0:
                front = queue[0]
                queue.pop(0)
                length -=1
                if front not in visited:
                    visited.add(front)
                    if front.left:
                        queue.append(front.left)
                        level.append(front.left.val)

                    if front.right:
                        queue.append(front.right)
                        level.append(front.right.val)
            if len(level) > 0:
                order.append(level)
        return order
       


        

        

        