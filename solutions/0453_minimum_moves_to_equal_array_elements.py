"""
Problem: 0453. Minimum Moves to Equal Array Elements
Link: https://leetcode.com/problems/minimum-moves-to-equal-array-elements/
Difficulty: Medium | Pattern: Array, Math

Intuition:
N/A

Time Complexity: O(n)
Space Complexity: O(1)
"""

class Solution:
    def minMoves(self, nums: list[int]) -> int:
        _min = min(nums)
        n = len(nums)
        moves = 0
        for i in range(n):
            if nums[i] > _min:
                moves += nums[i] - _min
        return moves
