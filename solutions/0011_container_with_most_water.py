"""
Problem: 0011. Container With Most Water
Link: https://leetcode.com/problems/container-with-most-water/
Difficulty: Medium | Pattern: Two Pointers, Array, Greedy

Intuition:
N/A

Time Complexity: O(n)
Space Complexity: O(1)
"""

class Solution:
    def maxArea(self, height: list[int]) -> int:
        max_amount = 0
        n = len(height)
        i = 0
        j = n-1
        while i != j:
            if max_amount < (j - i) * min(height[i], height[j]):
                max_amount = (j - i) * min(height[i], height[j])
            if height[i] < height[j]:
                i += 1
            else:
                j -= 1
        return max_amount

# hints
