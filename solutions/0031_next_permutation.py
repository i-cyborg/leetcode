"""
Problem: 0031. Next Permutation
Link: https://leetcode.com/problems/next-permutation/
Difficulty: Medium | Pattern: Array, Two Pointers

Intuition:
Start from the end of the array and find the first decreasing element. Then, find the smallest element that is larger than this element and swap them. Finally, reverse the elements after the original index of the first decreasing element to get the next permutation.

Time Complexity: O(n log n))
Space Complexity: O(n)
"""

class Solution:
    def nextPermutation(self, nums: list[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        n = len(nums)
        temp = float('-inf')
        found = False
        # find first int that breaks the ascending order
        for i in range(n-1, -1, -1):
            if nums[i] < temp:
                found = True
                break
            else:
                temp = nums[i]
        # replace out of order int with strictly higher value from the back
        if not found:
            return nums.sort()
        else:
            for j in range(n-1, i, -1):
                if nums[j] > nums[i]:
                    temp = nums[i]
                    nums[i] = nums[j]
                    nums[j] = temp
                    break
            # order the new subarray while leaving intact the first i integers
            nums[i+1:n] = sorted(nums[i+1:n])
            return nums            
  