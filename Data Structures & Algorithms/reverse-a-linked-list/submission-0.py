# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        if head is None:
            return None
        if head.next is None:
            return head
        slow = None
        fast = head
        while fast.next is not None:
            temp = fast.next
            fast.next = slow
            slow = fast
            fast = temp
        fast.next = slow
        head = fast
        return head



#[1,2]

#0s<-1s <- 2s -> 3f
        