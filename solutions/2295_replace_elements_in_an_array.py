"""
Problem: 2295. Replace Elements in an Array
Link: https://leetcode.com/problems/replace-elements-in-an-array/
Difficulty: Medium | Pattern: Array, Hash Table

Intuition:
Use a dictionary to store the indexes of the values.

Time Complexity: O(N + M)   N -> len of nums, M -> len of operations
Space Complexity: O(N)  -> because we store in dict
"""

class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        my_dict = {}
        for i, n in enumerate(nums):
            my_dict[n] = i
        for old, new in operations:
            nums[my_dict[old]] = new
            my_dict[new] = my_dict[old]
            my_dict.pop(old, None)
        return nums

    # used hints(helpful)