"""
Problem: 0462. Minimum Moves to Equal Array Elements II
Link: https://leetcode.com/problems/minimum-moves-to-equal-array-elements-ii/
Difficulty: Medium | Pattern: Array, Math, Sorting

Intuition:
Use median instead of mean.

Time Complexity: O(n log n)
Space Complexity: O(n)
"""

class Solution:
    def minMoves2(self, nums: list[int]) -> int:
        n = len(nums)
        sorted_nums = sorted(nums)
        # median
        if n % 2 == 0:
            median = (sorted_nums[(n//2)-1] + sorted_nums[n//2]) // 2
        else:
            median = sorted_nums[n//2]
        out = 0
        for i in range(n):
            out += abs(nums[i] - median)
        return out
