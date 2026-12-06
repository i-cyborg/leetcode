"""
Problem: 0016. 3Sum Closest
Link: https://leetcode.com/problems/3sum-closest/
Difficulty: Medium | Pattern: Array, Two Pointers

Intuition:
N/A

Time Complexity: O(n^2)
Space Complexity: O(n)
"""

class Solution:
    def threeSumClosest(self, nums: list[int], target: int) -> int:
        n = len(nums)
        nums.sort()
        output = []
        nearest_sum = nums[0] + nums[1] + nums[2]
        for i in range(n):
            # avoid iteration with 'continue' if we find duplicate value
            if i > 0:
                if nums[i] == nums[i-1]:
                    continue
            left = i+1
            right = n-1
            while left < right:
                if nums[i] + nums[left] + nums[right] == target:
                    return target
                elif nums[i] + nums[left] + nums[right] < target:
                    if abs(target - (nums[i] + nums[left] + nums[right])) < abs(target - nearest_sum):
                        nearest_sum = nums[i] + nums[left] + nums[right]  
                    left += 1
                elif nums[i] + nums[left] + nums[right] > target:
                    if abs(target - (nums[i] + nums[left] + nums[right])) < abs(target - nearest_sum):
                        nearest_sum = nums[i] + nums[left] + nums[right]  
                    right -= 1
        return nearest_sum
