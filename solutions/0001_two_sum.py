"""
Problem: 0001. Two Sum
Link: https://leetcode.com/problems/two-sum/
Difficulty: Easy | Pattern: Hash Table

Intuition:
N/A

"""
class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        d = {}
        for i, num in enumerate(nums):
            if target-num in d:
                return [d[target-num], i]
            d[num] = i

# Used hints  

