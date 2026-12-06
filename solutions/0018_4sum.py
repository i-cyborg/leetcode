"""
Problem: 0018. 4Sum
Link: https://leetcode.com/problems/4sum/
Difficulty: Medium | Pattern: Array, Two Pointers, Sorting

Intuition:
N/A

Time Complexity: O(n^3)
Space Complexity: O(n)
"""

class Solution:
    def fourSum(self, nums: list[int], target: int) -> list[list[int]]:
        n = len(nums)
        nums.sort()
        output = []
        for i in range(n):
            # avoid iteration with 'continue' if we find duplicate value
            if i > 0:
                if nums[i] == nums[i-1]:
                    continue
            second = i + 1
            while second < n-2:
                # avoid duplicates
                if second > i + 1:
                    if nums[second] == nums[second-1]:
                        second += 1
                        continue
                left = second + 1
                right = n - 1
                while left < right:
                    if nums[i] + nums[second] + nums[left] + nums[right] == target:
                        output.append([nums[i], nums[second], nums[left], nums[right]])
                        # avoid duplicates
                        left += 1
                        while left < right and nums[left] == nums[left-1]:
                            left += 1
                        right -= 1
                        while left < right and nums[right] == nums[right+1]:
                            right -= 1
                    elif nums[i] + nums[second] + nums[left] + nums[right] < target:
                        left += 1
                    elif nums[i] + nums[second] + nums[left] + nums[right] > target:
                        right -= 1
                second += 1
        return output

