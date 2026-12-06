"""
Problem: 2778. Sum of Squares of Special Elements
Link: https://leetcode.com/problems/sum-of-squares-of-special-elements/
Difficulty: Easy | Pattern: Array, Enumeration

Intuition:
N/A

Time Complexity: O(n)
Space Complexity: O(1)
"""

class Solution:
    def sumOfSquares(self, nums: List[int]) -> int:
        sum = 0
        n = len(nums)
        for i, num in enumerate(nums):
            if n % (i+1) == 0:
                sum += (nums[i])**2
        return sum

# no hints
