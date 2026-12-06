"""
Problem: 1524. Number of Sub-arrays With Odd Sum
Link: https://leetcode.com/problems/number-of-sub-arrays-with-odd-sum/
Difficulty: Medium | Pattern: Array, Math

Intuition:
N/A

Time Complexity: O(n)
Space Complexity: O(1)
"""

class Solution:
    def numOfSubarrays(self, arr: list[int]) -> int:
        MOD = 10**9 + 7
        n = len(arr)
        odd_sum = 0
        even_sum = 0
        acc_sum = 0
        count = 0
        for i in range(n):
            acc_sum += arr[i]
            if acc_sum % 2 != 0:
                odd_sum += 1
                count += 1 + even_sum
            else:
                even_sum += 1
                count += odd_sum
        return count % MOD
