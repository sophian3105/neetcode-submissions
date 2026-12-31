# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        if list1 is None:
            return list2
        if list2 is None:
            return list1
        first = list1
        second = list2
        start = list1
        if list1.val < list2.val:
            list1 = list1.next
        elif list2.val <= list1.val:
            start = list2
            list2 = list2.next
        head = start


        while list1 and list2:
            print(start==list1, start == list2, list1.val, list2.val)
            if list1.val > list2.val:
                start.next = list2
                list2 = list2.next
            elif list2.val >= list1.val:
                start.next = list1
                list1 = list1.next
            start = start.next
        if list1:
            start.next = list1
        if list2:
            start.next = list2


        return head
    # [1,2,3] 
    # [1,4,5]





        