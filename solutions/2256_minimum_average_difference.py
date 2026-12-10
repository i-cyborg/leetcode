"""
Problem: 2256. Minimum Average Difference
Link: https://leetcode.com/problems/minimum-average-difference/
Difficulty: Medium | Pattern: Prefix Sum

Intuition:
Compute prefix sum at each step. The sum of the other elements
is simply the total sum minus the prefix sum.

Time Complexity: O(n)   -> We iterate once through the array.
Space Complexity: O(1)
"""

class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        n = len(nums)
        prefix_sum = 0
        total_sum = sum(nums)
        ans = 0
        abs_diff = float("inf")
        avg1 = 0
        avg2 = 0
        for i in range(n):
            prefix_sum = prefix_sum + nums[i]
            avg1 = prefix_sum // (i+1)
            avg2 = (total_sum - prefix_sum) // (n-i-1) if (n-i-1) > 0 else 0
            if abs_diff > abs(avg1 - avg2):
                ans = i
                abs_diff = abs(avg1 - avg2)
        return ans

# slightly optimized version. Absolute average difference can't be better than 0.
class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        n = len(nums)
        prefix_sum = 0
        total_sum = sum(nums)
        ans = 0
        abs_diff = float("inf")
        for i in range(n):
            prefix_sum += nums[i]
            avg1 = prefix_sum // (i+1)
            avg2 = (total_sum - prefix_sum) // (n-i-1) if (n-i-1) > 0 else 0
            if abs_diff > abs(avg1 - avg2):
                ans = i
                abs_diff = abs(avg1 - avg2)
            if abs_diff == 0:
                return ans
        return ans