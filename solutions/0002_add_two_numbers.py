"""
Problem: 0002. Add Two Numbers
Link: https://leetcode.com/problems/add-two-numbers/
Difficulty: Medium | Pattern: Linked List, Math

Intuition:
N/A

Time Complexity: O(max(n, m))
Space Complexity: O(1)
"""

# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def addTwoNumbers(self, l1: ListNode | None, l2: ListNode | None) -> ListNode | None:
        out = ListNode(0)
        curr1 = l1
        curr2 = l2
        curr3 = out
        carry = 0
        while curr1 != None or curr2 != None:
            if curr1 != None:
                sum = curr1.val
                curr1 = curr1.next
            if curr2 != None:
                sum += curr2.val
                curr2 = curr2.next
            sum += carry
            carry = sum // 10
            curr3.val = sum % 10
            if curr1 != None or curr2 != None:
                curr3.next = ListNode(0)
                curr3 = curr3.next
            sum = 0
        if carry != 0:
            curr3.next = ListNode(carry)
        return out

# no hints
