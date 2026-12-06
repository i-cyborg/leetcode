"""
Problem: 1385. Find the Distance Value Between Two Arrays
Link: https://leetcode.com/problems/find-the-distance-value-between-two-arrays/
Difficulty: Easy | Pattern: Array, Two Pointers, Binary Search

Intuition:
N/A

Time Complexity: O(n * m)   n, m -> len(arr1), len(arr2)
Space Complexity: O(1)
"""

class Solution:
    def findTheDistanceValue(self, arr1: list[int], arr2: list[int], d: int) -> int:
        n = len(arr1)
        m = len(arr2)
        count = 0
        for i in range(n):
            min_dist = False
            for j in range(m):
                if abs(arr1[i] - arr2[j]) <= d:
                    min_dist = True
            if min_dist:
                count += 1
        return n - count
