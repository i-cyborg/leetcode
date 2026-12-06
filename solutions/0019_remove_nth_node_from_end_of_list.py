"""
Problem: 0019. Remove Nth Node From End of List
Link: https://leetcode.com/problems/remove-nth-node-from-end-of-list/
Difficulty: Easy | Pattern: Two Pointers, Linked List

Intuition:
N/A

Time Complexity: O(L)   L -> length of the linked list
Space Complexity: O(1)
"""

# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def removeNthFromEnd(self, head: ListNode | None, n: int) -> ListNode | None:
        head_ptr = head
        ptr = head_ptr
        prev_ptr = ptr
        count = 1
        while ptr.next != None:
            ptr = ptr.next
            count += 1
        tail_ptr = ptr
        ptr = head_ptr
        if count == n:
            return head_ptr.next
        for _ in range(count - n):
            prev_ptr = ptr
            ptr = ptr.next
        if ptr != tail_ptr:
            prev_ptr.next = ptr.next
        else:
            prev_ptr.next = None
        if count == 1:
            return None
        else:
            return head_ptr
