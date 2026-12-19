"""
Problem: 3732. Maximum Product of Three Elements After One Replacement
Link: https://leetcode.com/problems/maximum-product-of-three-elements-after-one-replacement/
Difficulty: Medium | Pattern: Math, Array, Greedy

Intuition:
Take the two maximum absolute values and multiply by the max.

Time Complexity: O(n)
Space Complexity: O(1)
"""

import heapq
import math

class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        top_two = heapq.nlargest(2, nums, key=abs)  # extracts first and second maximum absolute values from nums
        return abs(math.prod(top_two) * (10**5))
