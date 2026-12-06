"""
Problem: 3364. Minimum Positive Sum Subarray
Link: https://leetcode.com/problems/minimum-positive-sum-subarray/
Difficulty: Easy | Pattern: Array, Sliding Window

Intuition:
N/A

Time Complexity: O(n^3)
Space Complexity: O(n)
"""

class Solution:
    def minimumSumSubarray(self, nums: List[int], l: int, r: int) -> int:
        i = l-1
        n = len(nums)
        ans = float('inf')
        while i != r:
            j = 0
            while j+i != n:
                _sum = sum(nums[j:i+j+1])
                if _sum > 0 and _sum < ans:
                    ans = _sum
                j += 1
            i += 1
        if ans == float('inf'):
            return -1
        else:
            return ans
