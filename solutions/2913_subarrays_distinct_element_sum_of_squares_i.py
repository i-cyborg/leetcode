"""
Problem: 2913. Subarrays Distinct Element Sum of Squares I
Link: https://leetcode.com/problems/subarrays-distinct-element-sum-of-squares-i/
Difficulty: Easy | Pattern: Array, Hash Table

Intuition:
N/A

Time Complexity: O(n^3) could be improved to O(n^2) tho
Space Complexity: O(n)
"""

class Solution:
    def sumCounts(self, nums: List[int]) -> int:
        score = 0
        w = 0
        nums_len = len(nums)
        my_set = set()
        while w != nums_len+1:
            for i in range(nums_len-w+1):
                my_set.clear()
                for j in range(w):
                    if nums[j+i] not in my_set:
                        my_set.add(nums[j+i])
                score += len(my_set) ** 2
            w += 1    
        return score

# easy
