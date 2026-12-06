"""
Problem: 0026. Remove Duplicates from Sorted Array
Link: https://leetcode.com/problems/remove-duplicates-from-sorted-array/
Difficulty: Easy | Pattern: Array, Two Pointers

Intuition:
N/A

Time Complexity: O(n)
Space Complexity: O(1)
"""

class Solution:
    def removeDuplicates(self, nums: list[int]) -> int:
        n = len(nums)
        ptr2 = 0
        for ptr1 in range(n):
            if nums[ptr2] != nums[ptr1]:
                ptr2 += 1
                nums[ptr2] = nums[ptr1]
        return ptr2 + 1
