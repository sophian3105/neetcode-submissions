# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:    
    def merge(self, list1: Optional[ListNode], list2: Optional[ListNode])-> Optional[ListNode]:
        if list1 is None:
            return list2
        if list2 is None:
            return list1
        tail = list1
        if list1.val > list2.val:
            tail = list2
            list2 = list2.next
        elif list1.val <= list2.val:
            list1 = list1.next
        head = tail
        
        while list1 and list2:
            if list1.val < list2.val:
                tail.next = list1
                list1 = list1.next
            else:
                tail.next = list2
                list2 = list2.next
            tail = tail.next
        if list1:
            tail.next = list1
        if list2:
            tail.next = list2
        # while head:
        #     print(head)
        #     head = head.next
        # print("_____")
        return head
        
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        # Merge Two Sorted Lists but in pairs to meet O(klogn) instead of O(kn)
        #Merge sort
        # 1 2 4
        # 1 3 5
        # 3 6

        # 0 1 2 3 4 5
        # 
        if len(lists) == 0:
            return None
        if len(lists) == 1:
            return lists[0]
        while len(lists) > 1:
            new_list = []
            for i in range(0, len(lists), 2):
                if (i+1 == len(lists)):
                    head = lists[i]
                else:
                    head = self.merge(lists[i], lists[i+1])
                # print(head)
                new_list.append(head)
            # print(new_list)
            lists = new_list
        return lists[0]
