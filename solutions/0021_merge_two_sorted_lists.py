"""
Problem: 0021. Merge Two Sorted Lists
Link: https://leetcode.com/problems/merge-two-sorted-lists/
Difficulty: Easy | Pattern: Linked List

Intuition:
N/A 

Time Complexity: O(n + m)   n, m -> lengths of the two linked lists
Space Complexity: O(1)
"""

# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def mergeTwoLists(self, list1: ListNode | None, list2: ListNode | None) -> ListNode | None:
        if list1 == None:
            return list2
        elif list2 == None:
            return list1
        elif list1 == None and list2 == None:
            return []
        head = min(list1, list2, key=lambda x: x.val)
        ptr1 = list1
        ptr2 = list2
        while ptr1 != None and ptr2 != None:
            while ptr1.next != None and ptr1.next.val <= ptr2.val:
                ptr1 = ptr1.next
            while ptr2.next != None and ptr2.next.val < ptr1.val:
                ptr2 = ptr2.next
            if ptr1.val <= ptr2.val:
                temp = ptr1.next
                ptr1.next = ptr2
                ptr1 = temp
            else:
                temp = ptr2.next
                ptr2.next = ptr1
                ptr2 = temp
        return head
            
