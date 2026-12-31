# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:


        length = 0
        fast = head
        while fast.next:
            fast = fast.next
            length += 1
        length -= n
        print(length)
        if length == -1:
            return head.next
        slow = head
        for i in range(length):
            slow = slow.next
        print(slow.val, fast.val)
        temp = slow
        temp = slow.next
        temp2 = slow.next
        if temp2 is not None:
            temp2 = slow.next.next
        slow.next = temp2
        temp.next = None
        return head

