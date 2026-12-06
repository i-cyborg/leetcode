"""
Problem: 3105. Longest Strictly Increasing or Strictly Decreasing Subarray
Link: https://leetcode.com/problems/longest-strictly-increasing-or-strictly-decreasing-subarray/
Difficulty: Easy | Pattern: Array

Intuition:
Idea chiave in 2 righe

Time Complexity: O(n)
Space Complexity: O(1)
"""

class Solution:
    def longestMonotonicSubarray(self, nums: List[int]) -> int:
        n = len(nums)
        ans = 1
        i = 1
        while i < n:
            count = 1
            while i < n and nums[i] > nums[i-1]:
                count += 1
                i += 1
                ans = max(ans, count)
            count = 1
            while i < n and nums[i] < nums[i-1]:
                count += 1
                i += 1
                ans = max(ans, count)
            while i < n and nums[i] == nums[i-1]:
                i += 1
        return ans    
