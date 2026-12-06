"""
Problem: 3736. Minimum Moves to Equal Array Elements III
Link: https://leetcode.com/problems/minimum-moves-to-equal-array-elements-iii/
Difficulty: Easy | Pattern: Array, Math

Intuition:
N/A

Time Complexity: O(n)
Space Complexity: O(1)
"""

class Solution:
    def minMoves(self, nums: List[int]) -> int:
        _max = max(nums)
        out = 0
        n = len(nums)
        for i in range(n):
            out += _max - nums[i]
        return out
