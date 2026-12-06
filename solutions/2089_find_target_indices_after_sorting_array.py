"""
Problem: 2089. Find Target Indices After Sorting Array
Link: https://leetcode.com/problems/find-target-indices-after-sorting-array/
Difficulty: Easy | Pattern: Array, Sorting

Intuition:
N/A

Time Complexity: O(n log n)
Space Complexity: O(n)
"""

class Solution:
    def targetIndices(self, nums: list[int], target: int) -> list[int]:
        out = []
        nums.sort()
        for i in range(len(nums)):
            if nums[i] == target:
                out.append(i)
        return out
