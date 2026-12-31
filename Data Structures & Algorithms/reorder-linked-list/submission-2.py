# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        # 2->4->6->8->10
        # ^           ^
        # 2->10
        stack = []
        fast = head
        slo = head
        while fast:
            stack.append(fast)
            fast = fast.next
        fast = stack.pop()
        while slo != fast and slo.next != fast:
            temp = slo.next
            slo.next = fast
            fast.next = temp
            slo = temp
            if len(stack) > 0:
                fast = stack.pop()
        fast.next = None
        
