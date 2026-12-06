"""
Problem: 3644. Maximum K to Sort a Permutation
Link: https://leetcode.com/problems/maximum-k-to-sort-a-permutation/
Difficulty: Medium | Pattern: Array, Bit Manipulation

Intuition:
N/A

Time Complexity: O(n)
Space Complexity: O(n)
"""

class Solution:
    def sortPermutation(self, nums: List[int]) -> int:
        out_of_order = []
        k = 0
        n = len(nums)
        for i in range(n):
            if i != nums[i]: 
                out_of_order.append(nums[i])
        m = len(out_of_order)
        if m != 0:
            k = out_of_order[0]
        for i in range(1, m):
            k = out_of_order[i] & k
        return k

# hints
