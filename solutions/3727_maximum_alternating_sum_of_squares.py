"""
Problem: 3727. Maximum Alternating Sum of Squares
Link: https://leetcode.com/problems/maximum-alternating-sum-of-squares/
Difficulty: Medium | Pattern: Array, Greedy, Sorting

Intuition:
N/A

Time Complexity: O(n log n)
Space Complexity: O(n)
"""

class Solution:
    def maxAlternatingSum(self, nums: List[int]) -> int:
        nums_len = len(nums)
        # calculate squares
        for i in range(nums_len):
            nums[i] = nums[i] ** 2
        nums.sort()
        nums_copy = nums.copy()
        # rearrange array in an optimal way
        j = 0
        for i in range((nums_len//2)):
            nums[i+j] = nums_copy[nums_len-i-1]
            nums[i+j+1] = nums_copy[i]
            j += 1
        if nums_len % 2 != 0:
            nums[-1] = nums_copy[nums_len//2]
        #calculate alternating score
        score = 0
        for i in range(nums_len):
            if i % 2 == 0:
                score += nums[i]
            else:
                score -= nums[i]
        return score

# easier with two pointers or slice assignment to avoid manual index math
