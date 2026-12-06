"""
Problem: 0027. Remove Element
Link: https://leetcode.com/problems/remove-element/
Difficulty: Easy | Pattern: Array, Two Pointers

Intuition:
N/A

Time Complexity: O(n)
Space Complexity: O(n)
"""

class Solution:
    def removeElement(self, nums: list[int], val: int) -> int:
        nums[:] = [n for n in nums if n != val]
        return len(nums)
