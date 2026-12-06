"""
Problem: 0024. Swap Nodes in Pairs
Link: https://leetcode.com/problems/swap-nodes-in-pairs/
Difficulty: Medium | Pattern: Linked List, Recursion

Intuition:
N/A

Time Complexity: O(n)   n -> number of nodes in the linked list
Space Complexity: O(n)
"""

# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def swapPairs(self, head: ListNode | None) -> ListNode | None:
        if head != None:
            ptr = head.next
        else:
            return None
        prev_ptr = head
        if ptr != None:
            head_ptr = ptr
        else:
            head_ptr = head
        if ptr != None:
            temp = ptr.next
            ptr.next = prev_ptr
            prev_ptr.next = self.swapPairs(temp)
        return head_ptr

# aaah
