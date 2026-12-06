"""
Problem: 3411. Maximum Subarray With Equal Products
Link: https://leetcode.com/problems/maximum-subarray-with-equal-products/
Difficulty: Easy | Pattern: Array, Math, Sliding Window, Number Theory

Intuition:
N/A

Time Complexity: O(n)
Space Complexity: O(1)
"""

import math
 
class Solution:
    def maxLength(self, nums: List[int]) -> int:
        n = len(nums)
        left = 0
        right = left
        ans = 2 if n >= 2 else 1
        curr_prod = 1
        for right in range(n):
            while math.gcd(curr_prod, nums[right]) != 1:
                curr_prod = curr_prod // nums[left]
                left += 1
            curr_prod *= nums[right]
            if right - left + 1 > ans:
                ans = right - left + 1
        return ans

