"""
Problem: 0015. 3Sum
Link: https://leetcode.com/problems/3sum/
Difficulty: Medium | Pattern: Array, Two Pointers, Sorting

Intuition:
N/A

Time Complexity: O(n^2)
Space Complexity: O(n)
"""

class Solution:
    def threeSum(self, nums: list[int]) -> list[list[int]]: 
        n = len(nums)
        nums.sort()
        output = []
        for i in range(n):
            # avoid iteration with 'continue' if we find duplicate value
            if i > 0:
                if nums[i] == nums[i-1]:
                    continue
            left = i+1
            right = n-1
            while left < right:
                if nums[i] + nums[left] + nums[right] == 0:
                    output.append([nums[i], nums[left], nums[right]])
                    # avoid duplicates
                    left += 1
                    while left < right and nums[left] == nums[left-1]:
                        left += 1
                    right -= 1
                    while left < right and nums[right] == nums[right+1]:
                        right -= 1
                elif nums[i] + nums[left] + nums[right] < 0:
                    left += 1
                elif nums[i] + nums[left] + nums[right] > 0:
                    right -= 1
        return output
