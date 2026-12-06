"""
Problem: 2567. Minimum Score by Changing Two Elements
Link: https://leetcode.com/problems/minimum-score-by-changing-two-elements/
Difficulty: Medium | Pattern: Array, Greedy, Sorting

Intuition:
N/A 

Time Complexity: O(n log n)
Space Complexity: O(n)
"""

class Solution:
    def minimizeSum(self, nums: List[int]) -> int:
        n = len(nums)
        if n <= 3:
            return 0
        nums.sort()
        # find tightest cluster
        cluster1 = abs(max(nums[:n-2]) - min(nums[:n-2]))
        cluster2 = abs(max(nums[1:n-1]) - min(nums[1:n-1]))
        cluster3 = abs(max(nums[2:]) - min(nums[2:]))
        if cluster1 <= cluster2 and cluster1 <= cluster3:
            nums[n-2] = nums[0]
            nums[n-1] = nums[0]
        elif cluster2 <= cluster1 and cluster2 <= cluster3:
            nums[0] = nums[1]
            nums[n-1] = nums[1]
        else:
            nums[0] = nums[2]
            nums[1] = nums[2]
        low_score = 0
        high_score = abs(max(nums) - min(nums))
        return low_score + high_score

        # this was bad bad

